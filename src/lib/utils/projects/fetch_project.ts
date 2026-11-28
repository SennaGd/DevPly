import { fetch_request } from "#lib/core/fetch.ts";

export interface ProjectPayload{
	project_id:string
}


export async function fetchProject(payload: ProjectPayload) {
	try {
		const res = await fetch_request("/projects/get/one", "POST", true , {"project_id":payload.project_id})
		const data = await res.json()
		return data
	} catch(err) {
		console.log(err)
	}
}
