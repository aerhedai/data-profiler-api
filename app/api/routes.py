from fastapi import APIRouter, HTTPException, Query
from app.services.profiler import profile_dataset
from app.models.profile_schema import ProfileResponse

router = APIRouter()

@router.get("/profile", response_model=ProfileResponse, summary="Profile uploaded dataset")
async def profile(dataset_id: str = Query(..., description="Unique file identifier returned by uploader")):
    result = profile_dataset(dataset_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return result
