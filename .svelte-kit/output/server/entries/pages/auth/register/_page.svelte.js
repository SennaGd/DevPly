import "../../../../chunks/server.js";
import "../../../../chunks/navigation.js";
import { t as Inputfield } from "../../../../chunks/inputfield.js";
// src/routes/auth/register/+page.svelte
function _page($$renderer, $$props) {
	$$renderer.component(($$renderer) => {
		let username = "";
		let password = "";
		let email = "";
		let $$settled = true;
		let $$inner_renderer;
		function $$render_inner($$renderer) {
			$$renderer.push(`<div class="container svelte-8bdjn9"><div class="frame svelte-8bdjn9"><div class="overview-intro svelte-8bdjn9"><div class="title svelte-8bdjn9"><span class="createyourdevplyaccount_span svelte-8bdjn9">Create your DevPly account</span></div> <span class="subtext svelte-8bdjn9">Explore all DevPly’s features, including unlimited projects and ease of use powered by an integrated AI model.</span></div> <div class="included-features svelte-8bdjn9"><div class="feature-list svelte-8bdjn9"><div class="list-item svelte-8bdjn9"><span class="list-item-bullet svelte-8bdjn9">•</span><span class="list-item-text svelte-8bdjn9">Unlimited Projects</span></div> <div class="list-item svelte-8bdjn9"><span class="list-item-bullet svelte-8bdjn9">•</span><span class="list-item-text svelte-8bdjn9">Workspace Overview</span></div> <div class="list-item svelte-8bdjn9"><span class="list-item-bullet svelte-8bdjn9">•</span><span class="list-item-text svelte-8bdjn9">AI Chat</span></div></div></div> <div class="account-exists-container svelte-8bdjn9"><span class="account-exists-text">Already have an account?</span> <a href="/auth/login" class="signin-button svelte-8bdjn9">Sign in</a></div></div> <div class="frame svelte-8bdjn9"><div class="form-title-container svelte-8bdjn9"><span class="form-title svelte-8bdjn9">Create your account</span> <span class="form-subtitle svelte-8bdjn9">Enter your details below to get started with DevPly.</span></div> <form method="post"><div class="field-container svelte-8bdjn9">`);
			Inputfield($$renderer, {
				title: "Username",
				subtext: "This will appear in your profile and workspace activity.",
				",": true,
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
				title: "Email",
				subtext: "",
				",": true,
				get value() {
					return email;
				},
				set value($$value) {
					email = $$value;
					$$settled = false;
				}
			});
			$$renderer.push(`<!----> `);
			Inputfield($$renderer, {
				title: "Password",
				subtext: "Use at least 8 characters and include a mix of letters and numbers.",
				",": true,
				password: "true",
				get value() {
					return password;
				},
				set value($$value) {
					password = $$value;
					$$settled = false;
				}
			});
			$$renderer.push(`<!----></div> <button class="submit-button svelte-8bdjn9" type="submit">Create Account</button><br/></form></div></div>`);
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