from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from datetime import date
class LeadFilters(BaseModel):
    states: Optional[List[str]] = None
    cities: Optional[str] = None
    county: Optional[str] = None
    zip: Optional[str] = None
    minAge: Optional[int] = Field(default=None, ge=18, le=100)
    maxAge: Optional[int] = Field(default=None,ge=18, le=100)
    minCredit: Optional[int] = Field(default=None, ge=300, le=900)
    maxCredit: Optional[int] = Field(default=None, ge=300, le=900)


class LeadQuery(BaseModel):
    filters: LeadFilters = LeadFilters()
    limit: int = Field(default=1000, le=5000, ge=1)
    offset: int = Field(default=0, ge=0)
    fetchdata: bool=True
    groupByState: bool = False


class LeadOut(BaseModel):
    phone: str
    first_name: str
    last_name: str
    address: str
    city: str
    state: str
    zip: int
    county: str
    dob_date: date
    email: str
    row_hash: str



class LeadQueryResponse(BaseModel):
    data: List[LeadOut]
    total: int
    limit: int
    offset: int
    stateCount: Optional[Dict[str, int]] = None