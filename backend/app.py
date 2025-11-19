from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import json

app = FastAPI(title="PipeLearn API", version="1.0.0")

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ComponentNode(BaseModel):
    id: str
    type: str
    data: Dict[str, Any]
    position: Dict[str, float]


class Edge(BaseModel):
    id: str
    source: str
    target: str


class PipelineRequest(BaseModel):
    nodes: List[ComponentNode]
    edges: List[Edge]


@app.get("/")
def root():
    return {"message": "PipeLearn API - sklearn Pipeline Builder"}


@app.get("/api/components")
def get_components():
    """Get all available sklearn components categorized"""
    from components import COMPONENT_CATALOG
    return COMPONENT_CATALOG


@app.post("/api/generate-pipeline")
def generate_pipeline(request: PipelineRequest):
    """Generate sklearn pipeline code from visual representation"""
    try:
        from pipeline_generator import PipelineGenerator

        generator = PipelineGenerator(request.nodes, request.edges)
        code = generator.generate()

        return {
            "success": True,
            "code": code,
            "pipeline_structure": generator.get_pipeline_structure()
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/validate-pipeline")
def validate_pipeline(request: PipelineRequest):
    """Validate the pipeline structure"""
    try:
        from pipeline_generator import PipelineGenerator

        generator = PipelineGenerator(request.nodes, request.edges)
        validation = generator.validate()

        return {
            "valid": validation["valid"],
            "errors": validation.get("errors", []),
            "warnings": validation.get("warnings", [])
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
