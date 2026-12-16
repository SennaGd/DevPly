from . import *

router = APIRouter(prefix="/items", tags=["Items"])

VALID_TABLES = {"requirements", "tasks", "tests"}


def validate_table(table: str) -> str:
	#Ensure table name is one of the supported item tables.
	if table not in VALID_TABLES:
		raise HTTPException(400, "Invalid table")
	return table


def is_user_in_project(cur: Cursor, user_id: int, project_id: int) -> bool:
	# Return True when the user created the project or has an invite to it.
	creator = cur.execute(
		"SELECT 1 FROM projects WHERE creator_id = ? AND id = ?",
		(user_id, project_id),
	).fetchone()
	if creator:
		return True

	invite = cur.execute(
		"SELECT 1 FROM invites WHERE user_id = ? AND project_id = ?",
		(user_id, project_id),
	).fetchone()
	return invite is not None


def sync_requirement_status(cur: Cursor, requirement_id: int) -> None:
	# Set requirement status to 1 when it has tasks and tests, all completed, else 0.
	task_statuses = cur.execute(
		"SELECT status FROM tasks WHERE requirement_id = ?",
		(requirement_id,),
	).fetchall()
	test_statuses = cur.execute(
		"SELECT status FROM tests WHERE requirement_id = ?",
		(requirement_id,),
	).fetchall()
	new_status = 1 if (
		task_statuses
		and all(row[0] == 1 for row in task_statuses)
		and test_statuses
		and all(row[0] == 1 for row in test_statuses)
	) else 0
	cur.execute(
		"UPDATE requirements SET status = ? WHERE id = ?",
		(new_status, requirement_id),
	)


@router.post("/create")
async def create_item(data: CreateItemRequest, access_token: str | None = Cookie(None)):
	if not access_token:
		raise HTTPException(401, "not logged in")

	table = validate_table(data.table)
	if table != "requirements" and data.requirement_id is None:
		raise HTTPException(404, "missing requirement id")
	if table == "requirements" and data.status != 0:
		raise HTTPException(400, "Requirement must have at least one task before it can be completed")

	conn = connect_db()
	cur = conn.cursor()

	try:
		decode_payload(access_token)
		if table == "requirements":
			cur.execute(
				"INSERT INTO requirements (project_id, title, description, status) VALUES (?, ?, ?, ?)",
				(data.project_id, data.title, data.description, 0),
			)
		elif table == "tasks":
			cur.execute(
				"INSERT INTO tasks (requirement_id, project_id, title, description, status) VALUES (?, ?, ?, ?, ?)",
				(data.requirement_id, data.project_id, data.title, data.description, data.status),
			)
			sync_requirement_status(cur, data.requirement_id)
		else:
			cur.execute(
				"INSERT INTO tests (requirement_id, project_id, title, description, status) VALUES (?, ?, ?, ?, ?)",
				(data.requirement_id, data.project_id, data.title, data.description, data.status),
			)
			sync_requirement_status(cur, data.requirement_id)

		conn.commit()
		return {"message": "success"}
	finally:
		cur.close()
		conn.close()


@router.post("/get/all")
async def get_all_requirements(data: GetItemRequest, access_token: str | None = Cookie(None)):
	if not access_token:
		raise HTTPException(401, "Not logged in")

	if not data.project_id:
		raise HTTPException(404, "Invalid project_id")

	table = validate_table(data.table)

	conn = connect_db()
	cur = conn.cursor()

	try:
		payload = decode_payload(access_token)
		if len(payload) < 0:
			raise HTTPException(401, "Invalid cookie")

		try:
			project_id = int(data.project_id)
		except ValueError:
			raise HTTPException(404, "Invalid project_id")

		is_user_in_project(cur, payload["uid"], project_id)

		items = cur.execute(
			f"SELECT * FROM {table} WHERE project_id = ?",
			(project_id,),
		).fetchall()

		return {"message": items}
	finally:
		cur.close()
		conn.close()


class changeRequest (BaseModel):
	project_id: str 
	table: str
	item_id: int
	state: int

