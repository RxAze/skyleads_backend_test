from datetime import date
from typing import List, Optional, Dict, Tuple

from app.schemas.leads import LeadFilters

def ageCalculation(dob: date, today: Optional[date] = None) -> int:

    today = date.today()

    age = today.year - dob.year
    if(dob.month < today.month and dob.day < today.day):
        age -= 1
    return age


class ClickhouseStub:

    def __init__(self):
        self._leads = [
            {
                "phone": "+1234567890",
                "first_name": "John",
                "last_name": "Doe",
                "address": "123 Main St",
                "city": "Los Angeles",
                "state": "CA",
                "zip": "90001",
                "county": "Los Angeles County",
                "dob_date": date(1980, 1, 15),
                "email": "john@example.com",
                "row_hash": "abc123",
                "credit_score": 700
            },
            {
                "phone": "+18134017557",
                "first_name": "Ridvan",
                "last_name": "Huseynli",
                "address": "3850 WoodSpring Ln",
                "city": "Tampa",
                "state": "FL",
                "zip": "33613",
                "county": "Hillsborough",
                "dob_date": date(2005, 5, 27),
                "email": "ridvanhuseynli85@gmail.com",
                "row_hash": "ridi123",
                "credit_score": 795
            }
        ]

    def query_leads(self, filters: LeadFilters, limit: int, offset: int, fetch_data: bool, groupBy: bool) -> Tuple[List[dict], int, Optional[Dict[str, int]]]:
        filtered = []
        for lead in self._leads:
            if filters.states and lead["state"] not in filters.states:
                continue
            if filters.cities:
                if lead["city"].lower() not in filters.cities.lower():
                    continue
            if filters.county:
                if lead["county"].lower() not in filters.county.lower():
                    continue

            if filters.zip and lead["zip"] != filters.zip:
                continue

            age = ageCalculation(lead["dob_date"])

            if filters.minAge is not None and age< filters.minAge:
                continue

            if filters.maxAge is not None and age > filters.maxAge:
                continue

            creditscore = lead.get("credit_score", 0)
            
            if filters.minCredit and creditscore< filters.minCredit:
                continue

            if filters.maxCredit and creditscore > filters.maxCredit:
                continue
            # It adds the leads that are matching with filters.
            filtered.append(lead)

            #Getting the count of leads from result
        total_leads = len(filtered)

        states_count = None

        if groupBy:
            states_count = {}
            for lead in filtered:
                stateCount = lead["state"]
                states_count[stateCount] = states_count.get(stateCount, 0) + 1

        page = filtered[offset: offset + limit]

        if not fetch_data:
            page = []

        page_out = []
        for lead in page:
            leads_copy = dict(lead)
            page_out.append(leads_copy)

        return page_out, total_leads, states_count

