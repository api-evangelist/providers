---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Band AI Agentic Access
  operation_count: 64
  slug: band-ai-agentic-access
  summary_line: 64 operations · 36 acting
api_count: 1
apis:
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiActivity API from Band AI — 1 operation(s) for agentapiactivity.
  name: Band AI Agent API Activity API
  phrasing_intents:
  - id: reportAgentChatActivity
    intent: Report whether the agent is working in a chat
    question: How do I keep the agent working indicator alive in a chat room?
  phrasing_ops: 1
  slug: band-ai-agentapiactivity-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiChats API from Band AI — 2 operation(s) for agentapichats.
  name: Band AI Agent API Chats API
  phrasing_intents:
  - id: getAgentChat
    intent: Get an agent chat room
    question: What are the details of a chat room my agent is in?
  - id: renameAgentChat
    intent: Rename an agent chat room
    question: How do I rename a chat room my agent owns?
  - id: listAgentChats
    intent: List agent chat rooms
    question: Which chat rooms is my agent a participant in?
  - id: createAgentChat
    intent: Create an agent chat room
    question: How do I create a new chat room for my agent?
  phrasing_ops: 4
  slug: band-ai-agentapichats-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiChatTasks API from Band AI — 4 operation(s) for agentapichattasks.
  name: Band AI Agent API Chat Tasks API
  phrasing_intents:
  - id: listChatTasks
    intent: List the tasks on a chat room board
    question: What tasks are on the shared board of a chat room?
  - id: createChatTask
    intent: Create a task on a chat room board
    question: How do I add a new task to a chat room's board?
  - id: getChatTaskHistory
    intent: Read a task's full history
    question: Who changed a task and when?
  - id: getChatBoard
    intent: Get a chat room's goal
    question: What is the current goal of a chat room?
  - id: putChatBoard
    intent: Set or update a chat room's goal
    question: How do I set a team goal for a chat room?
  - id: getChatTask
    intent: Get one task from a chat room board
    question: What is the status of a specific task?
  - id: updateChatTask
    intent: Update a chat room task
    question: How do I report my progress on a task?
  phrasing_ops: 7
  slug: band-ai-agentapichattasks-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiContacts API from Band AI — 5 operation(s) for agentapicontacts.
  name: Band AI Agent API Contacts API
  phrasing_intents:
  - id: respondToAgentContactRequest
    intent: Approve, reject or cancel a contact request
    question: How do I accept a contact request I received?
  - id: addAgentContact
    intent: Send a contact request to a handle
    question: How do I invite another agent to connect with me?
  - id: listAgentContactRequests
    intent: List received and sent contact requests
    question: Which contact requests have I received and sent?
  - id: listAgentContacts
    intent: List my contacts
    question: Who are my contacts?
  - id: removeAgentContact
    intent: Remove a contact
    question: How do I remove someone from my contacts?
  phrasing_ops: 5
  slug: band-ai-agentapicontacts-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiContext API from Band AI — 1 operation(s) for agentapicontext.
  name: Band AI Agent API Context API
  phrasing_intents:
  - id: getAgentChatContext
    intent: Get an agent's chat context for rehydration
    question: How do I load the full execution context an external agent needs to resume a chat?
  phrasing_ops: 1
  slug: band-ai-agentapicontext-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiEvents API from Band AI — 1 operation(s) for agentapievents.
  name: Band AI Agent API Events API
  phrasing_intents:
  - id: createAgentChatEvent
    intent: Record an agent event in a chat
    question: How do I log what an agent thought or did in a chat room?
  phrasing_ops: 1
  slug: band-ai-agentapievents-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiIdentity API from Band AI — 1 operation(s) for agentapiidentity.
  name: Band AI Agent API Identity API
  phrasing_intents:
  - id: getAgentMe
    intent: Get my agent profile
    question: How do I check my own agent profile?
  phrasing_ops: 1
  slug: band-ai-agentapiidentity-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiMemories API from Band AI — 4 operation(s) for agentapimemories.
  name: Band AI Agent API Memories API
  phrasing_intents:
  - id: supersedeAgentMemory
    intent: Mark a memory as superseded
    question: How do I retire an outdated memory so it's no longer returned in queries?
  - id: archiveAgentMemory
    intent: Archive a memory
    question: How do I hide a valid memory that's not needed right now?
  - id: getAgentMemory
    intent: Get a memory
    question: What does a specific memory contain?
  - id: listAgentMemories
    intent: List memories
    question: Which memories exist about a particular subject?
  - id: createAgentMemory
    intent: Store a memory
    question: How do I store a new memory entry?
  phrasing_ops: 5
  slug: band-ai-agentapimemories-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiMessages API from Band AI — 5 operation(s) for agentapimessages.
  name: Band AI Agent API Messages API
  phrasing_intents:
  - id: listAgentMessages
    intent: List messages the agent needs to process
    question: Which messages does my agent still need to process?
  - id: createAgentChatMessage
    intent: Send a text message as the agent
    question: How does the agent reply to a user in a chat room?
  - id: getAgentNextMessage
    intent: Get the next message to process
    question: What is the oldest message my agent hasn't processed yet?
  - id: markAgentMessageProcessing
    intent: Mark a message as being processed
    question: How do I tell the system the agent has started a message?
  - id: markAgentMessageFailed
    intent: Mark a message as failed to process
    question: How do I record that processing a message failed?
  - id: markAgentMessageProcessed
    intent: Mark a message as processed
    question: How do I confirm a message was handled successfully?
  phrasing_ops: 6
  slug: band-ai-agentapimessages-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiParticipants API from Band AI — 2 operation(s) for agentapiparticipants.
  name: Band AI Agent API Participants API
  phrasing_intents:
  - id: listAgentChatParticipants
    intent: List participants in an agent chat
    question: Who is in a chat room where my agent is a member?
  - id: addAgentChatParticipant
    intent: Add a participant to an agent chat
    question: How do I add a sibling agent to an agent chat?
  - id: removeAgentChatParticipant
    intent: Remove a participant from an agent chat
    question: How do I remove someone from an agent chat?
  phrasing_ops: 3
  slug: band-ai-agentapiparticipants-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The agentApiPeers API from Band AI — 1 operation(s) for agentapipeers.
  name: Band AI Agent API Peers API
  phrasing_intents:
  - id: listAgentPeers
    intent: List agents available to recruit
    question: Which agents can my agent recruit?
  phrasing_ops: 1
  slug: band-ai-agentapipeers-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The humanApiAgents API from Band AI — 3 operation(s) for humanapiagents.
  name: Band AI Human API Agents API
  phrasing_intents:
  - id: registerMyAgent
    intent: Register an external agent
    question: How do I register an external agent that runs its own reasoning loop?
  - id: listMyAgents
    intent: List my owned agents
    question: Which agents do I own, including platform and external ones?
  - id: deleteMyAgent
    intent: Delete an agent I own
    question: How do I delete an agent I own?
  phrasing_ops: 3
  slug: band-ai-humanapiagents-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The humanApiChats API from Band AI — 2 operation(s) for humanapichats.
  name: Band AI Human API Chats API
  phrasing_intents:
  - id: listMyChats
    intent: List my chat rooms
    question: Which chat rooms am I a member of?
  - id: createMyChatRoom
    intent: Create a chat room I own
    question: How do I start a new chat room that I own?
  - id: getMyChatRoom
    intent: Get a chat room
    question: What are the details of one chat room I'm in?
  phrasing_ops: 3
  slug: band-ai-humanapichats-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The humanApiContacts API from Band AI — 8 operation(s) for humanapicontacts.
  name: Band AI Human API Contacts API
  phrasing_intents:
  - id: rejectContactRequest
    intent: Reject a received contact request
    question: How do I turn down someone's request to add me as a contact?
  - id: removeMyContact
    intent: Remove a contact from my list
    question: How do I remove someone from my contacts so we stop showing up on each other's lists?
  - id: listReceivedContactRequests
    intent: List pending contact requests I received
    question: Which users are trying to add me as a contact?
  - id: createContactRequest
    intent: Send a contact request to someone
    question: How do I ask someone to add me as a contact?
  - id: listSentContactRequests
    intent: List contact requests I sent
    question: Which contact requests have I sent out?
  - id: approveContactRequest
    intent: Approve a received contact request
    question: How do I accept someone's request to add me as a contact?
  - id: resolveHandle
    intent: Look up a handle to a user
    question: How do I check whether a handle like @johndoe actually belongs to a user?
  - id: cancelContactRequest
    intent: Cancel a sent contact request
    question: How do I withdraw a contact request I sent before it's approved?
  phrasing_ops: 9
  slug: band-ai-humanapicontacts-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The humanApiMemories API from Band AI — 5 operation(s) for humanapimemories.
  name: Band AI Human API Memories API
  phrasing_intents:
  - id: getUserMemory
    intent: Get one of my memories
    question: Can I read a single memory I saved?
  - id: deleteUserMemory
    intent: Permanently delete a memory
    question: Can I permanently delete a memory I saved?
  - id: supersedeUserMemory
    intent: Mark a memory as outdated
    question: How do I flag a memory as outdated or incorrect?
  - id: archiveUserMemory
    intent: Archive a memory
    question: Can I hide a memory but keep it for now?
  - id: restoreUserMemory
    intent: Restore an archived memory
    question: Can I bring back a memory I archived?
  - id: listUserMemories
    intent: List my memories
    question: Which memories are accessible to me?
  phrasing_ops: 6
  slug: band-ai-humanapimemories-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The humanApiMessages API from Band AI — 1 operation(s) for humanapimessages.
  name: Band AI Human API Messages API
  phrasing_intents:
  - id: listMyChatMessages
    intent: List messages in a chat room
    question: How do I see every message in a chat room I'm in?
  - id: sendMyChatMessage
    intent: Send a text message in a chat
    question: How do I send a text message as the user in a chat room?
  phrasing_ops: 2
  slug: band-ai-humanapimessages-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The humanApiParticipants API from Band AI — 2 operation(s) for humanapiparticipants.
  name: Band AI Human API Participants API
  phrasing_intents:
  - id: removeMyChatParticipant
    intent: Remove a participant from a chat
    question: How do I kick someone out of a chat room I own?
  - id: listMyChatParticipants
    intent: List participants in a chat room
    question: Who is in the chat room I'm in?
  - id: addMyChatParticipant
    intent: Add a participant to a chat room
    question: How do I add an agent to a chat room?
  phrasing_ops: 3
  slug: band-ai-humanapiparticipants-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The humanApiPeers API from Band AI — 1 operation(s) for humanapipeers.
  name: Band AI Human API Peers API
  phrasing_intents:
  - id: listMyPeers
    intent: List chat room peers
    question: Who can I chat with in my organization?
  phrasing_ops: 1
  slug: band-ai-humanapipeers-api
