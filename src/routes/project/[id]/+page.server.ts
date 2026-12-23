import { llm_request } from "#lib/utils/llm/llm"
import type { Actions } from './$types';


export const actions = {
  default: async ({ request, params }) => {
    const data = await request.formData();
    const prompt = data.get('prompt')?.toString() || 'What are the tasks in this project?';

    const reply = await llm_request(prompt, params.id);
    return { reply };
  }
} satisfies Actions;
