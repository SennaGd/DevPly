import { fetch_request } from "#lib/core/fetch.ts";
import { goto } from '$app/navigation';

export interface RegisterPayload {
	username: string
	email: string
	password: string
	role_id: number 
}

export async function createAccount(payload: RegisterPayload) {
	console.log(payload)
	try { 
		const res = await fetch_request("/auth/register", "POST", false, payload)

		if (!res.ok) {
			console.log("Failed to create account, reason:", response)
		}
		
		goto("/auth/login")
	} catch (err) {
		console.log("Error creating user ", err)
	} 
}



