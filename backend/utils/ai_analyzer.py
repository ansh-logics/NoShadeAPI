import re
from typing import Dict, List, Tuple
from models.comment import ToxicityLevel

class AIContentAnalyzer:
    def __init__(self):
        self.toxic_keywords = [
            'hate', 'stupid', 'idiot', 'kill', 'die', 'racist', 'nazi',
            'terrorist', 'bomb', 'violence', 'murder', 'suicide'
        ]
        self.spam_patterns = [
            r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+',
            r'\b(?:buy|sell|cheap|discount|offer|deal)\b.*\b(?:now|today|click|visit)\b',
            r'([A-Z]){5,}',
            r'(.)\1{4,}'
        ]
    
    def analyze_content(self, content: str) -> Dict:
        content_lower = content.lower()
        
        toxicity_score = self._calculate_toxicity_score(content_lower)
        toxicity_level = self._get_toxicity_level(toxicity_score)
        flagged_categories = self._identify_categories(content_lower, content)
        
        return {
            'toxicity_score': toxicity_score,
            'toxicity_level': toxicity_level,
            'flagged_categories': flagged_categories,
            'confidence': min(toxicity_score + 0.2, 1.0),
            'analysis_details': {
                'keyword_matches': self._find_toxic_keywords(content_lower),
                'spam_detected': self._detect_spam(content),
                'length_score': min(len(content) / 1000, 1.0)
            }
        }
    
    def _calculate_toxicity_score(self, content: str) -> float:
        score = 0.0
        
        toxic_word_count = sum(1 for word in self.toxic_keywords if word in content)
        score += toxic_word_count * 0.2
        
        if self._detect_spam(content):
            score += 0.3
        
        if len(content) > 500:
            score += 0.1
        
        if content.count('!') > 3:
            score += 0.1
        
        if content.isupper() and len(content) > 20:
            score += 0.2
        
        return min(score, 1.0)
    
    def _get_toxicity_level(self, score: float) -> ToxicityLevel:
        if score >= 0.8:
            return ToxicityLevel.CRITICAL
        elif score >= 0.6:
            return ToxicityLevel.HIGH
        elif score >= 0.3:
            return ToxicityLevel.MEDIUM
        else:
            return ToxicityLevel.LOW
    
    def _identify_categories(self, content_lower: str, original_content: str) -> List[str]:
        categories = []
        
        if any(word in content_lower for word in self.toxic_keywords):
            categories.append('toxicity')
        
        if self._detect_spam(original_content):
            categories.append('spam')
        
        if any(word in content_lower for word in ['hate', 'racist', 'nazi']):
            categories.append('hate_speech')
        
        if any(word in content_lower for word in ['kill', 'die', 'murder', 'violence']):
            categories.append('violence')
        
        return categories
    
    def _find_toxic_keywords(self, content: str) -> List[str]:
        return [word for word in self.toxic_keywords if word in content]
    
    def _detect_spam(self, content: str) -> bool:
        return any(re.search(pattern, content, re.IGNORECASE) for pattern in self.spam_patterns)