@router.post("/change/state")
async def create_change(data: changeRequest, access_token: str | None = Cookie(None)):
	if not access_token:
		raise HTTPException(401, "not logged in")

	table = validate_table(data.table)
	if data.state not in (0, 1):
		raise HTTPException(400, "Invalid state")

	try:
		project_id = data.project_id
	except ValueError:
		raise HTTPException(400, "Invalid project_id")

	conn = connect_db()
	cur = conn.cursor()
	print(data)
	try:
		payload = decode_payload(access_token)
		if len(payload) < 0:
			raise HTTPException(401, "Invalid cookie")

		if not is_user_in_project(cur, payload["uid"], int(data.project_id)):
			return {"message": "not validated"}

		if table == "requirements":
			print(data, project_id)
			req_row = cur.execute(
				"SELECT id FROM requirements WHERE id = ? AND project_id = ?",
				(data.item_id, project_id),

			).fetchone()
			print(data.item_id, project_id)
			if not req_row:
				raise HTTPException(406, "Requirement not found")

			if data.state == 1:
				task_statuses = cur.execute(
					"SELECT status FROM tasks WHERE requirement_id = ?",
					(data.item_id,),
				).fetchall()
				if not task_statuses:
					raise HTTPException(400, "Requirement must have at least one task")
				if any(row[0] != 1 for row in task_statuses):
					raise HTTPException(400, "All tasks for this requirement must be completed")
				test_statuses = cur.execute(
					"SELECT status FROM tests WHERE requirement_id = ?",
					(data.item_id,),
				).fetchall()
				if not test_statuses:
					raise HTTPException(400, "Requirement must have at least one test")
				if any(row[0] != 1 for row in test_statuses):
					raise HTTPException(400, "All tests for this requirement must be completed")

			cur.execute(
				"UPDATE requirements SET status = ? WHERE id = ?",
				(data.state, data.item_id),
			)
		elif table == "tasks":
			print(data.item_id, project_id)
			task_row = cur.execute(
				"SELECT requirement_id FROM tasks WHERE id = ? AND project_id = ?",
				(data.item_id, project_id),
			).fetchone()
			print(task_row)
			if not task_row:
				raise HTTPException(404, "Task not found")

			cur.execute(
				"UPDATE tasks SET status = ? WHERE id = ?",
				(data.state, data.item_id),
			)
			if task_row[0] is not None:
				sync_requirement_status(cur, task_row[0])
		else:
			test_row = cur.execute(
				"SELECT requirement_id FROM tests WHERE id = ? AND project_id = ?",
				(data.item_id, project_id),
			).fetchone()
			if not test_row:
				raise HTTPException(404, "Test not found")

			cur.execute(
				"UPDATE tests SET status = ? WHERE id = ?",
				(data.state, data.item_id),
			)
			if test_row[0] is not None:
				sync_requirement_status(cur, test_row[0])

		conn.commit()
		return {"message": "success"}
	finally:
		cur.close()
		conn.close()


class FetchItemRequest(BaseModel):
	project_id: str
	table:		str
	item_id:	int	
	get_table:	str | None

# returns True if user is in project 
def validate_project_user(project_id: str, user_id: str, conn: Connection):
	if not conn:
		return False
	
	cur = conn.cursor()

	creator = cur.execute("SELECT * FROM projects WHERE creator_id=?", (user_id,)).fetchall()
	if creator: 
		print(creator)
		print("creator")
		return True # return true if user is creator
		

	invited = cur.execute(
			"SELECT * FROM invites WHERE user_id = ? AND status = 'joined' AND project_id = ?",
			(user_id, project_id,)
	).fetchone()

	if invited:
		print("invited")
		print(invited)
		return True

	return False

@router.post("/get/one")
async def fetch_one_project(data: FetchItemRequest, access_token: str | None = Cookie(None)):
	conn = connect_db()
	cur = conn.cursor()

	if not access_token:
		raise HTTPException(status_code=401, detail="Not logged in")

	try:
		payload = decode_payload(access_token)
		userId = payload["uid"]
		if data.project_id != None:
			project_id = data.project_id
		validated = validate_project_user(project_id, userId, conn)

		if validated and data.get_table:
			return {"message":cur.execute(
				f"SELECT {data.get_table} FROM {data.table} WHERE id = ?", 
				(data.item_id,)
			).fetchone()}
		elif validated and data.get_table == None:
			return {"message":cur.execute(
				f"SELECT * FROM {data.table} WHERE id = ?", 
				(data.item_id,)
			).fetchone()}
		else:
			return {"message":"No access"}

	except jwt.ExpiredSignatureError:
		raise HTTPException(401, "Session expired, please log in again")

	except jwt.InvalidTokenError:
		raise HTTPException(401, "Invalid token")
