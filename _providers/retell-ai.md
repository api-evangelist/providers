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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 1
  name: Retell AI Agentic Access
  operation_count: 86
  slug: retell-ai-agentic-access
  summary_line: 86 operations · 45 acting · 1 human-in-the-loop
api_count: 2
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
  - id: postV2CreateWebCall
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
  - id: getListAgents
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
    intent: List batch tests with pagination
    question: Can I page through batch test jobs with a cursor?
  - id: getListBatchTests
    intent: List batch test jobs for a response engine
    question: Which batch tests have run for my response engine?
  phrasing_ops: 2
  slug: retell-ai-list-batch-tests-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Calls API from Retell AI — 2 operation(s) for list calls.
  name: Retell AI List Calls API
  phrasing_intents:
  - id: listCalls
    intent: List calls with cursor pagination (v3)
    question: How do I list calls with the v3 cursor pagination response?
  - id: postV2ListCalls
    intent: List calls (v2)
    question: How do I list my call recordings from the v2 API?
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
  - id: listChats
    intent: List my chat history
    question: How do I see all my conversation chats?
  phrasing_ops: 1
  slug: retell-ai-list-chats-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Conversation Flow Components API from Retell AI — 2 operation(s) for list conversation flow components.
  name: Retell AI List Conversation Flow Components API
  phrasing_intents:
  - id: listConversationFlowComponents
    intent: List shared conversation flow components (v2)
    question: Which shared conversation flow components exist in my account?
  - id: getListConversationFlowComponents
    intent: List shared conversation flow components (legacy)
    question: What shared conversation flow components do I have?
  phrasing_ops: 2
  slug: retell-ai-list-conversation-flow-components-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Conversation Flows API from Retell AI — 2 operation(s) for list conversation flows.
  name: Retell AI List Conversation Flows API
  phrasing_intents:
  - id: listConversationFlows
    intent: List conversation flows (v2)
    question: Which conversation flows can I attach to an agent?
  - id: getListConversationFlows
    intent: List conversation flows (legacy)
    question: What conversation flows exist for my agents?
  phrasing_ops: 2
  slug: retell-ai-list-conversation-flows-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Export Requests API from Retell AI — 1 operation(s) for list export requests.
  name: Retell AI List Export Requests API
  phrasing_intents:
  - id: listExportRequests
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
  - id: listPhoneNumbers
    intent: List phone numbers with pagination
    question: Which phone numbers are available for my account?
  - id: getListPhoneNumbers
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
    intent: List LLMs with v2 pagination
    question: What's the v2 way to list LLM response engines with pagination?
  - id: getListRetellLlms
    intent: List Retell LLM response engines
    question: Which Retell LLM response engines can I attach to an agent?
  phrasing_ops: 2
  slug: retell-ai-list-retell-llms-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Test Case Definitions API from Retell AI — 2 operation(s) for list test case definitions.
  name: Retell AI List Test Case Definitions API
  phrasing_intents:
  - id: listTestCaseDefinitions
    intent: List test case definitions with pagination
    question: Can I page through test case definitions with a cursor?
  - id: getListTestCaseDefinitions
    intent: List test case definitions for a response engine
    question: What test cases are defined for a Retell LLM?
  phrasing_ops: 2
  slug: retell-ai-list-test-case-definitions-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Test Runs API from Retell AI — 2 operation(s) for list test runs.
  name: Retell AI List Test Runs API
  phrasing_intents:
  - id: listTestRuns
    intent: List test runs with pagination
    question: Can I page through the test runs of a batch job?
  - id: getListTestRunsByTestCaseBatchJobId
    intent: List test runs for a batch job
    question: What test runs were run as part of a batch test job?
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
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Backfill Contact Analysis Data API from Retell AI, for backfill contact analysis data.
  name: Retell AI Backfill Contact Analysis Data API
  slug: retell-ai-backfill-contact-analysis-data-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create App API from Retell AI, for create app.
  name: Retell AI Create App API
  slug: retell-ai-create-app-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Asset API from Retell AI, for create asset.
  name: Retell AI Create Asset API
  slug: retell-ai-create-asset-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Campaign API from Retell AI, for create campaign.
  name: Retell AI Create Campaign API
  slug: retell-ai-create-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Contact API from Retell AI, for create contact.
  name: Retell AI Create Contact API
  slug: retell-ai-create-contact-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Create Contact Import API from Retell AI, for create contact import.
  name: Retell AI Create Contact Import API
  slug: retell-ai-create-contact-import-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete App API from Retell AI, for delete app.
  name: Retell AI Delete App API
  slug: retell-ai-delete-app-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Campaign API from Retell AI, for delete campaign.
  name: Retell AI Delete Campaign API
  slug: retell-ai-delete-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Chat API from Retell AI, for delete chat.
  name: Retell AI Delete Chat API
  slug: retell-ai-delete-chat-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Delete Contact API from Retell AI, for delete contact.
  name: Retell AI Delete Contact API
  slug: retell-ai-delete-contact-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Duplicate Campaign API from Retell AI, for duplicate campaign.
  name: Retell AI Duplicate Campaign API
  slug: retell-ai-duplicate-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Agent Root API from Retell AI, for get agent root.
  name: Retell AI Get Agent Root API
  slug: retell-ai-get-agent-root-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Api Key Info API from Retell AI, for get api key info.
  name: Retell AI Get Api Key Info API
  slug: retell-ai-get-api-key-info-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get App API from Retell AI, for get app.
  name: Retell AI Get App API
  slug: retell-ai-get-app-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get App Tool Schema API from Retell AI, for get app tool schema.
  name: Retell AI Get App Tool Schema API
  slug: retell-ai-get-app-tool-schema-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Backfill Contact Job Status API from Retell AI, for get backfill contact job status.
  name: Retell AI Get Backfill Contact Job Status API
  slug: retell-ai-get-backfill-contact-job-status-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Campaign API from Retell AI, for get campaign.
  name: Retell AI Get Campaign API
  slug: retell-ai-get-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Campaign Contact API from Retell AI, for get campaign contact.
  name: Retell AI Get Campaign Contact API
  slug: retell-ai-get-campaign-contact-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Contact API from Retell AI, for get contact.
  name: Retell AI Get Contact API
  slug: retell-ai-get-contact-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Contact By Phone API from Retell AI, for get contact by phone.
  name: Retell AI Get Contact By Phone API
  slug: retell-ai-get-contact-by-phone-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Crm Config API from Retell AI, for get crm config.
  name: Retell AI Get Crm Config API
  slug: retell-ai-get-crm-config-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Crm Schema API from Retell AI, for get crm schema.
  name: Retell AI Get Crm Schema API
  slug: retell-ai-get-crm-schema-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Handbook Presets API from Retell AI, for get handbook presets.
  name: Retell AI Get Handbook Presets API
  slug: retell-ai-get-handbook-presets-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Get Sync Job Status API from Retell AI, for get sync job status.
  name: Retell AI Get Sync Job Status API
  slug: retell-ai-get-sync-job-status-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Launch Campaign API from Retell AI, for launch campaign.
  name: Retell AI Launch Campaign API
  slug: retell-ai-launch-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Agent Versions API from Retell AI, for list agent versions.
  name: Retell AI List Agent Versions API
  slug: retell-ai-list-agent-versions-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List App Templates API from Retell AI, for list app templates.
  name: Retell AI List App Templates API
  slug: retell-ai-list-app-templates-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List App Usages API from Retell AI, for list app usages.
  name: Retell AI List App Usages API
  slug: retell-ai-list-app-usages-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Apps API from Retell AI, for list apps.
  name: Retell AI List Apps API
  slug: retell-ai-list-apps-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Campaign API from Retell AI, for list campaign.
  name: Retell AI List Campaign API
  slug: retell-ai-list-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Campaign Contacts API from Retell AI, for list campaign contacts.
  name: Retell AI List Campaign Contacts API
  slug: retell-ai-list-campaign-contacts-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Contact Conversations API from Retell AI, for list contact conversations.
  name: Retell AI List Contact Conversations API
  slug: retell-ai-list-contact-conversations-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The List Contacts API from Retell AI, for list contacts.
  name: Retell AI List Contacts API
  slug: retell-ai-list-contacts-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Listen Live Call API from Retell AI, for listen live call.
  name: Retell AI Listen Live Call API
  slug: retell-ai-listen-live-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Pause Campaign API from Retell AI, for pause campaign.
  name: Retell AI Pause Campaign API
  slug: retell-ai-pause-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Purchase Campaign Numbers API from Retell AI, for purchase campaign numbers.
  name: Retell AI Purchase Campaign Numbers API
  slug: retell-ai-purchase-campaign-numbers-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Record Chat Message API from Retell AI, for record chat message.
  name: Retell AI Record Chat Message API
  slug: retell-ai-record-chat-message-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Refresh Knowledge Base API from Retell AI, for refresh knowledge base.
  name: Retell AI Refresh Knowledge Base API
  slug: retell-ai-refresh-knowledge-base-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Repair Agent API from Retell AI, for repair agent.
  name: Retell AI Repair Agent API
  slug: retell-ai-repair-agent-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Rerun Call Analysis API from Retell AI, for rerun call analysis.
  name: Retell AI Rerun Call Analysis API
  slug: retell-ai-rerun-call-analysis-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Rerun Chat Analysis API from Retell AI, for rerun chat analysis.
  name: Retell AI Rerun Chat Analysis API
  slug: retell-ai-rerun-chat-analysis-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Resume Campaign API from Retell AI, for resume campaign.
  name: Retell AI Resume Campaign API
  slug: retell-ai-resume-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Run Sync Job API from Retell AI, for run sync job.
  name: Retell AI Run Sync Job API
  slug: retell-ai-run-sync-job-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Stop Campaign API from Retell AI, for stop campaign.
  name: Retell AI Stop Campaign API
  slug: retell-ai-stop-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Stop Campaign Contact API from Retell AI, for stop campaign contact.
  name: Retell AI Stop Campaign Contact API
  slug: retell-ai-stop-campaign-contact-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Take Over Live Call API from Retell AI, for take over live call.
  name: Retell AI Take Over Live Call API
  slug: retell-ai-take-over-live-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Test App Auth API from Retell AI, for test app auth.
  name: Retell AI Test App Auth API
  slug: retell-ai-test-app-auth-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Agent Root API from Retell AI, for update agent root.
  name: Retell AI Update Agent Root API
  slug: retell-ai-update-agent-root-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update App API from Retell AI, for update app.
  name: Retell AI Update App API
  slug: retell-ai-update-app-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Campaign API from Retell AI, for update campaign.
  name: Retell AI Update Campaign API
  slug: retell-ai-update-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Contact API from Retell AI, for update contact.
  name: Retell AI Update Contact API
  slug: retell-ai-update-contact-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Crm Config API from Retell AI, for update crm config.
  name: Retell AI Update Crm Config API
  slug: retell-ai-update-crm-config-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Update Live Call API from Retell AI, for update live call.
  name: Retell AI Update Live Call API
  slug: retell-ai-update-live-call-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Upload And Launch Campaign API from Retell AI, for upload and launch campaign.
  name: Retell AI Upload And Launch Campaign API
  slug: retell-ai-upload-and-launch-campaign-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Upload Contact Import File API from Retell AI, for upload contact import file.
  name: Retell AI Upload Contact Import File API
  slug: retell-ai-upload-contact-import-file-api
