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
		return null
	}
	const data = await res.json().catch(() => ({}))
	if (!res.ok) {
		throw new Error(typeof data?.detail === "string" ? data.detail : "Could not change state")
	}
	return data.message

}