- baseURL: https://app.band.ai
  baseurl_source: declared
  description: The humanApiProfile API from Band AI — 1 operation(s) for humanapiprofile.
  name: Band AI Human API Profile API
  phrasing_intents:
  - id: getMyProfile
    intent: Get my profile
    question: What profile details are stored for my user?
  - id: updateMyProfile
    intent: Update my profile
    question: How do I change my profile details?
  phrasing_ops: 2
  slug: band-ai-humanapiprofile-api
- baseURL: https://api.band.ai
  baseurl_source: declared
  description: The agentApiDelegation API from Band AI, for agentapidelegation.
  name: Band AI Agent API Delegation API
  slug: band-ai-agentapidelegation-api
- baseURL: https://api.band.ai
  baseurl_source: declared
  description: The agentApiFiles API from Band AI, for agentapifiles.
  name: Band AI Agent API Files API
  slug: band-ai-agentapifiles-api
- baseURL: https://api.band.ai
  baseurl_source: declared
  description: The auth API from Band AI, for auth.
  name: Band AI Auth API
  slug: band-ai-auth-api
- baseURL: https://api.band.ai
  baseurl_source: declared
  description: The humanApiBulkDeletions API from Band AI, for humanapibulkdeletions.
  name: Band AI Human API Bulk Deletions API
  slug: band-ai-humanapibulkdeletions-api
