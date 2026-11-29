---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: three_quarters
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 45
  human_in_the_loop: 1
  name: Retell AI Agentic Access
  operation_count: 86
  slug: retell-ai-agentic-access
  summary_line: 86 operations · 45 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Add Community Voice API from Retell AI — 1 operation(s) for add community voice.
  name: Retell AI Add Community Voice API
  phrasing_intents:
  - id: addCommunityVoice
    intent: Add a community voice to the library
    question: How do I add a community voice to my voice library?
  phrasing_ops: 1
  slug: retell-ai-add-community-voice-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Add Knowledge Base Sources API from Retell AI — 1 operation(s) for add knowledge base sources.
  name: Retell AI Add Knowledge Base Sources API
  phrasing_intents:
  - id: addKnowledgeBaseSources
    intent: Add texts, files or URLs to a knowledge base
    question: How do I add a batch of text snippets to a knowledge base?
  phrasing_ops: 1
  slug: retell-ai-add-knowledge-base-sources-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Agent Playground Completion API from Retell AI — 1 operation(s) for agent playground completion.
  name: Retell AI Agent Playground Completion API
  phrasing_intents:
  - id: agentPlaygroundCompletion
    intent: Send a playground chat completion
    question: How do I send a full conversation history to an agent playground and get only new messages?
  phrasing_ops: 1
  slug: retell-ai-agent-playground-completion-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Clone Voice API from Retell AI — 1 operation(s) for clone voice.
  name: Retell AI Clone Voice API
  phrasing_intents:
  - id: cloneVoice
    intent: Clone a voice from audio files
    question: How do I clone a voice from my audio recordings?
  phrasing_ops: 1
  slug: retell-ai-clone-voice-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Agent API from Retell AI — 1 operation(s) for create agent.
  name: Retell AI Create Agent API
  phrasing_intents:
  - id: createAgent
    intent: Create a phone or chat agent
    question: How do I create a phone agent that answers calls with a specific voice?
  phrasing_ops: 1
  slug: retell-ai-create-agent-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Agent Version API from Retell AI — 1 operation(s) for create agent version.
  name: Retell AI Create Agent Version API
  phrasing_intents:
  - id: createAgentVersion
    intent: Create a draft version of an agent
    question: How do I create a new draft version of an agent from an existing base version?
  phrasing_ops: 1
  slug: retell-ai-create-agent-version-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Batch Call API from Retell AI — 1 operation(s) for create batch call.
  name: Retell AI Create Batch Call API
  phrasing_intents:
  - id: createBatchCall
    intent: Schedule a batch of outbound calls
    question: How do I send a large number of outbound calls at once?
  phrasing_ops: 1
  slug: retell-ai-create-batch-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Batch Test API from Retell AI — 1 operation(s) for create batch test.
  name: Retell AI Create Batch Test API
  phrasing_intents:
  - id: createBatchTest
    intent: Run a batch of test cases
    question: How do I run several test cases in one batch?
  phrasing_ops: 1
  slug: retell-ai-create-batch-test-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Chat Agent API from Retell AI — 1 operation(s) for create chat agent.
  name: Retell AI Create Chat Agent API
  phrasing_intents:
  - id: createChatAgent
    intent: Create a chat agent
    question: How do I create a chat agent that auto-closes after a period of silence?
  phrasing_ops: 1
  slug: retell-ai-create-chat-agent-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Chat API from Retell AI — 1 operation(s) for create chat.
  name: Retell AI Create Chat API
  phrasing_intents:
  - id: createChat
    intent: Start a chat session with an agent
    question: How do I start a chat session with a Retell agent?
  phrasing_ops: 1
  slug: retell-ai-create-chat-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Chat Completion API from Retell AI — 1 operation(s) for create chat completion.
  name: Retell AI Create Chat Completion API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion for a chat
    question: How do I get an agent to reply to a user message in a chat?
  phrasing_ops: 1
  slug: retell-ai-create-chat-completion-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Conversation Flow API from Retell AI — 1 operation(s) for create conversation flow.
  name: Retell AI Create Conversation Flow API
  phrasing_intents:
  - id: createConversationFlow
    intent: Create a conversation flow for an agent
    question: How do I build a conversation flow that an agent can use to respond?
  phrasing_ops: 1
  slug: retell-ai-create-conversation-flow-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Conversation Flow Component API from Retell AI — 1 operation(s) for create conversation flow component.
  name: Retell AI Create Conversation Flow Component API
  phrasing_intents:
  - id: createConversationFlowComponent
    intent: Create a shared conversation flow component
    question: How do I create a reusable conversation flow component?
  phrasing_ops: 1
  slug: retell-ai-create-conversation-flow-component-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Knowledge Base API from Retell AI — 1 operation(s) for create knowledge base.
  name: Retell AI Create Knowledge Base API
  phrasing_intents:
  - id: createKnowledgeBase
    intent: Create a knowledge base
    question: How do I create a knowledge base from my own texts?
  phrasing_ops: 1
  slug: retell-ai-create-knowledge-base-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Phone Call API from Retell AI — 1 operation(s) for create phone call.
  name: Retell AI Create Phone Call API
  phrasing_intents:
  - id: createPhoneCall
    intent: Place an outbound phone call
    question: How do I dial a number from my Retell number?
  phrasing_ops: 1
  slug: retell-ai-create-phone-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Phone Number API from Retell AI — 1 operation(s) for create phone number.
  name: Retell AI Create Phone Number API
  phrasing_intents:
  - id: createPhoneNumber
    intent: Buy and bind a phone number
    question: How do I buy a US phone number and bind inbound agents to it?
  phrasing_ops: 1
  slug: retell-ai-create-phone-number-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Retell Llm API from Retell AI — 1 operation(s) for create retell llm.
  name: Retell AI Create Retell Llm API
  phrasing_intents:
  - id: createRetellLLM
    intent: Create a Retell LLM Response Engine
    question: How do I attach a custom LLM to an agent?
  phrasing_ops: 1
  slug: retell-ai-create-retell-llm-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Sms Chat API from Retell AI — 1 operation(s) for create sms chat.
  name: Retell AI Create Sms Chat API
  phrasing_intents:
  - id: createSmsChat
    intent: Start an SMS chat with a phone number
    question: How do I start an outbound SMS chat with a customer?
  phrasing_ops: 1
  slug: retell-ai-create-sms-chat-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Test Case Definition API from Retell AI — 1 operation(s) for create test case definition.
  name: Retell AI Create Test Case Definition API
  phrasing_intents:
  - id: createTestCaseDefinition
    intent: Create a test case definition
    question: How do I define a new test case for my agent?
  phrasing_ops: 1
  slug: retell-ai-create-test-case-definition-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Web Call API from Retell AI — 1 operation(s) for create web call.
  name: Retell AI Create Web Call API
  phrasing_intents:
  - id: createWebCall
    intent: Start a web call with an agent
    question: How do I start a web call with my agent over the web?
  phrasing_ops: 1
  slug: retell-ai-create-web-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Agent API from Retell AI — 1 operation(s) for delete agent.
  name: Retell AI Delete Agent API
  phrasing_intents:
  - id: deleteAgent
    intent: Delete an agent and all its versions
    question: How do I permanently remove an agent and every version of it?
  phrasing_ops: 1
  slug: retell-ai-delete-agent-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Agent Version API from Retell AI — 1 operation(s) for delete agent version.
  name: Retell AI Delete Agent Version API
  phrasing_intents:
  - id: deleteAgentVersion
    intent: Delete an agent version
    question: How do I delete an older version of an agent?
  phrasing_ops: 1
  slug: retell-ai-delete-agent-version-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Call API from Retell AI — 1 operation(s) for delete call.
  name: Retell AI Delete Call API
  phrasing_intents:
  - id: deleteCall
    intent: Delete a call and its data
    question: How do I delete a call and all its associated data?
  phrasing_ops: 1
  slug: retell-ai-delete-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Chat Agent API from Retell AI — 1 operation(s) for delete chat agent.
  name: Retell AI Delete Chat Agent API
  phrasing_intents:
  - id: deleteChatAgent
    intent: Delete a chat agent
    question: How do I delete a chat agent and all its versions?
  phrasing_ops: 1
  slug: retell-ai-delete-chat-agent-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Conversation Flow API from Retell AI — 1 operation(s) for delete conversation flow.
  name: Retell AI Delete Conversation Flow API
  phrasing_intents:
  - id: deleteConversationFlow
    intent: Delete a conversation flow
    question: How do I delete a conversation flow and all its versions?
  phrasing_ops: 1
  slug: retell-ai-delete-conversation-flow-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Conversation Flow Component API from Retell AI — 1 operation(s) for delete conversation flow component.
  name: Retell AI Delete Conversation Flow Component API
  phrasing_intents:
  - id: deleteConversationFlowComponent
    intent: Delete a shared conversation flow component
    question: How do I delete a shared component from a conversation flow?
  phrasing_ops: 1
  slug: retell-ai-delete-conversation-flow-component-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Knowledge Base API from Retell AI — 1 operation(s) for delete knowledge base.
  name: Retell AI Delete Knowledge Base API
  phrasing_intents:
  - id: deleteKnowledgeBase
    intent: Delete a knowledge base
    question: How do I delete a knowledge base I no longer use?
  phrasing_ops: 1
  slug: retell-ai-delete-knowledge-base-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Knowledge Base Source API from Retell AI — 1 operation(s) for delete knowledge base source.
  name: Retell AI Delete Knowledge Base Source API
  phrasing_intents:
  - id: deleteKnowledgeBaseSource
    intent: Delete a source from a knowledge base
    question: How do I remove a file source from a knowledge base?
  phrasing_ops: 1
  slug: retell-ai-delete-knowledge-base-source-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Phone Number API from Retell AI — 1 operation(s) for delete phone number.
  name: Retell AI Delete Phone Number API
  phrasing_intents:
  - id: deletePhoneNumber
    intent: Delete a phone number
    question: How do I remove a phone number from my account?
  phrasing_ops: 1
  slug: retell-ai-delete-phone-number-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Retell Llm API from Retell AI — 1 operation(s) for delete retell llm.
  name: Retell AI Delete Retell Llm API
  phrasing_intents:
  - id: deleteRetellLLM
    intent: Delete a Retell LLM Response Engine
    question: How do I remove a Retell LLM Response Engine?
  phrasing_ops: 1
  slug: retell-ai-delete-retell-llm-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Test Case Definition API from Retell AI — 1 operation(s) for delete test case definition.
  name: Retell AI Delete Test Case Definition API
  phrasing_intents:
  - id: deleteTestCaseDefinition
    intent: Delete a test case definition
    question: How do I remove a test case definition?
  phrasing_ops: 1
  slug: retell-ai-delete-test-case-definition-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The End Chat API from Retell AI — 1 operation(s) for end chat.
  name: Retell AI End Chat API
  phrasing_intents:
  - id: endChat
    intent: End an ongoing chat
    question: How do I end a chat that's still going?
  phrasing_ops: 1
  slug: retell-ai-end-chat-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Agent API from Retell AI — 1 operation(s) for get agent.
  name: Retell AI Get Agent API
  phrasing_intents:
  - id: getAgent
    intent: Get an agent's details
    question: What are the details of a specific agent?
  phrasing_ops: 1
  slug: retell-ai-get-agent-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Agent Versions API from Retell AI — 1 operation(s) for get agent versions.
  name: Retell AI Get Agent Versions API
  phrasing_intents:
  - id: getAgentVersions
    intent: List all versions of an agent
    question: What versions exist for a given agent?
  phrasing_ops: 1
  slug: retell-ai-get-agent-versions-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Batch Test API from Retell AI — 1 operation(s) for get batch test.
  name: Retell AI Get Batch Test API
  phrasing_intents:
  - id: getBatchTest
    intent: Get a batch test job
    question: How do I check the status of a batch test job?
  phrasing_ops: 1
  slug: retell-ai-get-batch-test-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Call API from Retell AI — 1 operation(s) for get call.
  name: Retell AI Get Call API
  phrasing_intents:
  - id: getCall
    intent: Get a call's details
    question: How do I see the details of one call?
  phrasing_ops: 1
  slug: retell-ai-get-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Chat Agent API from Retell AI — 1 operation(s) for get chat agent.
  name: Retell AI Get Chat Agent API
  phrasing_intents:
  - id: getChatAgent
    intent: Get a chat agent
    question: What are the details of a chat agent?
  phrasing_ops: 1
  slug: retell-ai-get-chat-agent-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Chat Agent Versions API from Retell AI — 1 operation(s) for get chat agent versions.
  name: Retell AI Get Chat Agent Versions API
  phrasing_intents:
  - id: getChatAgentVersions
    intent: List versions of a chat agent
    question: Which versions exist for a chat agent?
  phrasing_ops: 1
  slug: retell-ai-get-chat-agent-versions-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Chat API from Retell AI — 1 operation(s) for get chat.
  name: Retell AI Get Chat API
  phrasing_intents:
  - id: getChat
    intent: Get a chat
    question: Can I fetch the details of one chat by its ID?
  phrasing_ops: 1
  slug: retell-ai-get-chat-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Concurrency API from Retell AI — 1 operation(s) for get concurrency.
  name: Retell AI Get Concurrency API
  phrasing_intents:
  - id: getConcurrency
    intent: Get the org's concurrency and limit
    question: How many concurrent calls is my organization currently using?
  phrasing_ops: 1
  slug: retell-ai-get-concurrency-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Conversation Flow API from Retell AI — 1 operation(s) for get conversation flow.
  name: Retell AI Get Conversation Flow API
  phrasing_intents:
  - id: getConversationFlow
    intent: Get a conversation flow
    question: How do I see the steps of a conversation flow?
  phrasing_ops: 1
  slug: retell-ai-get-conversation-flow-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Conversation Flow Component API from Retell AI — 1 operation(s) for get conversation flow component.
  name: Retell AI Get Conversation Flow Component API
  phrasing_intents:
  - id: getConversationFlowComponent
    intent: Get a shared conversation flow component
    question: How do I fetch a shared conversation flow component by its ID?
  phrasing_ops: 1
  slug: retell-ai-get-conversation-flow-component-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Knowledge Base API from Retell AI — 1 operation(s) for get knowledge base.
  name: Retell AI Get Knowledge Base API
  phrasing_intents:
  - id: getKnowledgeBase
    intent: Get a knowledge base
    question: What are the details of one knowledge base?
  phrasing_ops: 1
  slug: retell-ai-get-knowledge-base-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Mcp Tools API from Retell AI — 1 operation(s) for get mcp tools.
  name: Retell AI Get Mcp Tools API
  phrasing_intents:
  - id: getMCPTools
    intent: Get MCP tools for an agent
    question: What tools does an agent have access to on my MCP server?
  phrasing_ops: 1
  slug: retell-ai-get-mcp-tools-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Phone Number API from Retell AI — 1 operation(s) for get phone number.
  name: Retell AI Get Phone Number API
  phrasing_intents:
  - id: getPhoneNumber
    intent: Get a phone number's details
    question: What are the details of a specific phone number?
  phrasing_ops: 1
  slug: retell-ai-get-phone-number-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Retell Llm API from Retell AI — 1 operation(s) for get retell llm.
  name: Retell AI Get Retell Llm API
  phrasing_intents:
  - id: getRetellLLM
    intent: Get a Retell LLM Response Engine
    question: How do I look up the details of one Retell LLM Response Engine?
  phrasing_ops: 1
  slug: retell-ai-get-retell-llm-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Test Case Definition API from Retell AI — 1 operation(s) for get test case definition.
  name: Retell AI Get Test Case Definition API
  phrasing_intents:
  - id: getTestCaseDefinition
    intent: Get a test case definition
    question: How do I look up a test case definition by its ID?
  phrasing_ops: 1
  slug: retell-ai-get-test-case-definition-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Test Run API from Retell AI — 1 operation(s) for get test run.
  name: Retell AI Get Test Run API
  phrasing_intents:
  - id: getTestRun
    intent: Get a test case job
    question: How do I check the status of a test case job?
  phrasing_ops: 1
  slug: retell-ai-get-test-run-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Voice API from Retell AI — 1 operation(s) for get voice.
  name: Retell AI Get Voice API
  phrasing_intents:
  - id: getVoice
    intent: Get a voice's details
    question: What are the details of a specific voice?
  phrasing_ops: 1
  slug: retell-ai-get-voice-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Import Phone Number API from Retell AI — 1 operation(s) for import phone number.
  name: Retell AI Import Phone Number API
  phrasing_intents:
  - id: importPhoneNumber
    intent: Import a phone number for agents
    question: How do I import a phone number so agents answer inbound calls?
  phrasing_ops: 1
  slug: retell-ai-import-phone-number-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Agents API from Retell AI — 1 operation(s) for list agents.
  name: Retell AI List Agents API
  phrasing_intents:
  - id: listAgents
    intent: List agents
    question: Which agents are available in my Retell account?
  phrasing_ops: 1
  slug: retell-ai-list-agents-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Batch Tests API from Retell AI — 2 operation(s) for list batch tests.
  name: Retell AI List Batch Tests API
  phrasing_intents:
  - id: listBatchTests
    intent: List batch test jobs for a response engine
    question: Which batch tests have run for my response engine?
  - id: listBatchTestsV2
    intent: List batch tests with pagination
    question: Can I page through batch test jobs with a cursor?
  phrasing_ops: 2
  slug: retell-ai-list-batch-tests-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Calls API from Retell AI — 2 operation(s) for list calls.
  name: Retell AI List Calls API
  phrasing_intents:
  - id: listCalls
    intent: List calls (v2)
    question: How do I list my call recordings from the v2 API?
  - id: listCallsV3
    intent: List calls with cursor pagination (v3)
    question: How do I list calls with the v3 cursor pagination response?
  phrasing_ops: 2
  slug: retell-ai-list-calls-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Chat Agents API from Retell AI — 1 operation(s) for list chat agents.
  name: Retell AI List Chat Agents API
  phrasing_intents:
  - id: listChatAgents
    intent: List chat agents
    question: What chat agents have I created?
  phrasing_ops: 1
  slug: retell-ai-list-chat-agents-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Chat API from Retell AI — 1 operation(s) for list chat.
  name: Retell AI List Chat API
  phrasing_intents:
  - id: listChat
    intent: List my chat history
    question: How do I see all my conversations?
  phrasing_ops: 1
  slug: retell-ai-list-chat-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Chats API from Retell AI — 1 operation(s) for list chats.
  name: Retell AI List Chats API
  phrasing_intents:
  - id: listChatsV3
    intent: List my chat history
    question: How do I see all my conversation chats?
  phrasing_ops: 1
  slug: retell-ai-list-chats-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Conversation Flow Components API from Retell AI — 2 operation(s) for list conversation flow components.
  name: Retell AI List Conversation Flow Components API
  phrasing_intents:
  - id: listConversationFlowComponentsV2
    intent: List shared conversation flow components (v2)
    question: Which shared conversation flow components exist in my account?
  - id: listConversationFlowComponents
    intent: List shared conversation flow components (legacy)
    question: What shared conversation flow components do I have?
  phrasing_ops: 2
  slug: retell-ai-list-conversation-flow-components-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Conversation Flows API from Retell AI — 2 operation(s) for list conversation flows.
  name: Retell AI List Conversation Flows API
  phrasing_intents:
  - id: listConversationFlowsV2
    intent: List conversation flows (v2)
    question: Which conversation flows can I attach to an agent?
  - id: listConversationFlows
    intent: List conversation flows (legacy)
    question: What conversation flows exist for my agents?
  phrasing_ops: 2
  slug: retell-ai-list-conversation-flows-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Export Requests API from Retell AI — 1 operation(s) for list export requests.
  name: Retell AI List Export Requests API
  phrasing_intents:
  - id: listExportRequestsV2
    intent: List export requests
    question: Which export requests have been submitted?
  phrasing_ops: 1
  slug: retell-ai-list-export-requests-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Knowledge Bases API from Retell AI — 1 operation(s) for list knowledge bases.
  name: Retell AI List Knowledge Bases API
  phrasing_intents:
  - id: listKnowledgeBases
    intent: List knowledge bases
    question: Which knowledge bases exist in my Retell account?
  phrasing_ops: 1
  slug: retell-ai-list-knowledge-bases-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Phone Numbers API from Retell AI — 2 operation(s) for list phone numbers.
  name: Retell AI List Phone Numbers API
  phrasing_intents:
  - id: listPhoneNumbersV2
    intent: List phone numbers with pagination
    question: Which phone numbers are available for my account?
  - id: listPhoneNumbers
    intent: List all phone numbers
    question: What phone numbers does my account have?
  phrasing_ops: 2
  slug: retell-ai-list-phone-numbers-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Retell Llms API from Retell AI — 2 operation(s) for list retell llms.
  name: Retell AI List Retell Llms API
  phrasing_intents:
  - id: listRetellLLM
    intent: List Retell LLM response engines
    question: Which Retell LLM response engines can I attach to an agent?
  - id: listRetellLLMV2
    intent: List LLMs with v2 pagination
    question: What's the v2 way to list LLM response engines with pagination?
  phrasing_ops: 2
  slug: retell-ai-list-retell-llms-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Test Case Definitions API from Retell AI — 2 operation(s) for list test case definitions.
  name: Retell AI List Test Case Definitions API
  phrasing_intents:
  - id: listTestCaseDefinitions
    intent: List test case definitions for a response engine
    question: What test cases are defined for a Retell LLM?
  - id: listTestCaseDefinitionsV2
    intent: List test case definitions with pagination
    question: Can I page through test case definitions with a cursor?
  phrasing_ops: 2
  slug: retell-ai-list-test-case-definitions-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Test Runs API from Retell AI — 2 operation(s) for list test runs.
  name: Retell AI List Test Runs API
  phrasing_intents:
  - id: listTestRuns
    intent: List test runs for a batch job
    question: What test runs were run as part of a batch test job?
  - id: listTestRunsV2
    intent: List test runs with pagination
    question: Can I page through the test runs of a batch job?
  phrasing_ops: 2
  slug: retell-ai-list-test-runs-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Voices API from Retell AI — 1 operation(s) for list voices.
  name: Retell AI List Voices API
  phrasing_intents:
  - id: listVoices
    intent: List available voices
    question: Which voices can I use for my AI agents?
  phrasing_ops: 1
  slug: retell-ai-list-voices-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Publish Agent Version API from Retell AI — 1 operation(s) for publish agent version.
  name: Retell AI Publish Agent Version API
  phrasing_intents:
  - id: publishAgentVersion
    intent: Publish a draft agent version
    question: How do I publish a draft version of my agent so it starts receiving calls?
  phrasing_ops: 1
  slug: retell-ai-publish-agent-version-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Register Phone Call API from Retell AI — 1 operation(s) for register phone call.
  name: Retell AI Register Phone Call API
  phrasing_intents:
  - id: registerPhoneCall
    intent: Register a phone call for custom telephony
    question: How do I register a phone call so my agent answers it?
  phrasing_ops: 1
  slug: retell-ai-register-phone-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Search Community Voice API from Retell AI — 1 operation(s) for search community voice.
  name: Retell AI Search Community Voice API
  phrasing_intents:
  - id: searchCommunityVoice
    intent: Search community voices
    question: Which community voices are available for my agent?
  phrasing_ops: 1
  slug: retell-ai-search-community-voice-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Stop Call API from Retell AI — 1 operation(s) for stop call.
  name: Retell AI Stop Call API
  phrasing_intents:
  - id: stopCall
    intent: Stop an ongoing call
    question: How do I end a call that's still in progress?
  phrasing_ops: 1
  slug: retell-ai-stop-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Agent API from Retell AI — 1 operation(s) for update agent.
  name: Retell AI Update Agent API
  phrasing_intents:
  - id: updateAgent
    intent: Update an agent's draft version
    question: How do I change the voice or responsiveness of an agent?
  phrasing_ops: 1
  slug: retell-ai-update-agent-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Call API from Retell AI — 1 operation(s) for update call.
  name: Retell AI Update Call API
  phrasing_intents:
  - id: updateCallMetadata
    intent: Update a call's metadata and storage settings
    question: Can I change which data is stored for a call after it's recorded?
  phrasing_ops: 1
  slug: retell-ai-update-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Chat Agent API from Retell AI — 1 operation(s) for update chat agent.
  name: Retell AI Update Chat Agent API
  phrasing_intents:
  - id: updateChatAgent
    intent: Update a chat agent
    question: How do I rename an existing chat agent?
  phrasing_ops: 1
  slug: retell-ai-update-chat-agent-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Chat API from Retell AI — 1 operation(s) for update chat.
  name: Retell AI Update Chat API
  phrasing_intents:
  - id: updateChatMetadata
    intent: Update a chat's metadata and storage
    question: How do I change the metadata stored on a chat?
  phrasing_ops: 1
  slug: retell-ai-update-chat-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Conversation Flow API from Retell AI — 1 operation(s) for update conversation flow.
  name: Retell AI Update Conversation Flow API
  phrasing_intents:
  - id: updateConversationFlow
    intent: Update a conversation flow
    question: How do I change the model or temperature of an existing conversation flow?
  phrasing_ops: 1
  slug: retell-ai-update-conversation-flow-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Conversation Flow Component API from Retell AI — 1 operation(s) for update conversation flow component.
  name: Retell AI Update Conversation Flow Component API
  phrasing_intents:
  - id: updateConversationFlowComponent
    intent: Update a shared conversation flow component
    question: How do I rename a shared conversation flow component?
  phrasing_ops: 1
  slug: retell-ai-update-conversation-flow-component-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Phone Number API from Retell AI — 1 operation(s) for update phone number.
  name: Retell AI Update Phone Number API
  phrasing_intents:
  - id: updatePhoneNumber
    intent: Update a purchased phone number
    question: How do I change which agent answers calls on a phone number?
  phrasing_ops: 1
  slug: retell-ai-update-phone-number-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Retell Llm API from Retell AI — 1 operation(s) for update retell llm.
  name: Retell AI Update Retell Llm API
  phrasing_intents:
  - id: updateRetellLLM
    intent: Update a Retell LLM Response Engine
    question: How do I change the model or temperature of an existing LLM Response Engine?
  phrasing_ops: 1
  slug: retell-ai-update-retell-llm-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Test Case Definition API from Retell AI — 1 operation(s) for update test case definition.
  name: Retell AI Update Test Case Definition API
  phrasing_intents:
  - id: updateTestCaseDefinition
    intent: Update a test case definition
    question: How do I change the user prompt or metrics of an existing test case?
  phrasing_ops: 1
  slug: retell-ai-update-test-case-definition-api
