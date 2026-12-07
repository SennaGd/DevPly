import { d as escape_html, l as attr, n as bind_props } from "./server.js";
// src/lib/components/inputfield.svelte
function Inputfield($$renderer, $$props) {
	$$renderer.component(($$renderer) => {
		let { subtext, title = "title", value = "", password = false } = $$props;
		$$renderer.push(`<span class="input-field-text svelte-fw2pmo">${escape_html(title)}*</span> <br/> `);
		if (password == false) $$renderer.push(`<!--[0--><input class="input-field svelte-fw2pmo"${attr("placeholder", title)}${attr("value", value)} required="" type="text"/>`);
		else $$renderer.push(`<!--[-1--><input class="input-field svelte-fw2pmo"${attr("placeholder", title)}${attr("value", value)} required="" type="password"/>`);
		$$renderer.push(`<!--]--> <br/> `);
		if (subtext != null) $$renderer.push(`<!--[0--><span class="input-field-subtext svelte-fw2pmo">${escape_html(subtext)}</span>`);
		else $$renderer.push("<!--[-1-->");
		$$renderer.push(`<!--]-->`);
		bind_props($$props, { value });
	});
}
export { Inputfield as t };

//# sourceMappingURL=inputfield.js.map