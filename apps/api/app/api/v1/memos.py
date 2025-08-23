"""
YieldScout AI - Investment Committee Memos API Endpoints
IC memo generation and management
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.memo import Memo, MemoStatus, MemoSection
from app.schemas.memo import (
    MemoCreate,
    MemoResponse,
    MemoListResponse,
    MemoGenerateRequest
)
from app.services.memo import MemoService

router = APIRouter()

@router.post("/{property_id}", response_model=MemoResponse)
async def generate_memo(
    property_id: str,
    request: MemoGenerateRequest,
    db: Session = Depends(get_db)
):
    """
    Generate an Investment Committee memo for a property.
    
    Creates a comprehensive IC memo with AI-generated content,
    citations, and supporting data.
    """
    try:
        service = MemoService(db)
        memo = await service.generate_memo(
            property_id=property_id,
            request=request
        )
        
        return memo
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{property_id}/memos", response_model=MemoListResponse)
async def get_property_memos(
    property_id: str,
    status: Optional[MemoStatus] = Query(None, description="Filter by memo status"),
    limit: int = Query(10, ge=1, le=50, description="Maximum number of memos"),
    db: Session = Depends(get_db)
):
    """
    Get memos for a specific property.
    """
    try:
        service = MemoService(db)
        memos = await service.get_property_memos(
            property_id=property_id,
            status=status,
            limit=limit
        )
        
        return MemoListResponse(
            memos=memos,
            total=len(memos),
            property_id=property_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/memos/{memo_id}", response_model=MemoResponse)
async def get_memo(
    memo_id: str,
    db: Session = Depends(get_db)
):
    """
    Get a specific memo by ID.
    """
    try:
        service = MemoService(db)
        memo = await service.get_memo(memo_id=memo_id)
        
        if not memo:
            raise HTTPException(status_code=404, detail="Memo not found")
        
        return memo
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/memos/{memo_id}", response_model=MemoResponse)
async def update_memo(
    memo_id: str,
    memo_data: MemoCreate,
    db: Session = Depends(get_db)
):
    """
    Update memo content and metadata.
    """
    try:
        service = MemoService(db)
        memo = await service.update_memo(
            memo_id=memo_id,
            memo_data=memo_data
        )
        
        if not memo:
            raise HTTPException(status_code=404, detail="Memo not found")
        
        return memo
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/memos/{memo_id}")
async def delete_memo(
    memo_id: str,
    db: Session = Depends(get_db)
):
    """
    Delete a memo.
    """
    try:
        service = MemoService(db)
        success = await service.delete_memo(memo_id=memo_id)
        
        if not success:
            raise HTTPException(status_code=404, detail="Memo not found")
        
        return {"message": "Memo deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/memos/{memo_id}/regenerate")
async def regenerate_memo(
    memo_id: str,
    sections: Optional[List[MemoSection]] = None,
    db: Session = Depends(get_db)
):
    """
    Regenerate specific sections or entire memo with AI.
    """
    try:
        service = MemoService(db)
        result = await service.regenerate_memo(
            memo_id=memo_id,
            sections=sections
        )
        
        if not result:
            raise HTTPException(status_code=404, detail="Memo not found")
        
        return {
            "message": "Memo regeneration started",
            "sections": sections or "all",
            "estimated_completion": result.get("estimated_completion")
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/memos/{memo_id}/export")
async def export_memo(
    memo_id: str,
    format: str = Query("pdf", description="Export format (pdf, docx, html)"),
    db: Session = Depends(get_db)
):
    """
    Export memo to various formats.
    """
    try:
        service = MemoService(db)
        export_result = await service.export_memo(
            memo_id=memo_id,
            format=format
        )
        
        if not export_result:
            raise HTTPException(status_code=404, detail="Memo not found")
        
        return export_result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/memos/{memo_id}/sections/{section}")
async def get_memo_section(
    memo_id: str,
    section: MemoSection,
    db: Session = Depends(get_db)
):
    """
    Get a specific section of a memo.
    """
    try:
        service = MemoService(db)
        section_content = await service.get_memo_section(
            memo_id=memo_id,
            section=section
        )
        
        if not section_content:
            raise HTTPException(status_code=404, detail="Memo or section not found")
        
        return section_content
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/memos/{memo_id}/sections/{section}")
async def update_memo_section(
    memo_id: str,
    section: MemoSection,
    content: str,
    db: Session = Depends(get_db)
):
    """
    Update a specific section of a memo.
    """
    try:
        service = MemoService(db)
        result = await service.update_memo_section(
            memo_id=memo_id,
            section=section,
            content=content
        )
        
        if not result:
            raise HTTPException(status_code=404, detail="Memo not found")
        
        return {"message": "Section updated successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/memos/{memo_id}/citations")
async def get_memo_citations(
    memo_id: str,
    section: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get citations for a memo or specific section.
    """
    try:
        service = MemoService(db)
        citations = await service.get_memo_citations(
            memo_id=memo_id,
            section=section
        )
        
        if not citations:
            raise HTTPException(status_code=404, detail="Memo not found")
        
        return citations
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/memos/{memo_id}/review")
async def review_memo(
    memo_id: str,
    approved: bool,
    review_notes: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Review and approve/reject a memo.
    """
    try:
        service = MemoService(db)
        result = await service.review_memo(
            memo_id=memo_id,
            approved=approved,
            review_notes=review_notes
        )
        
        if not result:
            raise HTTPException(status_code=404, detail="Memo not found")
        
        return {
            "message": f"Memo {'approved' if approved else 'rejected'} successfully",
            "status": result.get("status")
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/memos/{memo_id}/publish")
async def publish_memo(
    memo_id: str,
    db: Session = Depends(get_db)
):
    """
    Publish a memo (make it publicly accessible).
    """
    try:
        service = MemoService(db)
        result = await service.publish_memo(memo_id=memo_id)
        
        if not result:
            raise HTTPException(status_code=404, detail="Memo not found")
        
        return {
            "message": "Memo published successfully",
            "public_url": result.get("public_url")
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/memos/templates")
async def get_memo_templates(
    db: Session = Depends(get_db)
):
    """
    Get available memo templates.
    """
    try:
        service = MemoService(db)
        templates = await service.get_memo_templates()
        return templates
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/memos/templates")
async def create_memo_template(
    template_data: MemoCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new memo template.
    """
    try:
        service = MemoService(db)
        template = await service.create_memo_template(template_data=template_data)
        return template
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
