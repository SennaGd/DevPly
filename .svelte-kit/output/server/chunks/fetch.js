// src/lib/core/fetch.ts
async function fetch_request(addr, method = "GET", credentials = false, body) {
	let url = "http://localhost:8000";
	let credentials_ = credentials ? "include" : "same-origin";
	return fetch(url + addr, {
		method,
		headers: { "Content-Type": "application/json" },
		credentials: credentials_,
		...body && method.toUpperCase() !== "GET" ? { body: JSON.stringify(body) } : {}
	});
}
export { fetch_request as t };

//# sourceMappingURL=fetch.js.map