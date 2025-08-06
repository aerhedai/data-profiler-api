from pydantic import BaseModel
from typing import Any, Dict, List

class ColumnStats(BaseModel):
    dtype: str
    missing_count: int
    unique_count: int
    sample_values: List[Any]

class ProfileResponse(BaseModel):
    dataset_id: str
    n_rows: int
    n_columns: int
    columns: Dict[str, ColumnStats]
