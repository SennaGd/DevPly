import { fetch_request } from "#lib/core/fetch"

export interface RequirementsPayload {
	table: string
	project_id: string
}
export async function fetchItems(payload: RequirementsPayload) {
	try {
		console.log("fetching row:", payload.table)
		const res = await fetch_request(
			"/items/get/all",
			"POST", true, 
			{"table":payload.table,"project_id":payload.project_id}
		)

		const data = await res.json()
		console.log("data",data)
		return data.message
	} catch(err) {
		console.log("error fetching requirements",err)
	}
}