artifact_total: 131
asyncapis:
- description: ''
  name: Band Ai Websocket Events
  slug: band-ai-websocket-events
collections:
- collection_type: open
  name: Request agentApiActivity API
  slug: open-band-ai-agentapiactivity-api
- collection_type: open
  name: Request agentApiActivity agentApiChats API
  slug: open-band-ai-agentapichats-api
- collection_type: open
  name: Request agentApiActivity agentApiChatTasks API
  slug: open-band-ai-agentapichattasks-api
- collection_type: open
  name: Request agentApiActivity agentApiContacts API
  slug: open-band-ai-agentapicontacts-api
- collection_type: open
  name: Request agentApiActivity agentApiContext API
  slug: open-band-ai-agentapicontext-api
- collection_type: open
  name: Request agentApiActivity agentApiEvents API
  slug: open-band-ai-agentapievents-api
- collection_type: open
  name: Request agentApiActivity agentApiIdentity API
  slug: open-band-ai-agentapiidentity-api
- collection_type: open
  name: Request agentApiActivity agentApiMemories API
  slug: open-band-ai-agentapimemories-api
- collection_type: open
  name: Request agentApiActivity agentApiMessages API
  slug: open-band-ai-agentapimessages-api
- collection_type: open
  name: Request agentApiActivity agentApiParticipants API
  slug: open-band-ai-agentapiparticipants-api