artifact_total: 167
asyncapis:
- description: 'AsyncAPI 2.6 description of Retell AI''s publicly documented WebSocket surfaces. All events are sourced from the official Retell AI documentation (https://docs.retellai.com) and cover: * Custom LLM Web'
  name: Retell AI WebSocket APIs
  slug: retell-ai-asyncapi
collections:
- collection_type: open
  name: Retell SDK Add Community Voice API
  slug: open-retell-ai-add-community-voice-api
- collection_type: open
  name: Retell SDK Add Community Voice Add Knowledge Base Sources API
  slug: open-retell-ai-add-knowledge-base-sources-api
- collection_type: open
  name: Retell SDK Add Community Voice Agent Playground Completion API
  slug: open-retell-ai-agent-playground-completion-api
- collection_type: open
  name: Retell SDK Add Community Voice Clone Voice API
  slug: open-retell-ai-clone-voice-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Agent API
  slug: open-retell-ai-create-agent-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Agent Version API
  slug: open-retell-ai-create-agent-version-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Batch Call API
  slug: open-retell-ai-create-batch-call-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Batch Test API
  slug: open-retell-ai-create-batch-test-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Chat Agent API
  slug: open-retell-ai-create-chat-agent-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Chat API
  slug: open-retell-ai-create-chat-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Chat Completion API
  slug: open-retell-ai-create-chat-completion-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Conversation Flow API
  slug: open-retell-ai-create-conversation-flow-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Conversation Flow Component API
  slug: open-retell-ai-create-conversation-flow-component-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Knowledge Base API
  slug: open-retell-ai-create-knowledge-base-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Phone Call API
  slug: open-retell-ai-create-phone-call-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Phone Number API
  slug: open-retell-ai-create-phone-number-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Retell Llm API
  slug: open-retell-ai-create-retell-llm-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Sms Chat API
  slug: open-retell-ai-create-sms-chat-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Test Case Definition API
  slug: open-retell-ai-create-test-case-definition-api
