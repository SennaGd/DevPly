from . import *

router = APIRouter(prefix="/items", tags=["Items"])

@router.post("/create")
async def create_item(data: CreateItemRequest, access_token: str | None = Cookie(None)):
	conn = connect_db()
	cur = conn.cursor()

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
				f"INSERT INTO {data.table} (requirement_id, project_id, title, description, status) VALUES (?, ?, ?, ?, ?)",
				(data.requirement_id, data.project_id, data.title, 
				 data.description, data.status,)
			)			
			print(res)
		conn.commit()
		cur.close()
	except jwt.ExpiredSignatureError:
		raise HTTPException(401, "Session expired, please log in again")

	except jwt.InvalidTokenError:
		raise HTTPException(401, "Invalid token")

@router.post("/get/all")
async def get_items(data: GetItemRequest, access_token: str | None = Cookie(None)):
	conn = connect_db()
	cur = conn.cursor()

	if not access_token:
		raise HTTPException(401, "not logged in")

	try:
		items = cur.execute(
			f"SELECT * FROM {data.table} WHERE project_id = ?",
			(data.project_id,)
			
		).fetchall()

		if len(items) < 0:
			raise HTTPException(401, "no items retrieved")

		return {"message":items}

	except jwt.ExpiredSignatureError:
		raise HTTPException(401, "Session expired, please log in again")

	except jwt.InvalidTokenError:
		raise HTTPException(401, "Invalid token")
