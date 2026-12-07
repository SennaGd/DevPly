import "../../../../chunks/server.js";
import "../../../../chunks/navigation.js";
import { t as Inputfield } from "../../../../chunks/inputfield.js";
// src/routes/auth/login/+page.svelte
function _page($$renderer, $$props) {
	$$renderer.component(($$renderer) => {
		let username = "";
		let password = "";
		let $$settled = true;
		let $$inner_renderer;
		function $$render_inner($$renderer) {
			$$renderer.push(`<div class="container svelte-1i2smtp"><div class="frame svelte-1i2smtp"><span class="title svelte-1i2smtp">Sign into DevPly</span> <form method="post">`);
			Inputfield($$renderer, {
				title: "Username",
				get value() {
					return username;
				},
				set value($$value) {
					username = $$value;
					$$settled = false;
				}
			});
			$$renderer.push(`<!----> `);
			Inputfield($$renderer, {
				title: "Password",
				password: true,
				get value() {
					return password;
				},
				set value($$value) {
					password = $$value;
					$$settled = false;
				}
			});
			$$renderer.push(`<!----> <button class="submit-button svelte-1i2smtp" type="submit">Login</button><br/></form></div></div>`);
		}
		do {
			$$settled = true;
			$$inner_renderer = $$renderer.copy();
			$$render_inner($$inner_renderer);
		} while (!$$settled);
		$$renderer.subsume($$inner_renderer);
	});
}
export { _page as default };

//# sourceMappingURL=_page.svelte.js.map