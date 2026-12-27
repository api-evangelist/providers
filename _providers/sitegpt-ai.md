---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 111
  human_in_the_loop: 2
  name: sitegpt-ai Agentic Access
  operation_count: 175
  slug: sitegpt-ai-agentic-access
  summary_line: 175 operations · 111 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Account API from sitegpt-ai — 6 operation(s) for account.
  name: sitegpt-ai Account API
  phrasing_intents:
  - id: getMe
    intent: Get the authenticated user
    question: Who am I logged in as on SiteGPT?
  - id: getAccount
    intent: Get the current account
    question: What account am I currently using?
  - id: updateAccountProfile
    intent: Update my user profile name
    question: How do I change the name on my account profile?
  - id: uploadAccountProfilePicture
    intent: Upload a profile picture
    question: How do I upload a profile picture?
  - id: deleteAccountProfilePicture
    intent: Delete my profile picture
    question: How do I remove my profile picture?
  - id: getUsage
    intent: Get account usage
    question: How much have I used this billing period?
  - id: getLimits
    intent: Get account limits and quotas
    question: What are my account limits?
  phrasing_ops: 7
  slug: sitegpt-ai-account-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Billing API from sitegpt-ai — 2 operation(s) for billing.
  name: sitegpt-ai Billing API
  phrasing_intents:
  - id: getBillingSubscription
    intent: Get the billing subscription
    question: What subscription is my account on?
  - id: listBillingInvoices
    intent: List billing invoices
    question: Where can I download my past invoices?
  phrasing_ops: 2
  slug: sitegpt-ai-billing-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to manage different chatbots. APIs include `Fetching All Chatbots`, `Creating New Chatbot`, Fetching One Chatbot`, `Updating Chatbot Appearance` and `Deleting Chatbot`.
  name: sitegpt-ai Chatbot API
  phrasing_intents:
  - id: fetch-all-chatbots
    intent: List all chatbots
    question: Which chatbots have been created in my account?
  - id: create-chatbot
    intent: Create a chatbot
    question: How do I create a new chatbot?
  - id: fetch-chatbot
    intent: Get a chatbot
    question: How do I view one chatbot's details?
  - id: delete-chatbot
    intent: Delete a chatbot
    question: How do I delete a chatbot?
  phrasing_ops: 4
  slug: sitegpt-ai-chatbot-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to update appearance of the chatbot.
  name: sitegpt-ai Chatbot Appearance API
  phrasing_intents:
  - id: update-chatbot-appearance
    intent: Update a chatbot's appearance
    question: How do I change the chatbot's color and font size?
  phrasing_ops: 1
  slug: sitegpt-ai-chatbot-appearance-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to manage `Conversation Starters` of a particular chatbot. APIs include `Fetching All Conversation Starters`, `Adding New Conversation Starter`, `Fetching One Conversation Starter`, `Updating Con
  name: sitegpt-ai Chatbot Conversation Starters API
  phrasing_intents:
  - id: fetch-all-conversation-starters
    intent: List a chatbot's conversation starters
    question: What conversation starters are set up on my chatbot?
  - id: add-conversation-starter
    intent: Add a conversation starter to a chatbot
    question: How do I add a new quick prompt to my chatbot?
  - id: fetch-conversation-starter
    intent: Get one conversation starter
    question: What does a specific conversation starter on my chatbot say?
  - id: update-conversation-starter
    intent: Update a conversation starter
    question: Can I change the message a conversation starter sends?
  - id: delete-conversation-starter
    intent: Delete a conversation starter
    question: How do I remove a quick prompt from my chatbot?
  phrasing_ops: 5
  slug: sitegpt-ai-chatbot-conversation-starters-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to modify custom content of the chatbot.
  name: sitegpt-ai Chatbot Custom Content API
  phrasing_intents:
  - id: modify-chatbot-custom-content
    intent: Add or update a chatbot's custom content
    question: How do I give my chatbot custom instructions or knowledge?
  phrasing_ops: 1
  slug: sitegpt-ai-chatbot-custom-content-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to manage `Follow up Prompts` of a particular chatbot. APIs include `Fetching All Follow up Prompts`, `Adding New Follow up Prompt`, `Fetching One Follow up Prompt`, `Updating Follow up Prompt` a
  name: sitegpt-ai Chatbot Follow Up Prompts API
  phrasing_intents:
  - id: fetch-all-follow-up-prompts
    intent: List a chatbot's follow-up prompts
    question: What follow-up prompts are set up on my chatbot?
  - id: add-follow-up-prompt
    intent: Add a follow-up prompt to a chatbot
    question: How do I add a quick reply button to my chatbot?
  - id: fetch-follow-up-prompt
    intent: Get one follow-up prompt
    question: What message does a specific follow-up prompt send?
  - id: update-follow-up-prompt
    intent: Update a follow-up prompt
    question: Can I change the message a follow-up prompt sends?
  - id: delete-follow-up-prompt
    intent: Delete a follow-up prompt
    question: How do I remove a quick reply button from my chatbot?
  phrasing_ops: 5
  slug: sitegpt-ai-chatbot-follow-up-prompts-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to manage (add/update/delete) icons related to a particular chatbot.
  name: sitegpt-ai Chatbot Icons API
  phrasing_intents:
  - id: add-update-chatbot-icons
    intent: Set or replace chatbot icons
    question: How do I upload a new bot icon for my chatbot?
  - id: delete-chatbot-icon
    intent: Remove a chatbot's icons
    question: How do I clear the icon on a chatbot?
  phrasing_ops: 2
  slug: sitegpt-ai-chatbot-icons-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to fetch internal links of any url and to add certain links to a particular chatbot.
  name: sitegpt-ai Chatbot Links API
  phrasing_intents:
  - id: add-links-to-chatbot-v0
    intent: Add URLs to a chatbot (v0)
    question: How do I add a batch of URLs to a chatbot with the older v0 endpoint?
  - id: add-content-to-chatbot-v1
    intent: Add content to a chatbot
    question: How do I add URLs to a chatbot?
  phrasing_ops: 2
  slug: sitegpt-ai-chatbot-links-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to send a message to a particular thread or start a new conversation with in a particular chatbot.
  name: sitegpt-ai Chatbot Messages API
  phrasing_intents:
  - id: send-message
    intent: Send a message to a chatbot thread
    question: How do I send a message to a user's chat thread with my chatbot?
  - id: update-message
    intent: React to a chatbot message
    question: How do I react to a message in a chatbot thread?
  phrasing_ops: 2
  slug: sitegpt-ai-chatbot-messages-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to manage personas of the chatbot.
  name: sitegpt-ai Chatbot Personas API
  phrasing_intents:
  - id: fetch-all-chatbot-personas
    intent: List a chatbot's personas
    question: What personas are defined for my chatbot?
  - id: add-chatbot-persona
    intent: Add a persona to a chatbot
    question: How do I give my chatbot a custom persona with instructions?
  - id: fetch-chatbot-persona
    intent: Get one chatbot persona
    question: What are the instructions of a specific persona on my chatbot?
  - id: update-chatbot-persona
    intent: Update a chatbot persona
    question: Can I change the instructions of an existing persona?
  - id: delete-chatbot-persona
    intent: Delete a chatbot persona
    question: How do I remove a persona from my chatbot?
  - id: assign-persona-to-chatbot
    intent: Assign a persona to a chatbot
    question: How do I make a persona the active persona of my chatbot?
  phrasing_ops: 6
  slug: sitegpt-ai-chatbot-personas-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to manage prompts of the chatbot.
  name: sitegpt-ai Chatbot Prompts API
  phrasing_intents:
  - id: fetch-all-chatbot-prompts
    intent: List a chatbot's custom prompts
    question: What custom prompts have I added to my chatbot?
  - id: add-chatbot-prompt
    intent: Add a custom prompt to a chatbot
    question: How do I add a custom instruction to my chatbot?
  - id: fetch-chatbot-prompt
    intent: Get one chatbot prompt
    question: What instructions does a specific chatbot prompt contain?
  - id: update-chatbot-prompt
    intent: Update a chatbot prompt
    question: Can I change the instructions of an existing chatbot prompt?
  - id: delete-chatbot-prompt
    intent: Delete a chatbot prompt
    question: How do I remove a custom prompt from my chatbot?
  - id: assign-prompt-to-chatbot
    intent: Assign a prompt to a chatbot
    question: How do I attach a prompt to a chatbot so it uses it?
  phrasing_ops: 6
  slug: sitegpt-ai-chatbot-prompts-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to update different settings of the chatbot. APIs include `General Settings`, `User Data Settings`, `Chat Mode Settings`, `Localization Settings` and `Advanced Settings`.
  name: sitegpt-ai Chatbot Settings API
  phrasing_intents:
  - id: update-chatbot-advanced-settings
    intent: Set advanced settings on a chatbot
    question: How do I change the creativity and temperature of a chatbot?
  - id: update-chatbot-chat-mode-settings
    intent: Switch a chatbot between chat modes
    question: How do I switch a chatbot to a different chat mode?
  - id: update-chatbot-general-settings
    intent: Update a chatbot's general settings
    question: How do I change a chatbot's description or model?
  - id: update-chatbot-localization-settings
    intent: Set a chatbot's language and locale
    question: How do I make a chatbot display in a different language?
  - id: update-chatbot-user-data-settings
    intent: Collect user details in a chatbot
    question: How do I ask visitors for their name or phone number?
  phrasing_ops: 5
  slug: sitegpt-ai-chatbot-settings-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to manage threads related to a particular chatbot. APIs include `Fetching All Threads`, `Fetching One Thread` and `Update Thread`.
  name: sitegpt-ai Chatbot Threads API
  phrasing_intents:
  - id: fetch-all-chatbot-threads
    intent: List a chatbot's conversation threads
    question: Which conversation threads exist for a chatbot?
  - id: create-chatbot-thread
    intent: Start a new conversation thread
    question: How do I start a fresh conversation thread for a chatbot?
  - id: fetch-chatbot-thread
    intent: Get one chatbot conversation thread
    question: What are the details of a specific chatbot thread?
  - id: update-chatbot-thread
    intent: Update a chatbot conversation thread
    question: How do I change the chat mode or webhook of a thread?
  - id: escalate-conversation
    intent: Escalate a chatbot conversation thread
    question: How do I escalate a chatbot conversation to a human agent?
  phrasing_ops: 5
  slug: sitegpt-ai-chatbot-threads-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Chatbots API from sitegpt-ai — 7 operation(s) for chatbots.
  name: sitegpt-ai Chatbots API
  phrasing_intents:
  - id: listChatbots
    intent: List my chatbots
    question: Which chatbots do I have access to?
  - id: createChatbot
    intent: Create a chatbot
    question: How do I create a new chatbot?
  - id: getChatbot
    intent: Get a chatbot
    question: What is the title and description of one chatbot?
  - id: updateChatbot
    intent: Rename or redescribe a chatbot
    question: Can I rename an existing chatbot?
  - id: deleteChatbot
    intent: Delete a chatbot
    question: How do I delete a chatbot?
  - id: getChatbotDashboard
    intent: Get a chatbot's dashboard summary
    question: What is the setup state and usage of my chatbot?
  - id: getChatbotAnalytics
    intent: Get a chatbot's daily engagement analytics
    question: How many widget opens and conversations did my chatbot get?
  - id: uploadChatbotIcon
    intent: Upload a chatbot icon
    question: How do I upload a custom icon for my chatbot?
  phrasing_ops: 10
  slug: sitegpt-ai-chatbots-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Conversation Followups API from sitegpt-ai — 3 operation(s) for conversation followups.
  name: sitegpt-ai Conversation Followups API
  phrasing_intents:
  - id: listFollowups
    intent: List a chatbot's conversation followups
    question: What followup prompts are set up for my chatbot?
  - id: createFollowup
    intent: Add a conversation followup
    question: How do I add a followup prompt that sends a message after a conversation?
  - id: getFollowup
    intent: Get one conversation followup
    question: What message and link does a specific followup contain?
  - id: updateFollowup
    intent: Update a conversation followup
    question: Can I change the message or link on an existing followup?
  - id: deleteFollowup
    intent: Delete a conversation followup
    question: How do I remove a followup prompt from a chatbot?
  - id: reorderFollowups
    intent: Reorder a chatbot's followups
    question: How do I change the order in which followups appear?
  phrasing_ops: 6
  slug: sitegpt-ai-conversation-followups-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Conversation Starters API from sitegpt-ai — 3 operation(s) for conversation starters.
  name: sitegpt-ai Conversation Starters API
  phrasing_intents:
  - id: listStarters
    intent: List a chatbot's conversation starters
    question: What conversation starters are set up on my chatbot?
  - id: createStarter
    intent: Add a conversation starter
    question: How do I add a new starter prompt to a chatbot?
  - id: getStarter
    intent: Get one conversation starter
    question: What message and link does a specific starter prompt show?
  - id: updateStarter
    intent: Update a conversation starter
    question: Can I change the message of an existing starter prompt?
  - id: deleteStarter
    intent: Delete a conversation starter
    question: How do I remove a starter prompt from a chatbot?
  - id: reorderStarters
    intent: Reorder a chatbot's conversation starters
    question: How do I change the order in which a chatbot's starters appear?
  phrasing_ops: 6
  slug: sitegpt-ai-conversation-starters-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Conversations API from sitegpt-ai — 10 operation(s) for conversations.
  name: sitegpt-ai Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List chatbot conversations
    question: Which conversations has a particular chatbot had with visitors?
  - id: createConversation
    intent: Start a new chatbot conversation
    question: How do I start a new conversation with a visitor through my chatbot?
  - id: runConversationAction
    intent: Run a bulk action on conversations
    question: Can I mark several conversations as important or resolved in one request?
  - id: getConversation
    intent: Get one chatbot conversation
    question: What is the full transcript of a single conversation?
  - id: updateConversation
    intent: Update a chatbot conversation
    question: Can I mark a conversation as resolved or important?
  - id: deleteConversation
    intent: Delete a chatbot conversation
    question: How do I permanently delete a conversation?
  - id: escalateConversation
    intent: Escalate a conversation to human support
    question: How do I hand a chatbot conversation over to a human agent?
  - id: switchConversationToAi
    intent: Switch an escalated conversation back to AI
    question: How do I hand an escalated conversation back to the chatbot?
  phrasing_ops: 13
  slug: sitegpt-ai-conversations-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Custom Responses API from sitegpt-ai — 2 operation(s) for custom responses.
  name: sitegpt-ai Custom Responses API
  phrasing_intents:
  - id: listCustomResponses
    intent: List a chatbot's custom responses
    question: What custom responses are set up for my chatbot?
  - id: createCustomResponse
    intent: Add a custom response to a chatbot
    question: How do I teach my chatbot a new answer?
  - id: getCustomResponse
    intent: Get one custom response
    question: What question and answer does a specific custom response hold?
  - id: updateCustomResponse
    intent: Update a custom response
    question: Can I change the answer a chatbot gives for a custom response?
  - id: deleteCustomResponse
    intent: Delete a custom response
    question: How do I remove a custom response from a chatbot?
  phrasing_ops: 5
  slug: sitegpt-ai-custom-responses-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Discovery API from sitegpt-ai — 3 operation(s) for discovery.
  name: sitegpt-ai Discovery API
  phrasing_intents:
  - id: getOpenApiSpec
    intent: Get the SiteGPT agent API OpenAPI document
    question: Where is the full OpenAPI spec for the SiteGPT agent API?
  - id: getAgentManifest
    intent: Get the SiteGPT agent manifest
    question: What does the SiteGPT agent manifest contain?
  - id: healthCheck
    intent: Check that the SiteGPT API is up
    question: Is the SiteGPT API responding right now?
  phrasing_ops: 3
  slug: sitegpt-ai-discovery-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Instructions API from sitegpt-ai — 3 operation(s) for instructions.
  name: sitegpt-ai Instructions API
  phrasing_intents:
  - id: listInstructions
    intent: List a chatbot's instructions
    question: What instructions are set on my chatbot?
  - id: createInstruction
    intent: Create chatbot instructions
    question: How do I add a new instruction to a chatbot?
  - id: getInstruction
    intent: Get one chatbot instruction
    question: How do I read a single instruction on a chatbot?
  - id: updateInstruction
    intent: Update a chatbot instruction
    question: How do I change the text of an existing chatbot instruction?
  - id: deleteInstruction
    intent: Delete a chatbot instruction
    question: How do I delete a custom instruction from a chatbot?
  - id: useInstruction
    intent: Make instructions active on a chatbot
    question: How do I make a chatbot use a specific instruction?
  phrasing_ops: 6
  slug: sitegpt-ai-instructions-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Knowledge API from sitegpt-ai — 12 operation(s) for knowledge.
  name: sitegpt-ai Knowledge API
  phrasing_intents:
  - id: listKnowledgeDocuments
    intent: List a chatbot's knowledge documents
    question: Which documents are in my chatbot's knowledge base?
  - id: getKnowledgeDocument
    intent: Get one knowledge document
    question: What content does a specific knowledge document hold?
  - id: updateKnowledgeDocument
    intent: Replace a knowledge document's content
    question: How do I overwrite the content of a knowledge document?
  - id: deleteKnowledgeDocument
    intent: Delete one knowledge document
    question: How do I remove a single knowledge document from a chatbot?
  - id: getKnowledgeDocumentStats
    intent: Get knowledge document stats
    question: How many knowledge documents does my chatbot have?
  - id: deleteKnowledgeDocuments
    intent: Bulk delete knowledge documents
    question: How do I delete several knowledge documents at once?
  - id: resyncKnowledgeDocuments
    intent: Resync knowledge documents
    question: How do I force a resync of my chatbot's knowledge documents?
  - id: updateKnowledgeDocumentConfig
    intent: Update scrape and sync settings for URL documents
    question: How do I change how often URL knowledge documents are scraped?
  phrasing_ops: 14
  slug: sitegpt-ai-knowledge-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Knowledge Sources API from sitegpt-ai — 9 operation(s) for knowledge sources.
  name: sitegpt-ai Knowledge Sources API
  phrasing_intents:
  - id: listKnowledgeSources
    intent: List a chatbot's knowledge data sources
    question: Which external data sources feed my chatbot's knowledge?
  - id: createKnowledgeSource
    intent: Connect an external data source to a chatbot
    question: How do I connect a Notion or GitHub knowledge source to my chatbot?
  - id: getKnowledgeSource
    intent: Get one knowledge source connection
    question: What are the details of a single knowledge source connection?
  - id: updateKnowledgeSource
    intent: Rename or change a knowledge source connection
    question: Can I rename a knowledge source connection or change its redirect URL?
  - id: revokeKnowledgeSource
    intent: Revoke a knowledge source connection
    question: How do I disconnect a knowledge source from my chatbot?
  - id: authorizeKnowledgeSource
    intent: Generate a fresh OAuth URL for a knowledge source
    question: How do I get a new authorization URL for a knowledge source I already connected?
  - id: listKnowledgeSourceDocuments
    intent: List documents picked by a knowledge source
    question: Which documents has my knowledge source connected so far?
  - id: ingestKnowledgeSource
    intent: Queue ingestion for a knowledge source
    question: How do I start ingesting documents from a knowledge source?
  phrasing_ops: 12
  slug: sitegpt-ai-knowledge-sources-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Knowledge Sync Jobs API from sitegpt-ai — 2 operation(s) for knowledge sync jobs.
  name: sitegpt-ai Knowledge Sync Jobs API
  phrasing_intents:
  - id: listKnowledgeSyncJobs
    intent: List a chatbot's knowledge sync jobs
    question: Which recurring knowledge sync jobs are running on my chatbot?
  - id: getKnowledgeSyncJob
    intent: Get a chatbot's knowledge sync job
    question: What frequency and history does one of my chatbot's sync jobs have?
  - id: updateKnowledgeSyncJob
    intent: Change a chatbot's sync frequency
    question: Can I change how often a chatbot's knowledge sync runs?
  - id: deleteKnowledgeSyncJob
    intent: Delete a chatbot's knowledge sync job
    question: How do I stop a chatbot's recurring knowledge sync without deleting its documents?
  phrasing_ops: 4
  slug: sitegpt-ai-knowledge-sync-jobs-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Leads API from sitegpt-ai — 3 operation(s) for leads.
  name: sitegpt-ai Leads API
  phrasing_intents:
  - id: listLeads
    intent: List leads for a chatbot
    question: Which leads has my chatbot collected?
  - id: getLead
    intent: Get one lead
    question: What details are on a specific lead?
  - id: updateLead
    intent: Update a lead
    question: Can I mark a lead as important or archive it?
  - id: deleteLead
    intent: Delete a lead
    question: How do I delete a lead from a chatbot?
  - id: runLeadAction
    intent: Run a bulk action on leads
    question: Can I mark several leads as important or delete them at once?
  phrasing_ops: 5
  slug: sitegpt-ai-leads-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Members API from sitegpt-ai — 4 operation(s) for members.
  name: sitegpt-ai Members API
  phrasing_intents:
  - id: listMembers
    intent: List a chatbot's members and invites
    question: Who are the members of my chatbot?
  - id: inviteMember
    intent: Invite a member to a chatbot
    question: How do I add a teammate to my chatbot?
  - id: removeMember
    intent: Remove a member from a chatbot
    question: How do I remove a teammate from my chatbot?
  - id: listMemberInvites
    intent: List pending chatbot member invites
    question: Which member invites are still pending?
  - id: cancelMemberInvite
    intent: Cancel a pending chatbot member invite
    question: How do I withdraw an invite I sent to a teammate?
  phrasing_ops: 5
  slug: sitegpt-ai-members-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Messages API from sitegpt-ai — 3 operation(s) for messages.
  name: sitegpt-ai Messages API
  phrasing_intents:
  - id: sendMessageToNewConversation
    intent: Start a new chat conversation
    question: How do I start a new conversation with a visitor?
  - id: listConversationMessages
    intent: List a chat conversation's messages
    question: What messages have been exchanged in a conversation?
  - id: sendConversationMessage
    intent: Send a message to an existing conversation
    question: How do I reply to a visitor in an existing chat thread?
  - id: updateConversationMessage
    intent: React to or edit a conversation message
    question: How do I react to a message a visitor sent?
  phrasing_ops: 4
  slug: sitegpt-ai-messages-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Onboarding API from sitegpt-ai — 3 operation(s) for onboarding.
  name: sitegpt-ai Onboarding API
  phrasing_intents:
  - id: startOnboardingWorkspace
    intent: Start an agent onboarding workspace
    question: How do I get a temporary chatbot on my public website for onboarding?
  - id: getOnboardingWorkspace
    intent: Check an onboarding workspace status
    question: Is my onboarding workspace ready yet?
  - id: deleteOnboardingWorkspace
    intent: Delete an unclaimed onboarding workspace
    question: Can I delete a chatbot I never claimed?
  - id: claimOnboardingWorkspace
    intent: Claim an onboarding workspace
    question: How do I buy a chatbot from an onboarding workspace?
  phrasing_ops: 4
  slug: sitegpt-ai-onboarding-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Personas API from sitegpt-ai — 3 operation(s) for personas.
  name: sitegpt-ai Personas API
  phrasing_intents:
  - id: listPersonas
    intent: List a chatbot's personas
    question: Which personas are defined for my chatbot?
  - id: createPersona
    intent: Create a chatbot persona
    question: How do I add a new persona to a chatbot?
  - id: getPersona
    intent: Get one chatbot persona
    question: What instructions does a specific persona contain?
  - id: updatePersona
    intent: Update a chatbot persona
    question: Can I change the instructions of an existing persona?
  - id: deletePersona
    intent: Delete a chatbot persona
    question: How do I remove a persona from a chatbot?
  - id: usePersona
    intent: Make a persona active for a chatbot
    question: How do I switch which persona a chatbot uses?
  phrasing_ops: 6
  slug: sitegpt-ai-personas-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Settings API from sitegpt-ai — 2 operation(s) for settings.
  name: sitegpt-ai Settings API
  phrasing_intents:
  - id: getSettings
    intent: Get a chatbot's safe settings
    question: What safe settings does a chatbot have?
  - id: updateSettings
    intent: Update a chatbot's safe settings
    question: How do I change a chatbot's safe settings?
  - id: getSettingsSection
    intent: Get one chatbot settings section
    question: What are the values of one settings section?
  - id: updateSettingsSection
    intent: Update one chatbot settings section
    question: How do I change just one settings section?
  phrasing_ops: 4
  slug: sitegpt-ai-settings-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Tags API from sitegpt-ai — 2 operation(s) for tags.
  name: sitegpt-ai Tags API
  phrasing_intents:
  - id: listTags
    intent: List a chatbot's conversation tags
    question: Which tags are attached to my chatbot's conversations?
  - id: createTag
    intent: Create a conversation tag
    question: How do I add a new tag to organize my chatbot conversations?
  - id: getTag
    intent: Get one conversation tag
    question: What title does a specific tag on my chatbot have?
  - id: updateTag
    intent: Rename a conversation tag
    question: Can I rename an existing tag on my chatbot?
  - id: deleteTag
    intent: Delete a conversation tag
    question: How do I remove a tag from my chatbot conversations?
  phrasing_ops: 5
  slug: sitegpt-ai-tags-api
