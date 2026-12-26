import logging

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from ..geometry_parser import solve_geometry_problem
from ..schemas import GeometryParseIn, GeometryParseOut
from ..security import enforce_rate_limit

logger = logging.getLogger("sagedawn.geometry")
router = APIRouter(prefix="/api/geometry", tags=["geometry"])


@router.post("/parse", response_model=GeometryParseOut)
def parse_geometry_endpoint(payload: GeometryParseIn, request: Request):
    enforce_rate_limit(request, "geometry_parse", max_requests=10, window_seconds=60)
    try:
        return solve_geometry_problem(payload.problem_text)
    except Exception:
        logger.warning("Geometry parse failed", exc_info=True)
        return JSONResponse(
            status_code=422,
            content={
                "detail": "Không thể phân tích đề bài hình học. Vui lòng kiểm tra lại biểu thức hoặc mô tả hình khối.",
                "code": "geometry_parse_error",
            },
        )
