from fastapi import APIRouter, Depends, HTTPException, status
from schema.requests import CommentSubmissionRequest, ModerationDecisionRequest, BulkModerationRequest
from schema.responses import CommentSubmissionResponse, ModerationResponse, ErrorResponse
from controller.moderation_controller import ModerationController
from utils.auth import get_current_website
from utils.database import db

router = APIRouter(prefix="/moderation", tags=["moderation"])
moderation_controller = ModerationController()

@router.post("/submit", response_model=CommentSubmissionResponse)
async def submit_comment(
    request: CommentSubmissionRequest,
    website = Depends(get_current_website)
):
    try:
        result = moderation_controller.moderate_comment(
            {
                'content': request.content,
                'user_id': request.user_id
            },
            website['id']
        )
        
        return CommentSubmissionResponse(
            success=True,
            comment_id=result['comment_id'],
            status=result['action'],
            message="Comment processed successfully",
            moderation_result=ModerationResponse(
                comment_id=result['comment_id'],
                status=result['action'],
                toxicity_score=result['moderation_result']['confidence_score'],
                toxicity_level=db.get_comment(result['comment_id'])['toxicity_level'],
                flagged_categories=result['moderation_result']['flagged_categories'],
                action_taken=result['action'],
                reasoning=result['moderation_result']['reasoning'],
                requires_review=result['requires_review']
            )
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing comment: {str(e)}"
        )

@router.get("/pending")
async def get_pending_comments(website = Depends(get_current_website)):
    comments = moderation_controller.get_pending_comments(website['id'])
    return {"comments": comments}

@router.post("/approve")
async def approve_comment(
    request: ModerationDecisionRequest,
    website = Depends(get_current_website)
):
    success = moderation_controller.approve_comment(
        request.comment_id,
        request.moderator_id
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found"
        )
    
    return {"message": "Comment approved successfully"}

@router.post("/reject")
async def reject_comment(
    request: ModerationDecisionRequest,
    website = Depends(get_current_website)
):
    success = moderation_controller.reject_comment(
        request.comment_id,
        request.moderator_id
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found"
        )
    
    return {"message": "Comment rejected successfully"}

@router.post("/bulk-action")
async def bulk_moderation(
    request: BulkModerationRequest,
    website = Depends(get_current_website)
):
    results = []
    for comment_id in request.comment_ids:
        if request.action == "approve":
            success = moderation_controller.approve_comment(comment_id, request.moderator_id)
        elif request.action == "reject":
            success = moderation_controller.reject_comment(comment_id, request.moderator_id)
        else:
            success = False
        
        results.append({"comment_id": comment_id, "success": success})
    
    return {"results": results}
