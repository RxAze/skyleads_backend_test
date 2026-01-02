from fastapi import FastAPI, APIRouter, Depends

from app.schemas.leads import LeadQueryResponse, LeadQuery

from app.services.leads_service import LeadsService
from app.stubs.clickhouse_stubs import ClickhouseStub


router = APIRouter(prefix="/api/v1/leads", tags=["Leads"])

clickhouse_stub = ClickhouseStub()

leads_service = LeadsService(clickhouse_stub)


def get_leads_service() -> LeadsService:
    return leads_service


@router.post("/query",response_model=LeadQueryResponse)
async def query_leads(
    payload: LeadQuery, service: LeadsService = Depends(get_leads_service)
):
    return service.query(payload)