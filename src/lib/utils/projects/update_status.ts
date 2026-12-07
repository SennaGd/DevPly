import { fetch_request } from "#lib/core/fetch"

export interface StatusPayload {
	table: "tasks" | "tests"
	id: number
	project_id: string
	status: 0 | 1
}

export async function updateItemStatus(payload: StatusPayload) {
	const res = await fetch_request("/items/status", "POST", true, {
		table: payload.table,
		id: payload.id,
		project_id: payload.project_id,
		status: payload.status,
	})

	const data = await res.json().catch(() => ({}))
	if (!res.ok) {
		const detail = typeof data?.detail === "string" ? data.detail : "Could not update status"
		throw new Error(detail)
	}
	return data
}
