import os
import pandas as pd
from app.core.config import settings
from app.utils.logging import logger
from app.models.profile_schema import ColumnStats, ProfileResponse
from typing import Optional

def profile_dataset(dataset_id: str) -> Optional[ProfileResponse]:

    # Map dataset_id to filename
    # Expect file named <dataset_id>.* in DATA_DIR
    files = os.listdir(settings.DATA_DIR)
    match = next((f for f in files if f.startswith(dataset_id)), None)
    if not match:
        logger.error(f"No dataset found for ID {dataset_id}")
        return None
    path = os.path.join(settings.DATA_DIR, match)
    df = pd.read_csv(path) if path.endswith(".csv") else pd.read_excel(path) if path.endswith((".xlsx", ".xls")) else pd.read_json(path)
    logger.info(f"Profiling dataset {path}")
    cols = {}
    for col in df.columns:
        series = df[col]
        cols[col] = ColumnStats(
            dtype=str(series.dtype),
            missing_count=int(series.isna().sum()),
            unique_count=int(series.nunique(dropna=True)),
            sample_values=series.dropna().unique()[:5].tolist()
        )
    return ProfileResponse(
        dataset_id=dataset_id,
        n_rows=df.shape[0],
        n_columns=df.shape[1],
        columns=cols
    )