- baseURL: https://api.retellai.com
  baseurl_source: declared
  description: The Validate Campaign API from Retell AI, for validate campaign.
  name: Retell AI Validate Campaign API
  slug: retell-ai-validate-campaign-api
artifact_total: 307
asyncapis:
- description: 'AsyncAPI 2.6 description of Retell AI''s publicly documented WebSocket surfaces. All events are sourced from the official Retell AI documentation (https://docs.retellai.com) and cover: * Custom LLM Web'
  name: Retell AI WebSocket APIs
  slug: retell-ai-asyncapi
- description: ''
  name: Retell Ai Webhooks
  slug: retell-ai-webhooks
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
- group: operate
  href: https://artifacts.apis.io/retell-ai/changelog/retell-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/retell-ai-changelog.yml
- group: build
  href: https://artifacts.apis.io/retell-ai/packages/retell-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/retell-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/retell-ai/packages/retell-ai-packages.yml
  title: ''
  type: Packages
  url: packages/retell-ai-packages.yml
- group: start
  title: ''
  type: Login
  url: https://affiliate.retellai.com/login
- group: design
  href: https://artifacts.apis.io/retell-ai/rules/retell-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/retell-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/retell-ai/rules/retell-ai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/retell-ai-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/retell-ai/json-ld/retell-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/retell-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/retell-ai/vocabulary/retell-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/retell-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/retell-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/retell-ai/asyncapi/retell-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/retell-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/retell-ai/data-model/retell-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/retell-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/retell-ai/conventions/retell-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/retell-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/retell-ai/conventions/retell-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/retell-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/retell-ai/errors/retell-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/retell-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/retell-ai/conformance/retell-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/retell-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/retell-ai/overlays/retell-ai-add-community-voice-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/retell-ai-add-community-voice-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/retell-ai/llms/retell-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/retell-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/retell-ai/a2a/retell-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/retell-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/retell-ai/mcp/retell-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/retell-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/retell-ai/well-known/retell-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/retell-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/retell-ai/hosts/retell-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/retell-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/retell-ai/integrations/retell-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/retell-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/retell-ai/vendors/retell-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/retell-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.retellai.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.retellai.com/legal/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.retellai.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.retellai.com/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.retellai.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.retellai.com/get-started/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://www.retellai.com/pricing
