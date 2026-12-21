import { fetch_request } from "#lib/core/fetch";

export interface RequirementStatus {
	requirement_id: number;
	project_id: number;
	title: string;
	status: number;
	tasks_total: number;
	tasks_completed: number;
	tasks_left: number;
	tests_total: number;
	tests_completed: number;
	tests_left: number;
}

export async function fetchRequirementStatus(requirementId: number | string): Promise<RequirementStatus | null> {
	try {
		const res = await fetch_request(`/requirements/${requirementId}/status`, "GET", true);
		if (!res.ok) {
			return null;
		}
		return await res.json();
	} catch (err) {
		console.log("error fetching requirement status", err);
		return null;
	}
}