- collection_type: open
  name: Retell SDK Add Community Voice Create Web Call API
  slug: open-retell-ai-create-web-call-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Agent API
  slug: open-retell-ai-delete-agent-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Agent Version API
  slug: open-retell-ai-delete-agent-version-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Call API
  slug: open-retell-ai-delete-call-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Chat Agent API
  slug: open-retell-ai-delete-chat-agent-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Conversation Flow API
  slug: open-retell-ai-delete-conversation-flow-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Conversation Flow Component API
  slug: open-retell-ai-delete-conversation-flow-component-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Knowledge Base API
  slug: open-retell-ai-delete-knowledge-base-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Knowledge Base Source API
  slug: open-retell-ai-delete-knowledge-base-source-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Phone Number API
  slug: open-retell-ai-delete-phone-number-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Retell Llm API
  slug: open-retell-ai-delete-retell-llm-api
- collection_type: open
  name: Retell SDK Add Community Voice Delete Test Case Definition API
  slug: open-retell-ai-delete-test-case-definition-api
- collection_type: open
  name: Retell SDK Add Community Voice End Chat API
  slug: open-retell-ai-end-chat-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Agent API
  slug: open-retell-ai-get-agent-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Agent Versions API
  slug: open-retell-ai-get-agent-versions-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Batch Test API
  slug: open-retell-ai-get-batch-test-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Call API
  slug: open-retell-ai-get-call-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Chat Agent API
  slug: open-retell-ai-get-chat-agent-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Chat Agent Versions API
  slug: open-retell-ai-get-chat-agent-versions-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Chat API
  slug: open-retell-ai-get-chat-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Concurrency API
  slug: open-retell-ai-get-concurrency-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Conversation Flow API
  slug: open-retell-ai-get-conversation-flow-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Conversation Flow Component API
  slug: open-retell-ai-get-conversation-flow-component-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Knowledge Base API
  slug: open-retell-ai-get-knowledge-base-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Mcp Tools API
  slug: open-retell-ai-get-mcp-tools-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Phone Number API
  slug: open-retell-ai-get-phone-number-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Retell Llm API
  slug: open-retell-ai-get-retell-llm-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Test Case Definition API
  slug: open-retell-ai-get-test-case-definition-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Test Run API
  slug: open-retell-ai-get-test-run-api
