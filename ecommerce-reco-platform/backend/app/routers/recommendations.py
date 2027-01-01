from fastapi import APIRouter, Query

from ml.recommendation.serve import RANK_PRODUCTS, describe_recommendations

from ..database import query

router = APIRouter()


@router.get("")
def recommend(user_id: str = Query("", max_length=128), n: int = Query(6, ge=1, le=30)):
    return describe_recommendations(query(RANK_PRODUCTS, [user_id.strip(), n]))
