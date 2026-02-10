from fastapi import APIRouter, Response
from app.services import facade
from typing import List

router = APIRouter()

@router.get("/", response_model=dict)
def get_stats():
    return facade.stats()