- baseURL: https://sitegpt.ai
  baseurl_source: declared
  description: The Tokens API from sitegpt-ai — 3 operation(s) for tokens.
  name: sitegpt-ai Tokens API
  phrasing_intents:
  - id: listTokens
    intent: List my API tokens
    question: Which API tokens have I created?
  - id: createToken
    intent: Create an API token
    question: How do I generate a new API token for my chatbots?
  - id: revokeToken
    intent: Revoke an API token
    question: How do I revoke an API token I no longer need?
  - id: rotateToken
    intent: Rotate an API token
    question: How do I rotate a token and get a fresh plaintext value?
  phrasing_ops: 4
  slug: sitegpt-ai-tokens-api
- baseURL: https://sitegpt.ai/api
  baseurl_source: declared
  description: APIs to manage whitelabel users. APIs include `Create Whitelabel User` and `Update Whitelabel User Quota`.
  name: sitegpt-ai Whitelabel API
  phrasing_intents:
  - id: get-whitelabel-brands
    intent: List whitelabel brands
    question: Which whitelabel brands have I set up?
  - id: get-whitelabel-brand
    intent: Get a whitelabel brand
    question: What are the details of one whitelabel brand?
  - id: add-whitelabel-user
    intent: Add a user to a whitelabel brand
    question: How do I add a new user to my whitelabel brand?
  - id: update-whitelabel-user
    intent: Update a whitelabel user
    question: How do I change a whitelabel user's chatbot or link quota?
  - id: fetch-whitelabel-user
    intent: Get a whitelabel user
    question: What are the quotas and features of a whitelabel user?
  - id: generate-api-key-for-whitelabel-user
    intent: Generate an API key for a whitelabel user
    question: How do I generate a new API key for a whitelabel user?
  phrasing_ops: 6
  slug: sitegpt-ai-whitelabel-api
