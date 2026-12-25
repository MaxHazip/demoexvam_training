from fastapi.templating import Jinja2Templates
from fastapi import APIRouter, Request, Depends
from fastapi.responses import HTMLResponse
from app.core.security import get_user_from_token

templates = Jinja2Templates(directory="app/templates")

templates_router = APIRouter()

@templates_router.get(
    "/register",
    response_class=HTMLResponse,
)
async def register_page(
    request: Request
):

    return templates.TemplateResponse(
        request=request,
        name="register.html"
    )

@templates_router.get(
    "/login",
    response_class=HTMLResponse,
)
async def login_page(
    request: Request
):

    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )

@templates_router.get(
    "/dashboard",
    response_class=HTMLResponse,
    dependencies=[Depends(get_user_from_token)]
)
async def dashbord_page(
    request: Request
):

    return templates.TemplateResponse(
        request=request,
        name="dashbord.html"
    )