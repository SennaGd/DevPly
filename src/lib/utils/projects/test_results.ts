import { fetch_request } from "#lib/core/fetch"

export type TestResult = [number, number, number, number, string, string]

export async function fetchTestResults(project_id: string): Promise<TestResult[]> {
	const res = await fetch_request("/items/results/get", "POST", true, { project_id })
	const data = await res.json().catch(() => ({}))
	if (!res.ok) {
		const detail = typeof data?.detail === "string" ? data.detail : "Could not load test results"
		throw new Error(detail)
	}
	return data.message ?? []
}

export async function createTestResult(payload: {
	test_id: number
	project_id: string
	passed: 0 | 1
	notes: string
}) {
	const res = await fetch_request("/items/results/create", "POST", true, payload)
	const data = await res.json().catch(() => ({}))
	if (!res.ok) {
		const detail = typeof data?.detail === "string" ? data.detail : "Could not save test result"
		throw new Error(detail)
	}
	return data
}