artifact_total: 92
common:
- group: other
  href: https://artifacts.apis.io/sitegpt-ai/capabilities/sitegpt-ai-capability-edges.yml
  title: sitegpt-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/sitegpt-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sitegpt-ai/mcp/sitegpt-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/sitegpt-ai-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sitegpt-ai/agentic-access/sitegpt-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sitegpt-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sitegpt-ai/plans/sitegpt-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitegpt-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sitegpt-ai/rules/sitegpt-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sitegpt-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sitegpt-ai/json-ld/sitegpt-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sitegpt-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sitegpt-ai/vocabulary/sitegpt-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sitegpt-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sitegpt-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sitegpt-ai/data-model/sitegpt-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sitegpt-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/sitegpt-ai/cli/sitegpt-ai-cli.yml
  title: ''
  type: CLI
  url: cli/sitegpt-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/sitegpt-ai/changelog/sitegpt-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sitegpt-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/sitegpt-ai/conventions/sitegpt-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sitegpt-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sitegpt.ai/
- group: auth
  href: https://artifacts.apis.io/sitegpt-ai/authentication/sitegpt-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sitegpt-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sitegpt-ai/scopes/sitegpt-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sitegpt-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/sitegpt-ai/errors/sitegpt-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sitegpt-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sitegpt-ai/conformance/sitegpt-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sitegpt-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sitegpt-ai/llms/sitegpt-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitegpt-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sitegpt-ai/a2a/sitegpt-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sitegpt-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sitegpt-ai/well-known/sitegpt-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitegpt-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitegpt-ai/hosts/sitegpt-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitegpt-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitegpt-ai/vendors/sitegpt-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sitegpt-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/sitegpt-ai/packages/sitegpt-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/sitegpt-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/sitegpt-ai/packages/sitegpt-ai-packages.yml
  title: ''
  type: Packages
  url: packages/sitegpt-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://sitegpt.ai/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://sitegpt.ai/docs/changelog/overview
