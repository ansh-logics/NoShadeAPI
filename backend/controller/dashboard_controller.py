from typing import Dict, List
from datetime import datetime, timedelta
from utils.database import db
from models.comment import CommentStatus

class DashboardController:
    def get_website_stats(self, website_id: str) -> Dict:
        comments = db.get_comments_by_website(website_id)
        
        total_comments = len(comments)
        pending_review = len([c for c in comments if c.get('status') == CommentStatus.PENDING])
        approved_comments = len([c for c in comments if c.get('status') == CommentStatus.APPROVED])
        rejected_comments = len([c for c in comments if c.get('status') == CommentStatus.REJECTED])
        blocked_comments = len([c for c in comments if c.get('status') == CommentStatus.BLOCKED])
        
        toxicity_stats = {
            'low': len([c for c in comments if c.get('toxicity_level') == 'low']),
            'medium': len([c for c in comments if c.get('toxicity_level') == 'medium']),
            'high': len([c for c in comments if c.get('toxicity_level') == 'high']),
            'critical': len([c for c in comments if c.get('toxicity_level') == 'critical'])
        }
        
        return {
            'total_comments': total_comments,
            'pending_review': pending_review,
            'approved_comments': approved_comments,
            'rejected_comments': rejected_comments,
            'blocked_comments': blocked_comments,
            'toxicity_stats': toxicity_stats
        }
    
    def get_recent_comments(self, website_id: str, limit: int = 20) -> List[Dict]:
        comments = db.get_comments_by_website(website_id)
        sorted_comments = sorted(comments, 
                               key=lambda x: x.get('created_at', datetime.min), 
                               reverse=True)
        return sorted_comments[:limit]
    
    def get_flagged_users(self, website_id: str) -> List[Dict]:
        comments = db.get_comments_by_website(website_id)
        user_stats = {}
        
        for comment in comments:
            user_id = comment.get('user_id')
            if user_id not in user_stats:
                user_stats[user_id] = {
                    'user_id': user_id,
                    'total_comments': 0,
                    'flagged_comments': 0,
                    'toxicity_scores': [],
                    'last_activity': comment.get('created_at')
                }
            
            user_stats[user_id]['total_comments'] += 1
            toxicity_score = comment.get('toxicity_score', 0)
            user_stats[user_id]['toxicity_scores'].append(toxicity_score)
            
            if toxicity_score > 0.6:
                user_stats[user_id]['flagged_comments'] += 1
            
            if comment.get('created_at') > user_stats[user_id]['last_activity']:
                user_stats[user_id]['last_activity'] = comment.get('created_at')
        
        flagged_users = []
        for user_data in user_stats.values():
            if user_data['flagged_comments'] > 0:
                user_data['toxicity_average'] = sum(user_data['toxicity_scores']) / len(user_data['toxicity_scores'])
                user = db.get_user(user_data['user_id'])
                user_data['status'] = user.get('status', 'active') if user else 'unknown'
                flagged_users.append(user_data)
        
        return sorted(flagged_users, key=lambda x: x['flagged_comments'], reverse=True)
    
    def get_moderation_analytics(self, website_id: str, days: int = 7) -> Dict:
        comments = db.get_comments_by_website(website_id)
        cutoff_date = datetime.now() - timedelta(days=days)
        
        recent_comments = [c for c in comments 
                          if c.get('created_at', datetime.min) >= cutoff_date]
        
        daily_stats = {}
        for comment in recent_comments:
            date_key = comment.get('created_at').date().isoformat()
            if date_key not in daily_stats:
                daily_stats[date_key] = {
                    'total': 0,
                    'approved': 0,
                    'rejected': 0,
                    'pending': 0,
                    'avg_toxicity': 0,
                    'toxicity_scores': []
                }
            
            daily_stats[date_key]['total'] += 1
            status = comment.get('status')
            if status == CommentStatus.APPROVED:
                daily_stats[date_key]['approved'] += 1
            elif status == CommentStatus.REJECTED:
                daily_stats[date_key]['rejected'] += 1
            elif status == CommentStatus.PENDING:
                daily_stats[date_key]['pending'] += 1
            
            toxicity_score = comment.get('toxicity_score', 0)
            daily_stats[date_key]['toxicity_scores'].append(toxicity_score)
        
        for date_data in daily_stats.values():
            if date_data['toxicity_scores']:
                date_data['avg_toxicity'] = sum(date_data['toxicity_scores']) / len(date_data['toxicity_scores'])
            del date_data['toxicity_scores']
        
        return {
            'period_days': days,
            'daily_stats': daily_stats,
            'total_in_period': len(recent_comments)
        }
