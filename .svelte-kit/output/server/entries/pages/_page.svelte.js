import { d as escape_html } from "../../chunks/server.js";
import "../../chunks/index-server.js";
import "../../chunks/get_user_info.js";
import gsap from "gsap";
import { TextPlugin } from "gsap/TextPlugin";
// src/lib/components/previewitem.svelte
function Previewitem($$renderer, $$props) {
	let { desc = "desc", title = "title" } = $$props;
	$$renderer.push(`<div class="preview_item_box svelte-1lhkee3"><span class="title_style svelte-1lhkee3">${escape_html(title)}</span> <span class="description_style svelte-1lhkee3">${escape_html(desc)}</span></div>`);
}
// src/lib/components/previewbox.svelte
function Previewbox($$renderer, $$props) {
	let { children, title = "title" } = $$props;
	$$renderer.push(`<div class="requirements svelte-10hrj7f"><div class="frame_02 svelte-10hrj7f"><div><span class="requirements_01_span svelte-10hrj7f">${escape_html(title)}</span></div> <div class="frame_03 svelte-10hrj7f"><div><span class="f_span svelte-10hrj7f"></span></div></div></div> <div class="frame_04 svelte-10hrj7f">`);
	children?.($$renderer);
	$$renderer.push(`<!----></div></div>`);
}
// src/routes/+page.svelte
function _page($$renderer, $$props) {
	$$renderer.component(($$renderer) => {
		gsap.registerPlugin(TextPlugin);
		$$renderer.push(`<div class="page-container svelte-1uha8ag"><div class="devply svelte-1uha8ag"><span class="devply_span svelte-1uha8ag">------</span></div> <span class="subtitle-style svelte-1uha8ag">Plan projects, capture requirements, and organize tasks in one workspace.</span> `);
		$$renderer.push(`<!--[0--><a href="/auth/register" class="signup_button frame-7 svelte-1uha8ag">Sign up</a>`);
		$$renderer.push(`<!--]--> <div class="workspace-container svelte-1uha8ag"><div class="workspace-layout svelte-1uha8ag"><div class="frame svelte-1uha8ag"><div><span class="devplyworkspacepreview_span svelte-1uha8ag">Checkout Flow Project (Preview)</span></div> <div><span class="projectcheckoutflow_span svelte-1uha8ag">Showing the users how DevPly works.</span></div></div> <div class="preview-workflow svelte-1uha8ag">`);
		Previewbox($$renderer, {
			title: "Requirements",
			children: ($$renderer) => {
				Previewitem($$renderer, {
					title: "REQ-01",
					desc: "Allow checkout without sign-in."
				});
				$$renderer.push(`<!----> `);
				Previewitem($$renderer, {
					title: "REQ-02 · Saved payment methods",
					desc: "Reuse cards from previous orders."
				});
				$$renderer.push(`<!----> `);
				Previewitem($$renderer, {
					title: "REQ-03 · Order summary",
					desc: "Show subtotal, tax, and promo before submit."
				});
				$$renderer.push(`<!---->`);
			},
			$$slots: { default: true }
		});
		$$renderer.push(`<!----> `);
		Previewbox($$renderer, {
			title: "Tasks",
			children: ($$renderer) => {
				Previewitem($$renderer, {
					title: "TK-01 · Wireframe checkout flow",
					desc: "Created by: Joe"
				});
				$$renderer.push(`<!----> `);
				Previewitem($$renderer, {
					title: "TK-02 · Validate payment API",
					desc: "Owner: Backend"
				});
				$$renderer.push(`<!----> `);
				Previewitem($$renderer, {
					title: "TK-03 · Add order summary",
					desc: "Owner: Frontend"
				});
				$$renderer.push(`<!----> `);
				Previewitem($$renderer, {
					title: "TK-04 · Review accessibility",
					desc: "Owner: QA"
				});
				$$renderer.push(`<!---->`);
			},
			$$slots: { default: true }
		});
		$$renderer.push(`<!----> `);
		Previewbox($$renderer, {
			title: "Tests",
			children: ($$renderer) => {
				Previewitem($$renderer, {
					title: "TST-01 · Payment token creation",
					desc: "Verify token is created before submit."
				});
				$$renderer.push(`<!----> `);
				Previewitem($$renderer, {
					title: "TST-02 · Error handling",
					desc: "Confirm error states for expired cards."
				});
				$$renderer.push(`<!---->`);
			},
			$$slots: { default: true }
		});
		$$renderer.push(`<!----></div></div></div></div>`);
	});
}
export { _page as default };

//# sourceMappingURL=_page.svelte.js.map