"""
YieldScout AI - Documents API Endpoints
Document intelligence and processing
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, UploadFile, File
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.document import Document, DocumentType, DocumentStatus
from app.schemas.document import (
    DocumentCreate,
    DocumentResponse,
    DocumentListResponse,
    DocumentUploadResponse
)
from app.services.document import DocumentService

router = APIRouter()

@router.post("/ingest", response_model=DocumentUploadResponse)
async def ingest_document(
    property_id: str,
    document_type: DocumentType,
    file: UploadFile = File(...),
    title: Optional[str] = None,
    description: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Ingest and process a document for a property.
    
    Supports T12, rent rolls, OMs, inspection reports, and other
    real estate documents with AI-powered extraction.
    """
    try:
        service = DocumentService(db)
        
        # Create document record
        doc_data = DocumentCreate(
            property_id=property_id,
            document_type=document_type,
            title=title or file.filename,
            description=description,
            filename=file.filename,
            file_size=file.size
        )
        
        document = await service.create_document(doc_data=doc_data)
        
        # Process document with AI
        processing_result = await service.process_document(
            document_id=document.id,
            file=file
        )
        
        return DocumentUploadResponse(
            document=document,
            processing_status=processing_result.get("status"),
            extracted_data=processing_result.get("extracted_data"),
            message="Document uploaded and processing started"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{property_id}/documents", response_model=DocumentListResponse)
async def get_property_documents(
    property_id: str,
    document_type: Optional[DocumentType] = Query(None, description="Filter by document type"),
    status: Optional[DocumentStatus] = Query(None, description="Filter by processing status"),
    limit: int = Query(20, ge=1, le=100, description="Maximum number of documents"),
    db: Session = Depends(get_db)
):
    """
    Get documents for a specific property.
    """
    try:
        service = DocumentService(db)
        documents = await service.get_property_documents(
            property_id=property_id,
            document_type=document_type,
            status=status,
            limit=limit
        )
        
        return DocumentListResponse(
            documents=documents,
            total=len(documents),
            property_id=property_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/documents/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: str,
    db: Session = Depends(get_db)
):
    """
    Get a specific document by ID.
    """
    try:
        service = DocumentService(db)
        document = await service.get_document(document_id=document_id)
        
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return document
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/documents/{document_id}", response_model=DocumentResponse)
async def update_document(
    document_id: str,
    document_data: DocumentCreate,
    db: Session = Depends(get_db)
):
    """
    Update document metadata.
    """
    try:
        service = DocumentService(db)
        document = await service.update_document(
            document_id=document_id,
            document_data=document_data
        )
        
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return document
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/documents/{document_id}")
async def delete_document(
    document_id: str,
    db: Session = Depends(get_db)
):
    """
    Delete a document.
    """
    try:
        service = DocumentService(db)
        success = await service.delete_document(document_id=document_id)
        
        if not success:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return {"message": "Document deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/documents/{document_id}/process")
async def reprocess_document(
    document_id: str,
    db: Session = Depends(get_db)
):
    """
    Reprocess a document with AI extraction.
    """
    try:
        service = DocumentService(db)
        result = await service.reprocess_document(document_id=document_id)
        
        if not result:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return {
            "message": "Document reprocessing started",
            "status": result.get("status"),
            "estimated_completion": result.get("estimated_completion")
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/documents/{document_id}/extracted-data")
async def get_extracted_data(
    document_id: str,
    db: Session = Depends(get_db)
):
    """
    Get extracted data from a processed document.
    """
    try:
        service = DocumentService(db)
        data = await service.get_extracted_data(document_id=document_id)
        
        if not data:
            raise HTTPException(status_code=404, detail="Document not found or not processed")
        
        return data
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/documents/{document_id}/kpis")
async def get_document_kpis(
    document_id: str,
    db: Session = Depends(get_db)
):
    """
    Get KPIs extracted from a document.
    """
    try:
        service = DocumentService(db)
        kpis = await service.get_document_kpis(document_id=document_id)
        
        if not kpis:
            raise HTTPException(status_code=404, detail="Document not found or no KPIs extracted")
        
        return kpis
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/documents/{document_id}/anomalies")
async def get_document_anomalies(
    document_id: str,
    db: Session = Depends(get_db)
):
    """
    Get anomalies detected in a document.
    """
    try:
        service = DocumentService(db)
        anomalies = await service.get_document_anomalies(document_id=document_id)
        
        if not anomalies:
            raise HTTPException(status_code=404, detail="Document not found or no anomalies detected")
        
        return anomalies
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/documents/{document_id}/validate")
async def validate_document_data(
    document_id: str,
    db: Session = Depends(get_db)
):
    """
    Validate extracted data from a document.
    """
    try:
        service = DocumentService(db)
        validation_result = await service.validate_document_data(document_id=document_id)
        
        if not validation_result:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return validation_result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/documents/batch/{batch_id}/status")
async def get_batch_processing_status(
    batch_id: str,
    db: Session = Depends(get_db)
):
    """
    Get status of batch document processing.
    """
    try:
        service = DocumentService(db)
        status = await service.get_batch_status(batch_id=batch_id)
        
        if not status:
            raise HTTPException(status_code=404, detail="Batch not found")
        
        return status
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
