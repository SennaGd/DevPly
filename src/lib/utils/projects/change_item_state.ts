import { fetch_request } from "#lib/core/fetch"

export interface changeStatePayload {
	project_id: string
	table: string
	item_id: number
	state: number
}

export async function changeState(payload: changeStatePayload) {
	const res = await fetch_request(
		"/items/change/state", "POST", true, payload
	)

	if (!res) {
		return false 
	}
	const data = await res.json().catch(() => ({}))
	if (!res.ok) {
		return false
	}
	return data.message

}
