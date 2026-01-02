from app.schemas.leads import LeadQuery

from app.stubs.clickhouse_stubs import ClickhouseStub

class LeadsService:
    def __init__(self, clickhouse: ClickhouseStub):
        self.clickhouse = clickhouse

    def query(self, req: LeadQuery) -> dict:
        data, total, states_count = self.clickhouse.query_leads(
            filters=req.filters,
            limit=req.limit,
            offset=req.offset,
            fetch_data=req.fetchdata,
            groupBy = req.groupByState
        )
        return{
            "data": data,
            "total": total,
            "limit": req.limit,
            "offset": req.offset,
            "stateCounts": states_count

        }