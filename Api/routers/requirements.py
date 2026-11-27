from . import *

router = APIRouter(prefix="/requirements", tags=["Requirements"])


class ProjectRequest(BaseModel):
	projectId: int

@router.post("/get/all")
async def get_all_requirements(data: ProjectRequest , access_token: str | None = Cookie(None)):
	conn = connect_db()
	cur = conn.cursor()

	if not access_token:
		raise HTTPException(401, "Not logged in")

	if not data.projectId:	
		raise HTTPException(404, "Invalid projectId")

	try:
		payload = decode_payload(access_token)

		if len(payload) < 0:
			raise HTTPException(401, "Invalid cookie")
		
		project_creator = cur.execute(
			"SELECT * FROM projects WHERE creator_id = ? AND id = ?",
			(payload["uid"], data.projectId,)
		).fetchone()

		print(project_creator)
		if project_creator:
			requirements = cur.execute(
					"SELECT * FROM requirements WHERE project_id = ?",
					(data.projectId,)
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
			projectId = invite[2]

			project = cur.execute(
				"SELECT * FROM projects WHERE id = ?",
				(projectId,)
			).fetchone()

			if projectId == project[0]:
				validated = True
				break # success
		print(validated)			

		# all requirements
		requirements = cur.execute(
			"SELECT * FROM requirements WHERE project_id = ?",
			(data.projectId,)
		).fetchall()

		return {"message":requirements}	

	except jwt.ExpiredSignatureError:
		raise HTTPException(401, "Session expired, please log in again")

	except jwt.InvalidTokenError:
		raise HTTPException(401, "Invalid token")
