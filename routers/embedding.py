from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pathlib import Path
import os
from typing import List
from sentence_transformers import SentenceTransformer
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from database import get_db
from models.source import Source
from models.model import Model
import olefile
import io

router = APIRouter()

@router.post("/save_embedding")
async def save_embedding(
    db: Session = Depends(get_db)
):
    docu_path = Path("docu")
    
    if not docu_path.exists():
        raise HTTPException(status_code=404, detail="docu directory not found")
    
    embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    
    all_documents = []
    
    for file_path in docu_path.glob("**/*"):
        if file_path.is_file():
            try:
                documents = []
                
                if file_path.suffix.lower() == '.pdf':
                    loader = PyPDFLoader(str(file_path))
                    documents = loader.load()
                elif file_path.suffix.lower() in ['.docx', '.doc']:
                    loader = Docx2txtLoader(str(file_path))
                    documents = loader.load()
                elif file_path.suffix.lower() in ['.txt', '.md']:
                    loader = TextLoader(str(file_path), encoding='utf-8')
                    documents = loader.load()
                elif file_path.suffix.lower() == '.hwp':
                    # HWP 파일 처리 (olefile 사용)
                    try:
                        with open(file_path, 'rb') as f:
                            file_content = f.read()
                        
                        ole = olefile.OleFileIO(io.BytesIO(file_content))
                        encoded_text = ole.openstream('PrvText').read()
                        text_content = encoded_text.decode('utf-16')
                        ole.close()
                        
                        # Create a document-like object for consistency
                        from langchain.schema import Document
                        documents = [Document(page_content=text_content, metadata={"source": str(file_path)})]
                    except Exception as hwp_error:
                        print(f"HWP 파일 처리 중 오류: {hwp_error}")
                        text_content = ""
                        documents = []
                else:
                    continue
                
                for doc in documents:
                    chunks = text_splitter.split_text(doc.page_content)
                    for i, chunk in enumerate(chunks):
                        embedding_vector = embedding_model.encode(chunk).tolist()
                        
                        source = Source(
                            model_idx=1,  # 고정값 사용
                            name=f"{file_path.name}_{i}",
                            data=embedding_vector
                        )
                        db.add(source)
                        all_documents.append({
                            "file": file_path.name,
                            "chunk": i,
                            "content": chunk[:100] + "..."
                        })
                        
            except Exception as e:
                print(f"Error processing {file_path}: {str(e)}")
                continue
    
    try:
        db.commit()
        return {
            "status": "success",
            "message": f"Embedded {len(all_documents)} document chunks",
            "documents": all_documents[:10]
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))