- group: auth
  href: https://artifacts.apis.io/sitegpt-ai/security/sitegpt-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sitegpt-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sitegpt-ai/security/sitegpt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitegpt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitegpt.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://sitegpt.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://sitegpt.ai/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://sitegpt.ai/docs/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://sitegpt.ai/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://sitegpt.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sitegpt
- group: commercial
  title: ''
  type: Pricing
  url: https://sitegpt.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://sitegpt.ai/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitegpt.ai/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitegpt.ai/legal/privacy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/sitegpt/
- group: commercial
  href: https://artifacts.apis.io/sitegpt-ai/terms/sitegpt-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sitegpt-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sitegpt-ai/privacy/sitegpt-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sitegpt-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sitegpt-ai/compliance/sitegpt-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sitegpt-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/sitegpt-ai/eligibility/sitegpt-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sitegpt-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sitegpt-ai/ai-preferences/sitegpt-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sitegpt-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sitegpt-ai/data-license/sitegpt-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sitegpt-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sitegpt/agent-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sitegpt.ai/.well-known/agent-skills/index.json
created: '2026-10-30'
description: SiteGPT is an AI-powered customer support chatbot platform founded in 2023. It enables businesses to turn website content, help docs, and files into a personalized chatbot that answers visitor questions instantly. The service offers customizable plans, automatic content syncing, and integrates with popular channels, helping reduce support workload and improve user experience.
finops:
- has_sources: true
  method: derived
  name: sitegpt-ai Finops
  primary_unit: ''
  service_category: ''
  slug: sitegpt-ai-finops
  template: true
