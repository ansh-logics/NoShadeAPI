from typing import Dict, List
from datetime import datetime, timedelta
from models.comment import Comment, CommentStatus, ToxicityLevel
from models.moderation import ModerationAction, ModerationResult
from utils.ai_analyzer import AIContentAnalyzer
from utils.database import db

class ModerationController:
    def __init__(self):
        self.ai_analyzer = AIContentAnalyzer()
    
    def moderate_comment(self, comment_data: Dict, website_id: str) -> Dict:
        analysis = self.ai_analyzer.analyze_content(comment_data['content'])
        moderation_rule = db.get_moderation_rule_by_website(website_id)
        
        if not moderation_rule:
            moderation_rule = self._get_default_rule(website_id)
        
        action = self._determine_action(analysis, moderation_rule)
        
        comment_id = db.create_comment({
            **comment_data,
            'website_id': website_id,
            'toxicity_score': analysis['toxicity_score'],
            'toxicity_level': analysis['toxicity_level'],
            'flagged_categories': analysis['flagged_categories'],
            'ai_analysis': analysis,
            'status': self._get_comment_status(action)
        })
        
        moderation_result = {
            'comment_id': comment_id,
            'action_taken': action,
            'confidence_score': analysis['confidence'],
            'reasoning': self._generate_reasoning(analysis, action),
            'flagged_categories': analysis['flagged_categories']
        }
        
        db.create_moderation_result(moderation_result)
        
        self._handle_user_tracking(comment_data['user_id'], analysis)
        
        return {
            'comment_id': comment_id,
            'action': action,
            'requires_review': action == ModerationAction.REQUIRE_REVIEW,
            'moderation_result': moderation_result
        }
    
    def _determine_action(self, analysis: Dict, rule: Dict) -> ModerationAction:
        toxicity_score = analysis['toxicity_score']
        
        if toxicity_score >= rule['toxicity_threshold']:
            return rule['action_for_high_toxicity']
        elif toxicity_score >= 0.5:
            return rule['action_for_medium_toxicity']
        elif toxicity_score <= rule['auto_approve_threshold']:
            return rule['action_for_low_toxicity']
        else:
            return ModerationAction.REQUIRE_REVIEW
    
    def _get_comment_status(self, action: ModerationAction) -> CommentStatus:
        if action == ModerationAction.AUTO_APPROVE:
            return CommentStatus.APPROVED
        elif action == ModerationAction.AUTO_REJECT:
            return CommentStatus.REJECTED
        elif action == ModerationAction.BLOCK_USER:
            return CommentStatus.BLOCKED
        else:
            return CommentStatus.PENDING
    
    def _generate_reasoning(self, analysis: Dict, action: ModerationAction) -> str:
        toxicity_score = analysis['toxicity_score']
        categories = analysis['flagged_categories']
        
        if action == ModerationAction.AUTO_APPROVE:
            return f"Low toxicity score ({toxicity_score:.2f}). Content appears safe."
        elif action == ModerationAction.AUTO_REJECT:
            return f"High toxicity score ({toxicity_score:.2f}). Flagged for: {', '.join(categories)}"
        elif action == ModerationAction.REQUIRE_REVIEW:
            return f"Medium toxicity score ({toxicity_score:.2f}). Manual review required."
        else:
            return f"Critical toxicity score ({toxicity_score:.2f}). User blocked."
    
    def _handle_user_tracking(self, user_id: str, analysis: Dict):
        user = db.get_user(user_id)
        if user:
            user_comments = db.get_comments_by_user(user_id)
            flagged_count = sum(1 for comment in user_comments 
                              if comment.get('toxicity_score', 0) > 0.6)
            
            db.update_user(user_id, {
                'comment_count': len(user_comments),
                'flagged_count': flagged_count
            })
            
            if flagged_count >= 3:
                db.update_user(user_id, {
                    'status': 'flagged',
                    'blocked_until': datetime.now() + timedelta(hours=24)
                })
    
    def _get_default_rule(self, website_id: str) -> Dict:
        default_rule = {
            'website_id': website_id,
            'toxicity_threshold': 0.7,
            'auto_block_enabled': True,
            'auto_approve_threshold': 0.3,
            'blocked_categories': [],
            'action_for_high_toxicity': ModerationAction.AUTO_REJECT,
            'action_for_medium_toxicity': ModerationAction.REQUIRE_REVIEW,
            'action_for_low_toxicity': ModerationAction.AUTO_APPROVE
        }
        db.create_moderation_rule(default_rule)
        return default_rule
    
    def get_pending_comments(self, website_id: str) -> List[Dict]:
        comments = db.get_comments_by_website(website_id)
        return [comment for comment in comments 
                if comment.get('status') == CommentStatus.PENDING]
    
    def approve_comment(self, comment_id: str, moderator_id: str) -> bool:
        return db.update_comment(comment_id, {
            'status': CommentStatus.APPROVED,
            'moderated_by': moderator_id,
            'moderated_at': datetime.now()
        })
    
    def reject_comment(self, comment_id: str, moderator_id: str) -> bool:
        return db.update_comment(comment_id, {
            'status': CommentStatus.REJECTED,
            'moderated_by': moderator_id,
            'moderated_at': datetime.now()
        })
