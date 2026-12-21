
from utils.codec import decode_payload
from . import *

app = FastAPI()
app.add_middleware(
	CORSMiddleware,
    allow_origins=[
		ADDRESS,
		f"http://127.0.0.1:{WEB_PORT}"
	],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(authRouter)
app.include_router(projectsRouter)
app.include_router(userRouter)
app.include_router(roleRouter)
app.include_router(inviteRouter)
app.include_router(requirementRouter)
app.include_router(itemRouter)

@app.get("/api/projects/{project_id}/requirements", operation_id="get_project_requirements")
async def get_requirements(project_id: str, payload: dict = Depends(decode_payload)):
	"""Fetches all requirements from a project, retrieves the "id", "title", "status" from a requirement"""
	conn = connect_db()
	try:
		cur = conn.cursor()
		requirements = cur.execute(
			"SELECT id, title, status FROM requirements WHERE project_id = ?;", 
			(project_id,)
		).fetchall()
	finally:
		conn.close()
	
	return [
		{"id": requirement[0], "title": requirement[1], "status": requirement[2]}
		for requirement in requirements 
	]

@app.get("/api/projects/{project_id}/tasks", operation_id="get_project_tasks")
async def get_tasks(project_id: str, payload: dict = Depends(decode_payload)):
	"""Fetches all tasks from a project, retrieves the "id", "title", "status" and "requirement_id" from a requirement"""
	conn = connect_db()
	try:
		cur = conn.cursor()
		tasks = cur.execute(
			"SELECT id, title, status, requirement_id FROM tasks WHERE project_id = ?;", 
			(project_id,)
		).fetchall()
	finally:
		conn.close()
	
	return [
			{"id": task[0], "title": task[1], "status": task[2], "requirement_id":task[3]}
		for task in tasks 
	]


mcp = FastApiMCP(
	app,
	include_operations=[
		"get_project_requirements",
		"get_project_tasks",
	],
	auth_config=AuthConfig(
		dependencies=[Depends(decode_payload)],
	),
)
mcp.mount_http()