- group: other
  href: https://artifacts.apis.io/retell-ai/capabilities/retell-ai-capability-edges.yml
  title: Retell AI Business Capability Map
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
- group: build
  title: ''
  type: Integrations
  url: https://www.retellai.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.retellai.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.retellai.com/blog
created: '2026-05-08'
description: Retell AI delivers a comprehensive voice AI platform that enables developers to build, test, and deploy conversational agents with real‑time, low‑latency turn detection and interruption handling. The service supports tool calling, knowledge‑base integration, and customizable conversation flows, all powered by large language models such as OpenAI GPT, Anthropic Claude, and Retell’s own Tell‑1. Through a robust SDK and fully documented OpenAPI specifications, users can manage agents, voice profiles, phone numbers, batch calls, and analytics, making it suitable for contact‑center automation, customer support, and enterprise voice applications.
finops:
- has_sources: true
  method: generated
  name: Retell AI Finops
  primary_unit: ''
  service_category: AI
  slug: retell-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/retell-ai.png
json_schemas:
- name: AgentFilter
  property_count: 2
  slug: retell-ai-agent-filter
- name: AgentOverrideRequest
  property_count: 3
  slug: retell-ai-agent-override-request
- name: AgentRequest
  property_count: 57
  slug: retell-ai-agent-request
