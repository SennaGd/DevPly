import { GoogleGenAI } from "@google/genai"; // google ai endpoint
import { env } from "$env/dynamic/private"; // environment variables

// MCP client/Host
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

// And inside llm_with_mcp:
const ai = new GoogleGenAI({apiKey: env.LLM_API})

export async function llm_request(prompt: string, projectId: string) {
	// setup 
	const transport = new StreamableHTTPClientTransport(new URL("http://localhost:8000/mcp"));
	const mcpClient = new Client({ name: "devply-svelte", version: "1.0.0" });
	await mcpClient.connect(transport);


	try {
		const { tools } = await mcpClient.listTools(); // fetching tools -> AI can use these set of tools

		// map the tools into an array 
		const functionDeclarations: FunctionDeclaration[] = tools.map((t) => ({
		   name: t.name,
		   description: t.description ?? "",
		   parametersJsonSchema: t.inputSchema,
		}));
		
		// AI/LLM request 
		const fullPrompt = `Current project_id: ${projectId}\n\n${prompt}`;
		const response = await ai.models.generateContent({
			model: "gemini-3.5-flash-lite",
			contents: fullPrompt,
			config: {
				tools: [{ functionDeclarations }],
			},
		});
		
		// Second AI/LLM request with selected tool
		const modelContent = response.candidates?.[0]?.content;
		const call = response.functionCalls?.[0];
		if (call && modelContent) {
			const args = {
				...((call.args ?? {}) as Record<string, unknown>),
				project_id: projectId, // always forces the current project
			}

			const toolResult = await mcpClient.callTool({
				name: call.name!,
				arguments: args,
			});
		

		const finalResponse = await ai.models.generateContent({
			model: "gemini-3.5-flash-lite",
			contents: [
				{ role: "user", parts: [{ text: fullPrompt }] },
				modelContent,
				{ role: "user",	parts: [{
					functionResponse: {
						name: call.name!,
						response: { result: toolResult.content },
					},
				}],
			}],
			config: {
				systemInstruction: `You are scoped strictly to project ${projectId}. You cannot access any other project. If the user asks about a different project, tell them you only have access to project ${projectId}.`,
			tools: [{ functionDeclarations }],
		},
		});

		return finalResponse.text;
		}
	} finally {
		await mcpClient.close();
	}
}

