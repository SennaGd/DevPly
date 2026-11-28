from . import *

router = APIRouter(prefix="/invites", tags=["Invites"])

# /invites/get/all
@router.get("/get/all")
async def get_all_invites(access_token: str | None = Cookie(None)):
	conn = connect_db()
	cur = conn.cursor()

	payload = decode_payload(access_token)

	if not access_token:
		return { "message":"not logged in" }
	
	invites = cur.execute("""
		SELECT * FROM invites WHERE user_id = ?
	""", (payload["uid"])).fetchall()

	if len(invites) < 0:
		return { "message":"no invites yet" }
	else:
		return { "message":invites}


class InviteRequest(BaseModel):
	id: int | None = Field(default=None, primary_key=True)
	user_id: int
	project_id: int
	status: str = "awaiting" # expected: awaiting, accepted, declined
	joined_at: str = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
	
# /invites/create
@router.post("/create")
async def create_invite(
		data: InviteRequest, 
		access_token: str | None = Cookie(None)
):

	conn = connect_db()
	cur = conn.cursor()

	# must be logged in
	if not access_token:
		raise HTTPException(401, "not logged in")

	# check if user is already invited to project
	check = cur.execute(
			"SELECT * FROM invites WHERE user_id = ? AND project_id = ?", 
			(data.user_id, data.project_id,)
	).fetchall()

	if len(check) > 0:
		return {"message":"user was already invited to project"}

	print(data)	
	# insert query
	cur.execute(
			"INSERT INTO invites (id, user_id, project_id, status, joined_at) VALUES (?, ?, ?, ?, ?)",
			(data.id, data.user_id, data.project_id, data.status, data.joined_at,)
	)

	conn.commit() 
	conn.close()

	return {"message":"invited user"}
	


# given state is either 0, 1, 2
# 0 = awaiting
# 1 = accepted
# 2 = declined

class changeRequest(BaseModel):
	invite_id: int
	state: int

@router.post("/change/state")
async def change_invite_state(data: changeRequest, access_token: str | None = Cookie(None)):
	conn = connect_db()
	cur = conn.cursor()

	if not access_token:
		raise HTTPException(401, "Not logged in")
	
	# check if invite exists on users account
	payload = decode_payload(access_token)
	if not payload:
		raise HTTPException(401, "Invalid cookie")

	inviteReq = cur.execute(
		"SELECT * FROM invites WHERE user_id = ?", (payload["uid"])
	).fetchall()	

	if len(inviteReq) < 0:
		raise HTTPException(401, "invalid request") # user was not invited
	
	if data.state== 0:
		status = "awaiting"
	elif data.state == 1:
		status = "accepted"
	elif data.state == 2:
		status = "declined"
	else:
		raise HTTPException(404, "invalid state")
	cur.execute(
		f"UPDATE invites SET status = '{status}' WHERE id = ?", (data.invite_id,)
	)
	conn.commit()
	cur.close()

	return {"message":"success"}