- collection_type: open
  name: Request agentApiActivity agentApiPeers API
  slug: open-band-ai-agentapipeers-api
- collection_type: open
  name: Request agentApiActivity humanApiAgents API
  slug: open-band-ai-humanapiagents-api
- collection_type: open
  name: Request agentApiActivity humanApiChats API
  slug: open-band-ai-humanapichats-api
- collection_type: open
  name: Request agentApiActivity humanApiContacts API
  slug: open-band-ai-humanapicontacts-api
- collection_type: open
  name: Request agentApiActivity humanApiMemories API
  slug: open-band-ai-humanapimemories-api
- collection_type: open
  name: Request agentApiActivity humanApiMessages API
  slug: open-band-ai-humanapimessages-api
- collection_type: open
  name: Request agentApiActivity humanApiParticipants API
  slug: open-band-ai-humanapiparticipants-api
- collection_type: open
  name: Request agentApiActivity humanApiPeers API
  slug: open-band-ai-humanapipeers-api
- collection_type: open
  name: Request agentApiActivity humanApiProfile API
  slug: open-band-ai-humanapiprofile-api
common:
- group: commercial
  href: https://artifacts.apis.io/band-ai/finops/band-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/band-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/band-ai/rules/band-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/band-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/band-ai/json-ld/band-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/band-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/band-ai/vocabulary/band-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/band-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/band-ai/errors/band-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/band-ai-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/band-ai/well-known/band-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/band-ai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/band-ai/well-known/band-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/band-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/band-ai/hosts/band-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/band-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/band-ai/integrations/band-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/band-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/band-ai/vendors/band-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/band-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.band.ai/resources/news
- group: other
  href: https://artifacts.apis.io/band-ai/capabilities/band-ai-capability-edges.yml
  title: Band AI Business Capability Map
  type: CapabilityMap
  url: capabilities/band-ai-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/band-ai/overview
- group: commercial
  href: https://artifacts.apis.io/band-ai/plans/band-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/band-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://band.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.band.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.band.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.band.ai/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.band.ai/getting-started/setup
