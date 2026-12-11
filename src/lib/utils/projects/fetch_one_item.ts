import { fetch_request } from "#lib/core/fetch.ts";

interface fetchItemPayload {
	project_id: string
	table:		string
	item_id:	string
	get_table:  string | null
}

// retrieves selected column like "id" "name" "status" -> defined by get_table
// if get_table == none -> retrieves full item
export async function fetchItem(payload: fetchItemPayload) {
	try {
		const res = await fetch_request("/items/get/one", "POST", true, payload)	
		if (!res) { return }

		console.log("payload",payload);
		
		const data = await res.json()
		if (data) {
			return data.message
		} 
	} catch (err) { 
		console.log(err)
		return
	}
}