- collection_type: open
  name: Retell SDK Add Community Voice Get Voice API
  slug: open-retell-ai-get-voice-api
- collection_type: open
  name: Retell SDK Add Community Voice Import Phone Number API
  slug: open-retell-ai-import-phone-number-api
- collection_type: open
  name: Retell SDK Add Community Voice List Agents API
  slug: open-retell-ai-list-agents-api
- collection_type: open
  name: Retell SDK Add Community Voice List Batch Tests API
  slug: open-retell-ai-list-batch-tests-api
- collection_type: open
  name: Retell SDK Add Community Voice List Calls API
  slug: open-retell-ai-list-calls-api
- collection_type: open
  name: Retell SDK Add Community Voice List Chat Agents API
  slug: open-retell-ai-list-chat-agents-api
- collection_type: open
  name: Retell SDK Add Community Voice List Chat API
  slug: open-retell-ai-list-chat-api
- collection_type: open
  name: Retell SDK Add Community Voice List Chats API
  slug: open-retell-ai-list-chats-api
- collection_type: open
  name: Retell SDK Add Community Voice List Conversation Flow Components API
  slug: open-retell-ai-list-conversation-flow-components-api
- collection_type: open
  name: Retell SDK Add Community Voice List Conversation Flows API
  slug: open-retell-ai-list-conversation-flows-api
