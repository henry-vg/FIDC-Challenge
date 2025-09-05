from pydantic import BaseModel, Field
from typing import Literal
from datetime import date


class OperationsExportRequest(BaseModel):
    fidc_id: str
    date_from: date
    date_to: date


class OperationsExportResponse(BaseModel):
    location: str


class OperationsProcessItem(BaseModel):
    id: str
    asset_code: str
    operation_type: Literal["BUY", "SELL"]
    quantity: int = Field(gt=0)
    operation_date: date


class OperationsProcessRequest(BaseModel):
    fidc_id: str
    operations: list[OperationsProcessItem]


class OperationsProcessResponse(BaseModel):
    job_id: str
