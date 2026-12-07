import { t as fetch_request } from "./fetch.js";
// src/lib/utils/user/get_user_info.ts
async function getUser() {
	try {
		const res = await fetch_request("/users/info", "GET", true);
		if (res.ok) return res;
	} catch (err) {
		console.log("Request failed");
		return null;
	}
}
export { getUser as t };

//# sourceMappingURL=get_user_info.js.map