- collection_type: open
  name: Retell SDK Add Community Voice List Export Requests API
  slug: open-retell-ai-list-export-requests-api
- collection_type: open
  name: Retell SDK Add Community Voice List Knowledge Bases API
  slug: open-retell-ai-list-knowledge-bases-api
- collection_type: open
  name: Retell SDK Add Community Voice List Phone Numbers API
  slug: open-retell-ai-list-phone-numbers-api
- collection_type: open
  name: Retell SDK Add Community Voice List Retell Llms API
  slug: open-retell-ai-list-retell-llms-api
- collection_type: open
  name: Retell SDK Add Community Voice List Test Case Definitions API
  slug: open-retell-ai-list-test-case-definitions-api
- collection_type: open
  name: Retell SDK Add Community Voice List Test Runs API
  slug: open-retell-ai-list-test-runs-api
- collection_type: open
  name: Retell SDK Add Community Voice List Voices API
  slug: open-retell-ai-list-voices-api
- collection_type: open
  name: Retell SDK Add Community Voice Publish Agent Version API
  slug: open-retell-ai-publish-agent-version-api
- collection_type: open
  name: Retell SDK Add Community Voice Register Phone Call API
  slug: open-retell-ai-register-phone-call-api
- collection_type: open
  name: Retell SDK Add Community Voice Search Community Voice API
  slug: open-retell-ai-search-community-voice-api
