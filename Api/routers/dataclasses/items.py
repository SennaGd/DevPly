from . import *

class CreateItemRequest(BaseModel):
	table: str					# requirement, tasks or tests
	project_id: int				# project_id 
	title: str					# title
	description: str			# description
	status:  int				# status
	requirement_id:	int	| None	# if table != "requirements" require int

class GetItemRequest(BaseModel):
	project_id: str				# project [id]
	table: str					# requirements, tasks or tests

