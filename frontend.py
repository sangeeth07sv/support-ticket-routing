from fastapi import APIRouter
from fastapi.responses import HTMLResponse

from page import demo

router = APIRouter()


@router.get("/ticket-routing", response_class=HTMLResponse)
def ticket_demo():
    return demo("Support Ticket Routing & Review", "ticket", "Route synthetic support tickets and inspect how confidence affects human review. The evaluation uses nine held-out examples.", "I was charged twice on my latest invoice.", True)