image: https://b-cdn.sitegpt.ai/images/og-image-new.jpg
json_schemas:
- name: AccountQuotas
  property_count: 10
  slug: sitegpt-ai-account-quotas
- name: AccountUser
  property_count: 11
  slug: sitegpt-ai-account-user
- name: AgentResponseMeta
  property_count: 3
  slug: sitegpt-ai-agent-response-meta
- name: ApiToken
  property_count: 15
  slug: sitegpt-ai-api-token
- name: ApiTokenWithSecret
  property_count: 16
  slug: sitegpt-ai-api-token-with-secret
- name: BillingSubscription
  property_count: 16
  slug: sitegpt-ai-billing-subscription
- name: Chat-From
  property_count: 0
  slug: sitegpt-ai-chat-from
- name: Chat-Mode
  property_count: 0
  slug: sitegpt-ai-chat-mode
- name: Chat-Question-Answer
  property_count: 2
  slug: sitegpt-ai-chat-question-answer
- name: Chatbot-Creativity
  property_count: 0
  slug: sitegpt-ai-chatbot-creativity
- name: Chatbot-Icon-Position
  property_count: 0
  slug: sitegpt-ai-chatbot-icon-position
- name: Chatbot-Icon-Size
  property_count: 0
  slug: sitegpt-ai-chatbot-icon-size