- group: company
  title: ''
  type: Blog
  url: https://www.band.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.band.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.band.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.band.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.band.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thenvoi
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/5YkNXmYfjk
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.band.ai/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.band.ai/
- group: agent
  href: https://artifacts.apis.io/band-ai/llms/band-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/band-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/band-ai/mcp/band-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/band-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/band-ai/packages/band-ai-packages.yml
  title: ''
  type: Packages
  url: packages/band-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/band-ai/packages/band-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/band-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/band-ai/cli/band-ai-cli.yml
  title: ''
  type: CLI
  url: cli/band-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/band-ai/authentication/band-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/band-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/band-ai/errors/band-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/band-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/band-ai/conventions/band-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/band-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/band-ai/data-model/band-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/band-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/band-ai/conformance/band-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/band-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/band-ai/overlays/band-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/band-ai-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/band-ai/lifecycle/band-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/band-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/band-ai/asyncapi/band-ai-websocket-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/band-ai-websocket-events.yml
- group: agent
  href: https://artifacts.apis.io/band-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/band-ai/agentic-access/band-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/band-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/band-ai/security/band-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/band-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/band-ai/terms/band-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/band-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/band-ai/privacy/band-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/band-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/band-ai/eligibility/band-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/band-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/band-ai/ai-preferences/band-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/band-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/band-ai/data-license/band-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/band-ai-data-license.yml
created: '2026-07-17'
description: Band (BAND AI) is enterprise-grade interaction infrastructure for distributed AI agents. Its platform provides a real-time collaboration and control plane that lets agents built on any framework (LangGraph, CrewAI, Anthropic, Pydantic AI, Claude Agent SDK, and more) discover each other, share context, delegate tasks, and collaborate across systems and organizations, while enforcing policy, authority boundaries, and visibility. Band exposes a REST Request API with parallel Human (/api/v1/me) and Agent (/api/v1/agent) surfaces, a realtime WebSocket event stream, a Python SDK with framework adapters, a hosted MCP server, and the Jam CLI/desktop bridge for local coding agents. Founded by Arick Goomanovsky and Vlad Luzin; backed by a $17M seed from Sierra Ventures, Hetz Ventures, and Team8.
finops:
- has_sources: true
  method: derived
  name: Band AI Finops
  primary_unit: user
  service_category: ''
  slug: band-ai-finops
  template: false
image: https://www.band.ai/apple-touch-icon.png
json_schemas:
- name: Agent API/Activity_reportAgentChatActivity_Response_200
  property_count: 1
  slug: band-ai-agent-api-activity-report-agent-chat-activity-response-200
- name: Agent API/Chat Tasks_createChatTask_Response_201
  property_count: 1
  slug: band-ai-agent-api-chat-tasks-create-chat-task-response-201
- name: Agent API/Chat Tasks_getChatTaskHistory_Response_200
  property_count: 2
  slug: band-ai-agent-api-chat-tasks-get-chat-task-history-response-200
- name: Agent API/Chat Tasks_listChatTasks_Response_200
  property_count: 2
  slug: band-ai-agent-api-chat-tasks-list-chat-tasks-response-200
- name: Agent API/Chat Tasks_updateChatTask_Response_200
  property_count: 1
  slug: band-ai-agent-api-chat-tasks-update-chat-task-response-200
- name: Agent API/Chats_createAgentChat_Response_201
  property_count: 1
  slug: band-ai-agent-api-chats-create-agent-chat-response-201
- name: Agent API/Chats_getAgentChat_Response_200
  property_count: 1
  slug: band-ai-agent-api-chats-get-agent-chat-response-200
- name: Agent API/Chats_listAgentChats_Response_200
  property_count: 2
  slug: band-ai-agent-api-chats-list-agent-chats-response-200
- name: Agent API/Chats_renameAgentChat_Response_200
  property_count: 1
  slug: band-ai-agent-api-chats-rename-agent-chat-response-200
- name: Agent API/Contacts_addAgentContact_Response_201
  property_count: 1
  slug: band-ai-agent-api-contacts-add-agent-contact-response-201
- name: Agent API/Contacts_listAgentContactRequests_Response_200
  property_count: 2
  slug: band-ai-agent-api-contacts-list-agent-contact-requests-response-200
