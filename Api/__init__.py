# encoding, decoding
import jwt, os
from datetime import datetime, timedelta, timezone 
from fastapi_mcp import FastApiMCP, AuthConfig
# fastapi stuff
from fastapi import (
	FastAPI, 
	HTTPException, 
	Response, 
	Cookie,
	Depends,
)
from fastapi.middleware.cors import CORSMiddleware

# database 
from sqlmodel import Field
from pydantic import BaseModel
import sqlite3

# env & path
from dotenv import load_dotenv
from pathlib import Path

# utilities
from .utils.database import connect_db
from .utils.env import ADDRESS,WEB_PORT
from typing import Any

# routers
from .routers.auth import router as authRouter
from .routers.projects import router as projectsRouter 
from .routers.users import router as userRouter
from .routers.roles import router as roleRouter
from .routers.invites import router as inviteRouter
from .routers.requirements import router as requirementRouter
from .routers.items import router as itemRouter