- collection_type: open
  name: Retell SDK Add Community Voice Stop Call API
  slug: open-retell-ai-stop-call-api
- collection_type: open
  name: Retell SDK Add Community Voice Update Agent API
  slug: open-retell-ai-update-agent-api
- collection_type: open
  name: Retell SDK Add Community Voice Update Call API
  slug: open-retell-ai-update-call-api
- collection_type: open
  name: Retell SDK Add Community Voice Update Chat Agent API
  slug: open-retell-ai-update-chat-agent-api
- collection_type: open
  name: Retell SDK Add Community Voice Update Chat API
  slug: open-retell-ai-update-chat-api
- collection_type: open
  name: Retell SDK Add Community Voice Update Conversation Flow API
  slug: open-retell-ai-update-conversation-flow-api
- collection_type: open
  name: Retell SDK Add Community Voice Update Conversation Flow Component API
  slug: open-retell-ai-update-conversation-flow-component-api
- collection_type: open
  name: Retell SDK Add Community Voice Update Phone Number API
  slug: open-retell-ai-update-phone-number-api
- collection_type: open
  name: Retell SDK Add Community Voice Update Retell Llm API
  slug: open-retell-ai-update-retell-llm-api
- collection_type: open
  name: Retell SDK Add Community Voice Update Test Case Definition API
  slug: open-retell-ai-update-test-case-definition-api