- name: AgentResponse
  property_count: 63
  slug: retell-ai-agent-response
- name: AgentRootResponse
  property_count: 4
  slug: retell-ai-agent-root-response
- name: AgentVersionReference
  property_count: 0
  slug: retell-ai-agent-version-reference
- name: AgentVersionSummary
  property_count: 6
  slug: retell-ai-agent-version-summary
- name: AgentWeight
  property_count: 3
  slug: retell-ai-agent-weight
- name: AppCRMConfig
  property_count: 5
  slug: retell-ai-app-crmconfig
- name: AppProvider
  property_count: 0
  slug: retell-ai-app-provider
- name: AppResponse
  property_count: 13
  slug: retell-ai-app-response
- name: AppTemplate
  property_count: 5
  slug: retell-ai-app-template
- name: AppType
  property_count: 0
  slug: retell-ai-app-type
- name: AppUsageResponse
  property_count: 0
  slug: retell-ai-app-usage-response
- name: Asset
  property_count: 6
  slug: retell-ai-asset
- name: AuthConfigRequest
  property_count: 0
  slug: retell-ai-auth-config-request
- name: BatchCallResponse
  property_count: 6
  slug: retell-ai-batch-call-response
- name: BatchCallTask
  property_count: 8
  slug: retell-ai-batch-call-task
