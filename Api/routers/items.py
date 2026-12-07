from . import *

router = APIRouter(prefix="/items", tags=["Items"])

@router.post("/create")
async def create_item(data: CreateItemRequest, access_token: str | None = Cookie(None)):
	conn = connect_db()
	cur = conn.cursor()
	print("data", data)

	if data.table == "tests":
		linkedRow = "task_id"
	else:
		linkedRow = "requirement_id"

	if not access_token:
		raise HTTPException(401, "not logged in")
	
	if data.table != "requirements" and data.requirement_id == None:
		raise HTTPException(404, "missing requirement id")

	try:
		if data.table == "requirements":
			res = cur.execute(	
				f"INSERT INTO {data.table} (project_id, title, description, status) VALUES (?, ?, ?, ?)",
				(data.project_id, data.title, data.description, data.status,)
			)			
			print(res)
		else:
			res = cur.execute(
				f"INSERT INTO {data.table} ({linkedRow}, project_id, title, description, status) VALUES (?, ?, ?, ?, ?)",
				(data.requirement_id, data.project_id, data.title, 
				 data.description, data.status,)
			)			
			print(res)

		# save changes
		conn.commit()
		cur.close()
	except jwt.ExpiredSignatureError:
		raise HTTPException(401, "Session expired, please log in again")

	except jwt.InvalidTokenError:
		raise HTTPException(401, "Invalid token")




@router.post("/get/all")
async def get_all_requirements(data: GetItemRequest, access_token: str | None = Cookie(None)):
	conn = connect_db()
	cur = conn.cursor()

	if not access_token:
		raise HTTPException(401, "Not logged in")

	if not data.project_id:	
		raise HTTPException(404, "Invalid project_id")

	try:
		payload = decode_payload(access_token)

		if len(payload) < 0:
			raise HTTPException(401, "Invalid cookie")
		
		project_creator = cur.execute(
			"SELECT * FROM projects WHERE creator_id = ? AND id = ?",
			(payload["uid"], data.project_id,)
		).fetchone()

		# check if user is creator
		if project_creator:
			items = cur.execute(
					f"SELECT * FROM projects WHERE id = ?",
					(data.project_id,)).fetchall()
			if not items:
				return {"message":[]} # return empty
		
		# check if user is in project
		invites = cur.execute(
			"SELECT * FROM invites WHERE user_id = ?",
			(payload["uid"],)
		).fetchall()

		validated = False
		for invite in invites:
			project_id = invite[2]

			project = cur.execute(
				"SELECT * FROM projects WHERE id = ?",
				(project_id,)
			).fetchone()

			if project_id == project[0]:
				validated = True
				break # success

		# all requirements
		requirements = cur.execute(
			f"SELECT * FROM {data.table} WHERE project_id = ?",
			(data.project_id,)
		).fetchall()

		return {"message":requirements}	

	except jwt.ExpiredSignatureError:
		raise HTTPException(401, "Session expired, please log in again")

	except jwt.InvalidTokenError:
		raise HTTPException(401, "Invalid token")

class changeRequest (BaseModel):
	project_id: str 
	table: str
	item_id: int
	state: int

@router.post("/change/state")
async def create_change(data: changeRequest, access_token: str | None = Cookie(None)):
	conn = connect_db()
	cur = conn.cursor()
	
	if not access_token:
		raise HTTPException(401, "not logged in")
	
			
	payload = decode_payload(access_token)
	if len(payload) < 0:
		raise HTTPException(401, "Invalid cookie")

	validated = False

	project_creator = cur.execute(
		"SELECT * FROM projects WHERE creator_id = ? AND id = ?",
		(payload["uid"], data.project_id,)
	).fetchone()

	# check if user is creator
	if project_creator:
		items = cur.execute(
				f"SELECT * FROM projects WHERE id = ?",
				(data.project_id,)).fetchall()
		if items:
			validated = True

	# check if user is creator
	if project_creator:
		items = cur.execute(
				f"SELECT * FROM projects WHERE id = ?",
				(data.project_id,)).fetchall()
		if not items:
			return {"message":[]} # return empty
	
	# check if user is in project
	invites = cur.execute(
		"SELECT * FROM invites WHERE user_id = ?",
		(payload["uid"],)
	).fetchall()

	for invite in invites:
		project_id = invite[2]

		project = cur.execute(
			"SELECT * FROM projects WHERE id = ?",
			(project_id,)
		).fetchone()
		if project_id == project[0]:
			validated = True
			break # success

	cur.execute(f"""
		UPDATE {data.table} SET status = '{data.state}' WHERE id = ?""", (data.item_id,)
			 )
	conn.commit()
	cur.close()

	if validated:
		return {"message":"success"}
	else:
		return {"message":"not validated"}