- name: Chatbot-Localization-ChatAccount
  property_count: 23
  slug: sitegpt-ai-chatbot-localization-chat-account
- name: Chatbot-Localization-ChatHome
  property_count: 4
  slug: sitegpt-ai-chatbot-localization-chat-home
- name: Chatbot-Localization-ChatMessage
  property_count: 8
  slug: sitegpt-ai-chatbot-localization-chat-message
- name: Chatbot-Localization-ChatMessages
  property_count: 7
  slug: sitegpt-ai-chatbot-localization-chat-messages
- name: ChatbotPersona
  property_count: 4
  slug: sitegpt-ai-chatbot-persona
- name: ChatbotPrompt
  property_count: 5
  slug: sitegpt-ai-chatbot-prompt
- name: Chatbot
  property_count: 10
  slug: sitegpt-ai-chatbot
- name: CollectUserDetails
  property_count: 0
  slug: sitegpt-ai-collect-user-details
- name: Conversation
  property_count: 29
  slug: sitegpt-ai-conversation
- name: CustomResponse
  property_count: 15
  slug: sitegpt-ai-custom-response
- name: FollowUpPrompt
  property_count: 5
  slug: sitegpt-ai-follow-up-prompt
- name: GenericObject
  property_count: 0
  slug: sitegpt-ai-generic-object
