import { fetch_request } from "#lib/core/fetch"
export interface RequirementsPayload {
	project_id: string
}
export async function fetchRequirements(payload: RequirementsPayload) {
	try {
		const res = await fetch_request("/requirements/get/all", "POST", true, {"project_id":payload.project_id})
		const data = await res.json()
		return data.message
	} catch(err) {
		console.log("error fetching requirements",err)
	}
}
