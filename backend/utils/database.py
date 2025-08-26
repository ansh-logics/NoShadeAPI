from typing import Dict, List, Optional
from datetime import datetime
import uuid

class InMemoryDatabase:
    def __init__(self):
        self.users = {}
        self.comments = {}
        self.websites = {}
        self.moderation_rules = {}
        self.moderation_results = {}
    
    def create_user(self, user_data: Dict) -> str:
        user_id = str(uuid.uuid4())
        user_data['id'] = user_id
        user_data['created_at'] = datetime.now()
        self.users[user_id] = user_data
        return user_id
    
    def get_user(self, user_id: str) -> Optional[Dict]:
        return self.users.get(user_id)
    
    def update_user(self, user_id: str, update_data: Dict) -> bool:
        if user_id in self.users:
            update_data['updated_at'] = datetime.now()
            self.users[user_id].update(update_data)
            return True
        return False
    
    def create_comment(self, comment_data: Dict) -> str:
        comment_id = str(uuid.uuid4())
        comment_data['id'] = comment_id
        comment_data['created_at'] = datetime.now()
        self.comments[comment_id] = comment_data
        return comment_id
    
    def get_comment(self, comment_id: str) -> Optional[Dict]:
        return self.comments.get(comment_id)
    
    def get_comments_by_website(self, website_id: str) -> List[Dict]:
        return [comment for comment in self.comments.values() 
                if comment.get('website_id') == website_id]
    
    def get_comments_by_user(self, user_id: str) -> List[Dict]:
        return [comment for comment in self.comments.values() 
                if comment.get('user_id') == user_id]
    
    def update_comment(self, comment_id: str, update_data: Dict) -> bool:
        if comment_id in self.comments:
            update_data['updated_at'] = datetime.now()
            self.comments[comment_id].update(update_data)
            return True
        return False
    
    def create_website(self, website_data: Dict) -> str:
        website_id = str(uuid.uuid4())
        website_data['id'] = website_id
        website_data['api_key'] = str(uuid.uuid4())
        website_data['created_at'] = datetime.now()
        self.websites[website_id] = website_data
        return website_id
    
    def get_website(self, website_id: str) -> Optional[Dict]:
        return self.websites.get(website_id)
    
    def update_website(self, website_id: str, update_data: Dict) -> bool:
        if website_id in self.websites:
            update_data['updated_at'] = datetime.now()
            self.websites[website_id].update(update_data)
            return True
        return False
    
    def get_website_by_api_key(self, api_key: str) -> Optional[Dict]:
        for website in self.websites.values():
            if website.get('api_key') == api_key:
                return website
        return None
    
    def create_moderation_rule(self, rule_data: Dict) -> str:
        rule_id = str(uuid.uuid4())
        rule_data['id'] = rule_id
        rule_data['created_at'] = datetime.now()
        self.moderation_rules[rule_id] = rule_data
        return rule_id
    
    def get_moderation_rule_by_website(self, website_id: str) -> Optional[Dict]:
        for rule in self.moderation_rules.values():
            if rule.get('website_id') == website_id:
                return rule
        return None
    
    def get_moderation_rule(self, rule_id: str) -> Optional[Dict]:
        return self.moderation_rules.get(rule_id)
    
    def update_moderation_rule(self, rule_id: str, update_data: Dict) -> bool:
        if rule_id in self.moderation_rules:
            update_data['updated_at'] = datetime.now()
            self.moderation_rules[rule_id].update(update_data)
            return True
        return False
    
    def create_moderation_result(self, result_data: Dict) -> str:
        result_id = str(uuid.uuid4())
        result_data['id'] = result_id
        result_data['processed_at'] = datetime.now()
        self.moderation_results[result_id] = result_data
        return result_id

db = InMemoryDatabase()
