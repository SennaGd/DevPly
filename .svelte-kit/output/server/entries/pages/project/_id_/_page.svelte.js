import { d as escape_html, i as ensure_array_like, l as attr, r as derived, s as stringify } from "../../../../chunks/server.js";
import "../../../../chunks/fetch.js";
import "../../../../chunks/index-server.js";
import { t as page } from "../../../../chunks/state.js";
// src/routes/project/[id]/+page.svelte
function _page($$renderer, $$props) {
	$$renderer.component(($$renderer) => {
		let title = "";
		let description = "";
		let requirement_id = 0;
		let project = [];
		derived(() => page.params.projectId ?? page.params.id ?? "");
		let requirements = [];
		let tasks = [];
		let tests = [];
		let table = "";
		$$renderer.push(`<!---->project name: ${escape_html(project[1])} <h1>Requirements</h1><br/> <br/><br/> <div class="items-container svelte-32i0xi"><div><!--[-->`);
		const each_array = ensure_array_like(requirements);
		for (let $$index = 0, $$length = each_array.length; $$index < $$length; $$index++) {
			let requirement = each_array[$$index];
			$$renderer.push(`<div>id: ${escape_html(requirement[0])}, requirement:${escape_html(requirement[2])}<br/> <div>completed: `);
			if (requirement[4] == 0) $$renderer.push(`<!--[0-->X`);
			else $$renderer.push(`<!--[-1-->V`);
			$$renderer.push(`<!--]--></div> <button>Change State</button></div>`);
		}
		$$renderer.push(`<!--]--></div> <div><!--[-->`);
		const each_array_1 = ensure_array_like(tasks);
		for (let $$index_1 = 0, $$length = each_array_1.length; $$index_1 < $$length; $$index_1++) {
			let task = each_array_1[$$index_1];
			$$renderer.push(`<div>id: ${escape_html(task[0])}, task: ${escape_html(task[2])}<br/> <div>Completed: ${escape_html(task[5] == 0 ? "X" : "V")}</div> <button>Change State</button></div>`);
		}
		$$renderer.push(`<!--]--></div> <div><!--[-->`);
		const each_array_2 = ensure_array_like(tests);
		for (let $$index_2 = 0, $$length = each_array_2.length; $$index_2 < $$length; $$index_2++) {
			let test = each_array_2[$$index_2];
			$$renderer.push(`<div>test:${escape_html(test[2])}<br/> <div>Completed: `);
			if (test[5] == 0) $$renderer.push(`<!--[0-->X`);
			else $$renderer.push(`<!--[-1-->V`);
			$$renderer.push(`<!--]--></div> <button>Change State</button></div>`);
		}
		$$renderer.push(`<!--]--></div></div> <div>Selected table: ${escape_html(table)}</div> <form>`);
		$$renderer.select({
			name: "table",
			value: table
		}, ($$renderer) => {
			$$renderer.option({ value: "requirements" }, ($$renderer) => {
				$$renderer.push(`Requirement`);
			});
			$$renderer.option({ value: "tasks" }, ($$renderer) => {
				$$renderer.push(`Task`);
			});
			$$renderer.option({ value: "tests" }, ($$renderer) => {
				$$renderer.push(`Test`);
			});
		});
		$$renderer.push(` <br/> <label>${escape_html(table)} Title<br/> <input${attr("value", title)} required="" type="text"/></label><br/> <label>Description<br/> <input${attr("value", description)} required="" type="text"/></label><br/> <label>Requirement Id<br/> <input${attr("value", requirement_id)} required="" type="text"/></label><br/> <input type="submit"${attr("value", `Create ${stringify(table)}`)}/></form>`);
	});
}
export { _page as default };

//# sourceMappingURL=_page.svelte.js.map