- name: CallFilter
  property_count: 23
  slug: retell-ai-call-filter
- name: CallTimeWindow
  property_count: 3
  slug: retell-ai-call-time-window
- name: CampaignContactDetail
  property_count: 13
  slug: retell-ai-campaign-contact-detail
- name: CampaignContactListResponse
  property_count: 4
  slug: retell-ai-campaign-contact-list-response
- name: CampaignContactSource
  property_count: 3
  slug: retell-ai-campaign-contact-source
- name: CampaignContactValidationConfig
  property_count: 6
  slug: retell-ai-campaign-contact-validation-config
- name: CampaignFilter
  property_count: 2
  slug: retell-ai-campaign-filter
- name: CampaignNumberConfig
  property_count: 5
  slug: retell-ai-campaign-number-config
- name: CampaignResponse
  property_count: 11
  slug: retell-ai-campaign-response
- name: CampaignSequenceInput
  property_count: 8
  slug: retell-ai-campaign-sequence-input
- name: CampaignWithSequenceResponse
  property_count: 12
  slug: retell-ai-campaign-with-sequence-response
- name: ChatAgentRequest
  property_count: 22
  slug: retell-ai-chat-agent-request
- name: ChatAgentResponse
  property_count: 28
  slug: retell-ai-chat-agent-response
- name: ChatMessageInput
  property_count: 0
  slug: retell-ai-chat-message-input
- name: ChatResponse
  property_count: 15
  slug: retell-ai-chat-response
- name: ContactConversationListResponse
  property_count: 3
  slug: retell-ai-contact-conversation-list-response
- name: ContactListResponse
  property_count: 4
  slug: retell-ai-contact-list-response
- name: Contact
  property_count: 14
  slug: retell-ai-contact
- name: ContactTag
  property_count: 2
  slug: retell-ai-contact-tag
- name: ConversationFlowComponentResponse
  property_count: 10
  slug: retell-ai-conversation-flow-component-response
- name: ConversationFlowComponent
  property_count: 7
  slug: retell-ai-conversation-flow-component
- name: ConversationFlowResponse
  property_count: 19
  slug: retell-ai-conversation-flow-response
- name: ConversationFlow
  property_count: 17
  slug: retell-ai-conversation-flow
- name: CreateAgentVersionRequest
  property_count: 1
  slug: retell-ai-create-agent-version-request
- name: CreateConversationFlowComponentRequest
  property_count: 7
  slug: retell-ai-create-conversation-flow-component-request
- name: CreateConversationFlowRequest
  property_count: 17
  slug: retell-ai-create-conversation-flow-request
- name: CRMAnalysisDataMapping
  property_count: 3
  slug: retell-ai-crmanalysis-data-mapping
- name: CRMConfig
  property_count: 9
  slug: retell-ai-crmconfig
- name: CRMCustomFieldSchema
  property_count: 5
  slug: retell-ai-crmcustom-field-schema
- name: CRMSyncMapping
  property_count: 2
  slug: retell-ai-crmsync-mapping
- name: DisconnectionReason
  property_count: 0
  slug: retell-ai-disconnection-reason
- name: HandbookPrompts
  property_count: 10
  slug: retell-ai-handbook-prompts
- name: JobStatus
  property_count: 5
  slug: retell-ai-job-status
- name: KnowledgeBaseAddSourcesRequest
  property_count: 3
  slug: retell-ai-knowledge-base-add-sources-request
- name: KnowledgeBaseRequest
  property_count: 7
  slug: retell-ai-knowledge-base-request
