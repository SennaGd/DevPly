import { fetch_request } from "#lib/core/fetch"

export interface CreatePayload{
	table: string
	project_id: string
	title: string
	description: string
	status: number 
	requirement_id: number | null
}

//	table: str					# requirement, tasks or tests
//	project_id: int				# project_id 
//	title: str					# title
//	description: str			# description
//	status:  int				# status
//	requirement_id:	int	| None	# if table != "requirements" require int
export async function createItem(payload: CreatePayload) {
	try {
		console.log("creating item")
		console.log(payload)
		const res = await fetch_request(
			"/items/create", 
			"POST",	true, 
			{
				"table":payload.table,
				"project_id":payload.project_id, 
				"title":payload.title,
				"description":payload.description,
				"status":0,
				"requirement_id": payload.requirement_id
			}
		)
	} catch(err) {
		console.log("error creating item",err)
	}
}