- name: IngestJob
  property_count: 11
  slug: sitegpt-ai-ingest-job
- name: Instruction
  property_count: 9
  slug: sitegpt-ai-instruction
- name: Invoice
  property_count: 20
  slug: sitegpt-ai-invoice
- name: KnowledgeDocument
  property_count: 18
  slug: sitegpt-ai-knowledge-document
- name: KnowledgeSourceDocument
  property_count: 15
  slug: sitegpt-ai-knowledge-source-document
- name: KnowledgeSource
  property_count: 13
  slug: sitegpt-ai-knowledge-source
- name: Lead
  property_count: 12
  slug: sitegpt-ai-lead
- name: MemberInvite
  property_count: 7
  slug: sitegpt-ai-member-invite
- name: Member
  property_count: 7
  slug: sitegpt-ai-member
- name: Message-Reaction
  property_count: 0
  slug: sitegpt-ai-message-reaction
- name: Message
  property_count: 13
  slug: sitegpt-ai-message
- name: Message-Type
  property_count: 0
  slug: sitegpt-ai-message-type
- name: Pagination
  property_count: 3
  slug: sitegpt-ai-pagination
- name: Persona
  property_count: 8
  slug: sitegpt-ai-persona
- name: PromptButton
  property_count: 10
  slug: sitegpt-ai-prompt-button