- name: KnowledgeBaseResponse
  property_count: 8
  slug: retell-ai-knowledge-base-response
- name: ListCampaignContactsRequest
  property_count: 4
  slug: retell-ai-list-campaign-contacts-request
- name: ListContactsRequest
  property_count: 7
  slug: retell-ai-list-contacts-request
- name: ListenLiveCallResponse
  property_count: 7
  slug: retell-ai-listen-live-call-response
- name: MCPToolDefinition
  property_count: 3
  slug: retell-ai-mcptool-definition
- name: MessageOrToolCall
  property_count: 0
  slug: retell-ai-message-or-tool-call
- name: NumberFilter
  property_count: 3
  slug: retell-ai-number-filter
- name: PaginatedResponseBase
  property_count: 2
  slug: retell-ai-paginated-response-base
- name: PhoneNumberResponse
  property_count: 16
  slug: retell-ai-phone-number-response
- name: PublishAgentVersionRequest
  property_count: 2
  slug: retell-ai-publish-agent-version-request
- name: RangeFilter
  property_count: 3
  slug: retell-ai-range-filter
- name: RetellLlmRequest
  property_count: 17
  slug: retell-ai-retell-llm-request
- name: RetellLLMResponse
  property_count: 20
  slug: retell-ai-retell-llmresponse
- name: RetellResponseEngine
  property_count: 0
  slug: retell-ai-retell-response-engine
- name: TestCaseBatchJob
  property_count: 9
  slug: retell-ai-test-case-batch-job
- name: TestCaseDefinitionInput
  property_count: 7
  slug: retell-ai-test-case-definition-input
- name: TestCaseDefinition
  property_count: 11
  slug: retell-ai-test-case-definition
- name: TestCaseJob
  property_count: 8
  slug: retell-ai-test-case-job
- name: ToolMock
  property_count: 4
  slug: retell-ai-tool-mock
- name: ToolParameter
  property_count: 4
  slug: retell-ai-tool-parameter
- name: UpdateAgentRootRequest
  property_count: 1
  slug: retell-ai-update-agent-root-request
- name: V2CallResponse
  property_count: 0
  slug: retell-ai-v2-call-response
- name: V2PhoneCallResponse
  property_count: 36
  slug: retell-ai-v2-phone-call-response
- name: V2WebCallResponse
  property_count: 33
  slug: retell-ai-v2-web-call-response
- name: V3CallResponse
  property_count: 0
  slug: retell-ai-v3-call-response
- name: V3ChatResponse
  property_count: 15
  slug: retell-ai-v3-chat-response
- name: VoiceResponse
  property_count: 7
  slug: retell-ai-voice-response
jsonld:
- class_count: 120
  name: Retell Ai Context
  property_count: 329
  slug: retell-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.retellai.com over HTTP; 3 tools listed.
  name: Retell AI MCP Server
  slug: retell-ai
modified: '2026-05-29'
name: Retell AI
nav: Providers
network: true
overview: 'Retell AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 134 APIs, including Add Community Voice API, Add Knowledge Base Sources API, Agent Playground Completion API, and 131 more. Tagged areas include Artificial Intelligence, Voice, Agents, Real-Time, and Conversational AI.


  The Retell AI catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Retell AI''s developer surface includes changelog, getting-started guide, pricing, authentication, documentation, engineering blog, and 39 more developer resources.'
plans:
- name: Retell AI Plans Pricing
  plan_count: 20
  slug: retell-ai-plans-pricing
- name: Retell AI Price Estimates
  plan_count: 0
  slug: retell-ai-price-estimates
random_paper: 15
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
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Retell AI API Rules
  rule_count: 68
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 11
  slug: retell-ai-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 17.9
      score: 21.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.49
  coverage:
    artifact_dirs: 36
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 72.2
    developer_ergonomics: 48.1
    discoverability: 76.7
    operational_transparency: 47.6
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 134
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 1
skills:
- name: create-agent
  slug: retell-ai-create-agent
  url: https://artifacts.apis.io/retell-ai/skills/retell-ai-create-agent.md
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