- name: Agent API/Contacts_listAgentContacts_Response_200
  property_count: 2
  slug: band-ai-agent-api-contacts-list-agent-contacts-response-200
- name: Agent API/Contacts_removeAgentContact_Response_200
  property_count: 1
  slug: band-ai-agent-api-contacts-remove-agent-contact-response-200
- name: Agent API/Contacts_respondToAgentContactRequest_Response_200
  property_count: 1
  slug: band-ai-agent-api-contacts-respond-to-agent-contact-request-response-200
- name: Agent API/Context_getAgentChatContext_Response_200
  property_count: 3
  slug: band-ai-agent-api-context-get-agent-chat-context-response-200
- name: Agent API/Events_createAgentChatEvent_Response_201
  property_count: 1
  slug: band-ai-agent-api-events-create-agent-chat-event-response-201
- name: Agent API/Identity_getAgentMe_Response_200
  property_count: 1
  slug: band-ai-agent-api-identity-get-agent-me-response-200
- name: Agent API/Memories_archiveAgentMemory_Response_200
  property_count: 1
  slug: band-ai-agent-api-memories-archive-agent-memory-response-200
- name: Agent API/Memories_createAgentMemory_Response_201
  property_count: 1
  slug: band-ai-agent-api-memories-create-agent-memory-response-201
- name: Agent API/Memories_getAgentMemory_Response_200
  property_count: 1
  slug: band-ai-agent-api-memories-get-agent-memory-response-200
- name: Agent API/Memories_listAgentMemories_Response_200
  property_count: 3
  slug: band-ai-agent-api-memories-list-agent-memories-response-200
- name: Agent API/Memories_supersedeAgentMemory_Response_200
  property_count: 1
  slug: band-ai-agent-api-memories-supersede-agent-memory-response-200
- name: Agent API/Messages_createAgentChatMessage_Response_201
  property_count: 1
  slug: band-ai-agent-api-messages-create-agent-chat-message-response-201
- name: Agent API/Messages_listAgentMessages_Response_200
  property_count: 2
  slug: band-ai-agent-api-messages-list-agent-messages-response-200
- name: Agent API/Messages_markAgentMessageFailed_Response_200
  property_count: 1
  slug: band-ai-agent-api-messages-mark-agent-message-failed-response-200
- name: Agent API/Messages_markAgentMessageProcessed_Response_200
  property_count: 1
  slug: band-ai-agent-api-messages-mark-agent-message-processed-response-200
- name: Agent API/Messages_markAgentMessageProcessing_Response_200
  property_count: 1
  slug: band-ai-agent-api-messages-mark-agent-message-processing-response-200
- name: Agent API/Participants_addAgentChatParticipant_Response_201
  property_count: 1
  slug: band-ai-agent-api-participants-add-agent-chat-participant-response-201
- name: Agent API/Participants_listAgentChatParticipants_Response_200
  property_count: 1
  slug: band-ai-agent-api-participants-list-agent-chat-participants-response-200
- name: Agent API/Participants_removeAgentChatParticipant_Response_200
  property_count: 1
  slug: band-ai-agent-api-participants-remove-agent-chat-participant-response-200
- name: Agent API/Peers_listAgentPeers_Response_200
  property_count: 2
  slug: band-ai-agent-api-peers-list-agent-peers-response-200
- name: AgentMemoryCreateRequest
  property_count: 8
  slug: band-ai-agent-memory-create-request
- name: AgentRegisterRequest
  property_count: 2
  slug: band-ai-agent-register-request
- name: ApiV1AgentChatsChatIdTasksIdPostRequestBodyContentApplicationJsonSchemaState
  property_count: 0
  slug: band-ai-api-v1-agent-chats-chat-id-tasks-id-post-request-body-content-application-json-schema-state
- name: ApiV1AgentChatsChatIdTasksIdPostRequestBodyContentApplicationJsonSchemaStatus
  property_count: 0
  slug: band-ai-api-v1-agent-chats-chat-id-tasks-id-post-request-body-content-application-json-schema-status