- collection_type: open
  name: Retell SDK
  slug: open-retell-ai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.retellai.com/pricing
- group: other
  href: https://artifacts.apis.io/retell-ai/capabilities/retell-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/retell-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/retell-ai/agentic-access/retell-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/retell-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/retell-ai/security/retell-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retell-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/retell-ai/authentication/retell-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/retell-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RetellAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/retellai
- group: company
  title: ''
  type: Website
  url: https://www.retellai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.retellai.com/
- group: docs
  href: https://artifacts.apis.io/retell-ai/openapi/_original/retell-ai-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/retell-ai-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/retell-ai/plans/retell-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/retell-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/retell-ai/rate-limits/retell-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/retell-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/retell-ai/finops/retell-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/retell-ai-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.retellai.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.retellai.com/blog
created: '2026-05-08'
description: Retell AI provides voice AI infrastructure for building conversational agents with low-latency turn detection, interruption handling, tool calling, knowledge bases, and conversation flows. The Retell SDK exposes a published OpenAPI spec covering agents, calls, voices, knowledge bases, conversation flows, batches, and chat agents.
finops:
- has_sources: true
  method: generated
  name: Retell AI Finops
  primary_unit: ''
  service_category: AI
  slug: retell-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/retell-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.retellai.com over HTTP; 3 tools listed.
  name: Retell AI MCP Server
  slug: retell-ai
modified: '2026-05-29'
name: Retell AI
nav: Providers
network: true
overview: 'Retell AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Add Community Voice API, Add Knowledge Base Sources API, Agent Playground Completion API, and 75 more. Tagged areas include Artificial Intelligence, Voice, Agents, Real-Time, and Conversational AI.


  The Retell AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Retell AI''s developer surface includes pricing, authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Retell AI Plans Pricing
  plan_count: 20
  slug: retell-ai-plans-pricing
- name: Retell AI Price Estimates
  plan_count: 0
  slug: retell-ai-price-estimates
random_paper: 11
rate_limits:
- limit_count: 4
  name: Retell AI Rate Limits
  slug: retell-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Retell AI — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: retell-ai-asyncapi-spectral-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.22
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 11.4
    contract_quality: 58.7
    developer_ergonomics: 23.8
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 78
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/retell-ai/retell-ai-2026-06-20T193039.png
security:
- kind: authentication
  name: Retell AI Authentication
  slug: retell-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Retell AI Domain Security
  slug: retell-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: retell-ai
tags:
- Artificial Intelligence
- Voice
- Agents
- Real-Time
- Conversational AI
- Voice AI
- Voice Agents
website: https://www.retellai.com/
---
