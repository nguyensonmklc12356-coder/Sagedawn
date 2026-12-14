from fastapi import APIRouter, HTTPException
from ..geometry_parser import solve_geometry_problem
from ..schemas import GeometryParseIn, GeometryParseOut

router = APIRouter(prefix="/api/geometry", tags=["geometry"])


@router.post("/parse", response_model=GeometryParseOut)
def parse_geometry_endpoint(payload: GeometryParseIn):
    try:
        return solve_geometry_problem(payload.problem_text)
    except Exception as exc:
        raise HTTPException(status_code=422, detail=f"Không thể phân tích đề bài: {exc}")

