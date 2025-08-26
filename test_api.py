#!/usr/bin/env python3

import requests
import json

BASE_URL = "http://localhost:8000/api"

def test_api():
    print("Testing NoShadeAPI...")
    
    # Test 1: Create a website
    print("\n1. Creating a website...")
    website_data = {
        "name": "Test Blog",
        "domain": "https://testblog.com",
        "owner_email": "admin@testblog.com"
    }
    
    response = requests.post(f"{BASE_URL}/admin/websites", json=website_data)
    if response.status_code == 200:
        result = response.json()
        website_id = result['website']['id']
        api_key = result['api_key']
        print(f"✓ Website created successfully!")
        print(f"  Website ID: {website_id}")
        print(f"  API Key: {api_key}")
    else:
        print(f"✗ Failed to create website: {response.text}")
        return
    
    # Test 2: Submit a comment
    print("\n2. Submitting a test comment...")
    comment_data = {
        "content": "This is a great article! Thanks for sharing.",
        "user_id": "test-user-123",
        "website_id": website_id
    }
    
    headers = {"Authorization": f"Bearer {api_key}"}
    response = requests.post(f"{BASE_URL}/moderation/submit", json=comment_data, headers=headers)
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Comment submitted successfully!")
        print(f"  Status: {result['status']}")
        print(f"  Toxicity Score: {result['moderation_result']['toxicity_score']:.2f}")
        print(f"  Action: {result['moderation_result']['action_taken']}")
    else:
        print(f"✗ Failed to submit comment: {response.text}")
    
    # Test 3: Submit a toxic comment
    print("\n3. Submitting a toxic comment...")
    toxic_comment = {
        "content": "You are so stupid and I hate this garbage content!",
        "user_id": "test-user-456",
        "website_id": website_id
    }
    
    response = requests.post(f"{BASE_URL}/moderation/submit", json=toxic_comment, headers=headers)
    
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Toxic comment processed!")
        print(f"  Status: {result['status']}")
        print(f"  Toxicity Score: {result['moderation_result']['toxicity_score']:.2f}")
        print(f"  Action: {result['moderation_result']['action_taken']}")
        print(f"  Reasoning: {result['moderation_result']['reasoning']}")
    else:
        print(f"✗ Failed to submit toxic comment: {response.text}")
    
    # Test 4: Get dashboard stats
    print("\n4. Getting dashboard statistics...")
    response = requests.get(f"{BASE_URL}/dashboard/stats", headers=headers)
    
    if response.status_code == 200:
        stats = response.json()
        print(f"✓ Dashboard stats retrieved!")
        print(f"  Total comments: {stats['total_comments']}")
        print(f"  Pending review: {stats['pending_review']}")
        print(f"  Approved: {stats['approved_comments']}")
        print(f"  Rejected: {stats['rejected_comments']}")
    else:
        print(f"✗ Failed to get stats: {response.text}")
    
    print("\n🎉 API testing complete!")

if __name__ == "__main__":
    test_api()
