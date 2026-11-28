from . import *

router = APIRouter(prefix="/requirements", tags=["Requirements"])


class ProjectRequest(BaseModel):
	project_id: int

@router.post("/get/all")
async def get_all_requirements(data: ProjectRequest , access_token: str | None = Cookie(None)):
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

		print(project_creator)
		if project_creator:
			requirements = cur.execute(
					"SELECT * FROM requirements WHERE project_id = ?",
					(data.project_id,)
			).fetchall()
			if requirements:
				return {"message":requirements}
			else:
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
		print(validated)			

		# all requirements
		requirements = cur.execute(
			"SELECT * FROM requirements WHERE project_id = ?",
			(data.project_id,)
		).fetchall()

		return {"message":requirements}	

	except jwt.ExpiredSignatureError:
		raise HTTPException(401, "Session expired, please log in again")

	except jwt.InvalidTokenError:
		raise HTTPException(401, "Invalid token")


@router.post("/create")
async def create_requirement(data, access_token: str | None = Cookie(None)):
	conn = connect_db()
	cur = conn.cursor()

	if not access_token:
		raise HTTPException(401, "not logged in")
	
	try:
		...	

	except jwt.ExpiredSignatureError:
		raise HTTPException(401, "Session expired, please log in again")

	except jwt.InvalidTokenError:
		raise HTTPException(401, "Invalid token")


#class changeReqRequest(BaseModel):

#@router.post("/change")
#async def change_requirement_state(data: , access_token: str | None = Cookie(None)):
#	conn = connect_db()
#	cur = conn.cursor()
#
#	if not access_token:
#		raise HTTPException(401, "Not logged in")
#	
#	# check if invite exists on users account
#	payload = decode_payload(access_token)
#	if not payload:
#		raise HTTPException(401, "Invalid cookie")
#
#	inviteReq = cur.execute(
#		"SELECT * FROM invites WHERE user_id = ?", (payload["uid"])
#	).fetchall()	
#
#	if len(inviteReq) < 0:
#		raise HTTPException(401, "invalid request") # user was not invited
#	
#	if data.state== 0:
#		status = "awaiting"
#	elif data.state == 1:
#		status = "accepted"
#	elif data.state == 2:
#		status = "declined"
#	else:
#		raise HTTPException(404, "invalid state")
#	cur.execute(
#		f"UPDATE invites SET status = '{status}' WHERE id = ?", (data.invite_id,)
#	)
#	conn.commit()
#	cur.close()
#
#	return {"message":"success"}
#