- name: QuickPrompt
  property_count: 4
  slug: sitegpt-ai-quick-prompt
- name: ScrapeOptions
  property_count: 4
  slug: sitegpt-ai-scrape-options
- name: SyncFrequency
  property_count: 0
  slug: sitegpt-ai-sync-frequency
- name: System-Message-Type
  property_count: 0
  slug: sitegpt-ai-system-message-type
- name: Tag
  property_count: 3
  slug: sitegpt-ai-tag
- name: Thin-Thread
  property_count: 15
  slug: sitegpt-ai-thin-thread
- name: Thread
  property_count: 13
  slug: sitegpt-ai-thread
- name: Whitelabel-Brand
  property_count: 17
  slug: sitegpt-ai-whitelabel-brand
- name: Whitelabel-User
  property_count: 14
  slug: sitegpt-ai-whitelabel-user
jsonld:
- class_count: 65
  name: Sitegpt Ai Context
  property_count: 310
  slug: sitegpt-ai-context
layout: provider
modified: '2026-10-30'
name: sitegpt-ai
nav: Providers
network: true
overview: 'sitegpt-ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Account API, Billing API, Chatbot API, and 30 more. Tagged areas include Company, Artificial Intelligence, Customer Service, Chatbots, and Software-as-a-Service.


  The sitegpt-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  sitegpt-ai''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 41 more developer resources.'
plans:
- name: sitegpt-ai Plans Pricing
  plan_count: 4
  slug: sitegpt-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: sitegpt-ai Rate Limits
  slug: sitegpt-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: sitegpt-ai API Rules
  rule_count: 17
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 2
  slug: sitegpt-ai-rules
scopes:
- name: sitegpt-ai Scopes
  scope_count: 37
  slug: sitegpt-ai-scopes
  summary_line: 37 scopes
score:
  band: exemplar
  composite: 71.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 17.9
      score: 38.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.11
  coverage:
    artifact_dirs: 47
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 76.9
    developer_ergonomics: 71.4
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sitegpt-ai/sitegpt-ai-2026-11-03T143243.png
security:
- kind: authentication
  name: sitegpt-ai Authentication
  slug: sitegpt-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: sitegpt-ai Domain Security
  slug: sitegpt-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: sitegpt-ai Trust Center
  slug: sitegpt-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 1
skills:
- name: create-chatbot
  slug: sitegpt-ai-create-chatbot
  url: https://artifacts.apis.io/sitegpt-ai/skills/sitegpt-ai-create-chatbot.md
slug: sitegpt-ai
tags:
- Company
- Artificial Intelligence
- Customer Service
- Chatbots
- Software-as-a-Service
- Automation
website: https://sitegpt.ai/
---