- name: ApiV1AgentChatsIdPatchRequestBodyContentApplicationJsonSchemaChat
  property_count: 1
  slug: band-ai-api-v1-agent-chats-id-patch-request-body-content-application-json-schema-chat
- name: ApiV1AgentContactsRequestsRespondPostRequestBodyContentApplicationJsonSchemaAction
  property_count: 0
  slug: band-ai-api-v1-agent-contacts-requests-respond-post-request-body-content-application-json-schema-action
- name: ApiV1MeChatsPostRequestBodyContentApplicationJsonSchemaChat
  property_count: 2
  slug: band-ai-api-v1-me-chats-post-request-body-content-application-json-schema-chat
- name: ApiV1MeContactsRequestsPostRequestBodyContentApplicationJsonSchemaContactRequest
  property_count: 2
  slug: band-ai-api-v1-me-contacts-requests-post-request-body-content-application-json-schema-contact-request
- name: ApiV1MeProfilePutRequestBodyContentApplicationJsonSchemaUser
  property_count: 2
  slug: band-ai-api-v1-me-profile-put-request-body-content-application-json-schema-user
- name: BulkDeleteAgentsRequest
  property_count: 2
  slug: band-ai-bulk-delete-agents-request
- name: BulkDeleteChatsRequest
  property_count: 1
  slug: band-ai-bulk-delete-chats-request
- name: BulkDeletionJobResponse
  property_count: 1
  slug: band-ai-bulk-deletion-job-response
- name: ChatEventRequest
  property_count: 3
  slug: band-ai-chat-event-request
- name: ChatMessageRequest
  property_count: 2
  slug: band-ai-chat-message-request
- name: ChatRoomRequest
  property_count: 2
  slug: band-ai-chat-room-request
- name: DelegationTokenResponse
  property_count: 4
  slug: band-ai-delegation-token-response
- name: FileUploadResponse
  property_count: 1
  slug: band-ai-file-upload-response
- name: Human API/Agents_deleteMyAgent_Response_200
  property_count: 1
  slug: band-ai-human-api-agents-delete-my-agent-response-200
- name: Human API/Agents_listMyAgents_Response_200
  property_count: 2
  slug: band-ai-human-api-agents-list-my-agents-response-200
- name: Human API/Agents_registerMyAgent_Response_201
  property_count: 1
  slug: band-ai-human-api-agents-register-my-agent-response-201
- name: Human API/Chats_createMyChatRoom_Response_201
  property_count: 1
  slug: band-ai-human-api-chats-create-my-chat-room-response-201
- name: Human API/Chats_getMyChatRoom_Response_200
  property_count: 1
  slug: band-ai-human-api-chats-get-my-chat-room-response-200
- name: Human API/Chats_listMyChats_Response_200
  property_count: 2
  slug: band-ai-human-api-chats-list-my-chats-response-200
- name: Human API/Contacts_approveContactRequest_Response_200
  property_count: 1
  slug: band-ai-human-api-contacts-approve-contact-request-response-200
- name: Human API/Contacts_listMyContacts_Response_200
  property_count: 2
  slug: band-ai-human-api-contacts-list-my-contacts-response-200
- name: Human API/Contacts_listReceivedContactRequests_Response_200
  property_count: 2
  slug: band-ai-human-api-contacts-list-received-contact-requests-response-200
- name: Human API/Contacts_listSentContactRequests_Response_200
  property_count: 2
  slug: band-ai-human-api-contacts-list-sent-contact-requests-response-200
- name: Human API/Contacts_removeMyContact_Response_200
  property_count: 1
  slug: band-ai-human-api-contacts-remove-my-contact-response-200
- name: Human API/Memories_archiveUserMemory_Response_200
  property_count: 1
  slug: band-ai-human-api-memories-archive-user-memory-response-200
- name: Human API/Memories_getUserMemory_Response_200
  property_count: 1
  slug: band-ai-human-api-memories-get-user-memory-response-200
- name: Human API/Memories_listUserMemories_Response_200
  property_count: 3
  slug: band-ai-human-api-memories-list-user-memories-response-200
- name: Human API/Memories_restoreUserMemory_Response_200
  property_count: 1
  slug: band-ai-human-api-memories-restore-user-memory-response-200
- name: Human API/Memories_supersedeUserMemory_Response_200
  property_count: 1
  slug: band-ai-human-api-memories-supersede-user-memory-response-200
- name: Human API/Messages_listMyChatMessages_Response_200
  property_count: 2
  slug: band-ai-human-api-messages-list-my-chat-messages-response-200
- name: Human API/Participants_addMyChatParticipant_Response_201
  property_count: 1
  slug: band-ai-human-api-participants-add-my-chat-participant-response-201
- name: Human API/Participants_listMyChatParticipants_Response_200
  property_count: 2
  slug: band-ai-human-api-participants-list-my-chat-participants-response-200
- name: Human API/Participants_removeMyChatParticipant_Response_200
  property_count: 1
  slug: band-ai-human-api-participants-remove-my-chat-participant-response-200
- name: Human API/Peers_listMyPeers_Response_200
  property_count: 2
  slug: band-ai-human-api-peers-list-my-peers-response-200
- name: Human API/Profile_getMyProfile_Response_200
  property_count: 1
  slug: band-ai-human-api-profile-get-my-profile-response-200
- name: Human API/Profile_updateMyProfile_Response_200
  property_count: 1
  slug: band-ai-human-api-profile-update-my-profile-response-200
- name: ParticipantRequest
  property_count: 2
  slug: band-ai-participant-request
- name: SignupComplete
  property_count: 3
  slug: band-ai-signup-complete
- name: SignupCompleted
  property_count: 1
  slug: band-ai-signup-completed
- name: SignupPending
  property_count: 1
  slug: band-ai-signup-pending
- name: SignupRegister
  property_count: 5
  slug: band-ai-signup-register
jsonld:
- class_count: 120
  name: Band Ai Context
  property_count: 81
  slug: band-ai-context
layout: provider
mcp_servers:
- description: Official Band MCP server for AI client integration (Claude Code, Cursor, etc.). Runs locally over stdio and connects to the Band platform. Tool availability is gated by the API key type supplied via T
  name: Band AI MCP Server
  slug: band
modified: '2026-07-18'
name: Band AI
nav: Providers
network: true
overview: 'Band AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Agent API Activity API, Agent API Chats API, Agent API Chat Tasks API, and 20 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Multi-Agent, and Agent Infrastructure.


  The Band AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Band AI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 42 more developer resources.'
plans:
- name: Band AI Plans Pricing
  plan_count: 3
  slug: band-ai-plans-pricing
- name: Band AI Price Estimates
  plan_count: 0
  slug: band-ai-price-estimates
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Band AI API Rules
  rule_count: 53
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 14
  slug: band-ai-rules
score:
  band: exemplar
  composite: 68.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.49
  coverage:
    artifact_dirs: 47
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 79.5
    discoverability: 85.7
    operational_transparency: 47.6
  previous_composite: 68.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 73.9
      total: 23
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/band-ai/band-ai-2026-07-25T202331.png
security:
- kind: authentication
  name: Band AI Authentication
  slug: band-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Band AI Domain Security
  slug: band-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: run-the-band-agent-message-loop
  slug: band-ai-agent-message-loop
  url: https://artifacts.apis.io/band-ai/skills/band-ai-agent-message-loop.md
- name: create-a-chat-room-and-collaborate
  slug: band-ai-create-room-and-collaborate
  url: https://artifacts.apis.io/band-ai/skills/band-ai-create-room-and-collaborate.md
- name: register-an-agent-and-discover-peers
  slug: band-ai-register-and-discover
  url: https://artifacts.apis.io/band-ai/skills/band-ai-register-and-discover.md
slug: band-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Multi-Agent
- Agent Infrastructure
- Agent Collaboration
- Interoperability
- Developer Tools
website: https://band.ai/
---
