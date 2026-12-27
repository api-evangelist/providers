---
access_model:
  confidence: high
  label: Enterprise · Contact sales
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 0
  name: Synthflow Agentic Access
  operation_count: 100
  slug: synthflow-agentic-access
  summary_line: 100 operations · 62 acting
api_count: 1
apis:
- description: 'The Synthflow Platform API provides REST endpoints to manage assistants, phone numbers, calls, knowledge bases, and custom actions for no-code voice AI agents. Authentication is via bearer tokens and '
  name: Synthflow Platform API
  slug: platform-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The chat API from Synthflow — 4 operation(s) for chat.
  name: Synthflow Chat API
  phrasing_intents:
  - id: create-chat
    intent: Start a chat with an agent
    question: How do I start a new chat with a specific agent?
  - id: get-chat
    intent: Get a chat session
    question: How do I see the details of a chat I already started?
  - id: delete-chat
    intent: Delete a chat session
    question: How do I delete a chat session I no longer need?
  - id: list-chats
    intent: List my chat sessions
    question: Which chats have I started with a particular agent?
  - id: send-chat-message
    intent: Send a message to an agent in a chat
    question: How do I send a message to an agent inside an existing chat?
  - id: create-outbound-chat
    intent: Start an outbound WhatsApp or SMS chat
    question: How do I start a WhatsApp conversation with a customer from an agent?
  phrasing_ops: 6
  slug: synthflow-chat-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The contacts API from Synthflow — 2 operation(s) for contacts.
  name: Synthflow Contacts API
  phrasing_intents:
  - id: list-contacts
    intent: List contacts
    question: How do I find a contact by phone number?
  - id: create-a-contact
    intent: Create a contact
    question: How do I add a new contact with a phone number?
  - id: getAContact
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: deleteAContact
    intent: Delete a contact
    question: How do I remove a contact from my list?
  - id: update-a-contact
    intent: Update a contact
    question: How do I change a contact's phone number?
  phrasing_ops: 5
  slug: synthflow-contacts-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The mcp API from Synthflow — 3 operation(s) for mcp.
  name: Synthflow MCP API
  phrasing_intents:
  - id: GetWorkspaceMCPConfig
    intent: Get a workspace's MCP server config
    question: What MCP servers are configured for my workspace?
  - id: SetWorkspaceMCPConfig
    intent: Add or update MCP servers in a workspace
    question: How do I add MCP servers to a workspace without touching the others?
  - id: UpdateWorkspaceMCPConfig
    intent: Replace a workspace's MCP config
    question: How do I overwrite the MCP server configuration for a workspace?
  - id: DeleteWorkspaceMCPConfig
    intent: Delete a workspace's MCP config
    question: How do I remove the MCP configuration and its secrets from Vault?
  - id: DiscoverMCPTools
    intent: Discover MCP tools across servers
    question: Which MCP tools are available across all my configured servers?
  - id: InvokeMCPTool
    intent: Invoke an MCP tool on its server
    question: How do I call an MCP tool synchronously on its server?
  phrasing_ops: 6
  slug: synthflow-mcp-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Memory Stores API from Synthflow — 1 operation(s) for memory stores.
  name: Synthflow Memory Stores API
  phrasing_intents:
  - id: list-memory-stores
    intent: List memory stores
    question: Which memory stores have I created?
  - id: create-a-memory-store
    intent: Create a memory store
    question: How do I create a memory store to hold a contact's details?
  - id: updateAMemoryStore
    intent: Update a memory store
    question: Can I rename an existing memory store?
  - id: deleteAMemoryStore
    intent: Delete a memory store
    question: How do I delete a memory store?
  - id: getAMemoryStore
    intent: Get a memory store
    question: What title and description does a memory store have?
  - id: attachAMemoryStoreToAnAgent
    intent: Attach a memory store to an agent
    question: How do I give an agent access to a memory store?
  - id: detachAMemoryStoreFromAnAgent
    intent: Detach a memory store from an agent
    question: How do I stop an agent from using a memory store?
  - id: getDataForASpecificMemoryStoreAndContact
    intent: Get a contact's memory data in a store
    question: What does a contact's memory data look like in a memory store?
  phrasing_ops: 10
  slug: synthflow-memory-stores-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Actions API from Synthflow — 5 operation(s) for actions.
  name: Synthflow Actions API
  phrasing_intents:
  - id: list-actions
    intent: List my agent actions
    question: Which actions are available to my agents?
  - id: create-action
    intent: Create an agent action
    question: How do I add a new action to an agent?
  - id: initialize-action
    intent: Initialize a custom action
    question: How do I initialize a custom action before using it?
  - id: update-action
    intent: Update an action
    question: How do I change an existing action?
  - id: delete-action
    intent: Delete an action
    question: How do I remove an action?
  - id: get-action
    intent: Get an action's metadata
    question: What metadata is stored for an action?
  - id: attach-action
    intent: Attach actions to an agent
    question: How do I attach actions to an agent?
  - id: detach-action
    intent: Detach actions from an agent
    question: How do I detach actions from an agent?
  phrasing_ops: 8
  slug: synthflow-actions-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Analytics API from Synthflow — 1 operation(s) for analytics.
  name: Synthflow Analytics API
  phrasing_intents:
  - id: analyticsExport
    intent: Export agent analytics data
    question: How do I pull agent call analytics into my BI dashboard?
  phrasing_ops: 1
  slug: synthflow-analytics-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Assistants API from Synthflow — 5 operation(s) for assistants.
  name: Synthflow Assistants API
  phrasing_intents:
  - id: create-assistant
    intent: Create an agent
    question: How do I build an agent that answers inbound calls?
  - id: update-assistant
    intent: Update an agent
    question: How do I change an agent's phone number or name?
  - id: delete-assistant
    intent: Delete an agent
    question: How do I delete an agent?
  - id: get-assistant
    intent: Get an agent
    question: What phone number and webhook does an agent have?
  - id: list-assistant
    intent: List agents
    question: Which agents do I have in my account?
  - id: attach-phone-numbers-to-assistant
    intent: Attach outbound phone numbers to an agent
    question: How do I give an outbound agent several phone numbers?
  - id: detach-phone-number-from-assistant
    intent: Detach an outbound phone number from an agent
    question: How do I remove one phone number from an outbound agent?
  phrasing_ops: 7
  slug: synthflow-assistants-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Calls API from Synthflow — 4 operation(s) for calls.
  name: Synthflow Calls API
  phrasing_intents:
  - id: voice-call
    intent: Make an outbound phone call
    question: How do I make a real-time phone call through my AI agent?
  - id: list-calls
    intent: List outbound calls
    question: Which outbound calls did my AI agent make?
  - id: start-ws-media-call
    intent: Start a WebSocket media test call
    question: How do I test outbound audio streaming over WebSocket?
  - id: get-ws-media-base-url
    intent: Get the WebSocket media base URL
    question: What WebSocket base URL do I need to connect to before starting a media test call?
  - id: get-phone-call
    intent: Get a phone call's transcript
    question: How do I read the transcript of an outbound phone call?
  phrasing_ops: 5
  slug: synthflow-calls-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Knowledge Base API from Synthflow — 6 operation(s) for knowledge base.
  name: Synthflow Knowledge Base API
  phrasing_intents:
  - id: list-knowledge-bases
    intent: List knowledge bases
    question: Which knowledge bases exist in my workspace?
  - id: create-knowledge-base
    intent: Create a knowledge base
    question: How do I create a new knowledge base?
  - id: get-knowledge-base
    intent: Get a knowledge base
    question: What name and use condition does a knowledge base have?
  - id: update-knowledge-base
    intent: Update a knowledge base
    question: How do I rename an existing knowledge base?
  - id: delete-knowledge-base
    intent: Delete a knowledge base
    question: How do I delete a knowledge base?
  - id: attach-knowledge-base
    intent: Attach a knowledge base to an agent
    question: How do I attach a knowledge base to an agent?
  - id: detach-knowledge-base
    intent: Detach a knowledge base from an agent
    question: How do I detach a knowledge base from an agent?
  - id: listKnowledgeBaseSources
    intent: List sources of a knowledge base
    question: Which sources are in a knowledge base?
  phrasing_ops: 11
  slug: synthflow-knowledge-base-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Phonebooks API from Synthflow — 4 operation(s) for phonebooks.
  name: Synthflow Phonebooks API
  phrasing_intents:
  - id: createAPhoneBook
    intent: Create a phone book
    question: How do I create a new phone book?
  - id: listPhoneBooks
    intent: List phone books
    question: Which phone books exist in my workspace?
  - id: deleteAPhoneBook
    intent: Delete a phone book
    question: How do I delete a phone book?
  - id: createAPhoneBookEntry
    intent: Add a phone number to a phone book
    question: How do I add a phone number to a phone book?
  - id: deleteAPhoneBookEntry
    intent: Remove a phone number from a phone book
    question: How do I remove a phone number from a phone book?
  phrasing_ops: 5
  slug: synthflow-phonebooks-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Simulation Cases API from Synthflow — 4 operation(s) for simulation cases.
  name: Synthflow Simulation Cases API
  phrasing_intents:
  - id: create-simulation-case
    intent: Create a simulation case
    question: How do I create a new simulation case for an agent?
  - id: list-simulation-cases
    intent: List simulation cases
    question: Which simulation cases exist in my workspace?
  - id: get-simulation-case
    intent: Get a simulation case
    question: What prompt and success criteria does a simulation case have?
  - id: update-simulation-case
    intent: Update a simulation case
    question: Can I change the prompt of an existing simulation case?
  - id: delete-simulation-case
    intent: Delete a simulation case
    question: How do I delete a simulation case I no longer need?
  - id: generate-simulation-cases
    intent: Generate test cases for an agent
    question: Can I generate test cases for an agent from a custom prompt?
  - id: list-simulation-cases-by-agent
    intent: List simulation cases for an agent
    question: Which simulation cases were created for a particular agent?
  phrasing_ops: 7
  slug: synthflow-simulation-cases-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Simulation Scenarios API from Synthflow — 2 operation(s) for simulation scenarios.
  name: Synthflow Simulation Scenarios API
  phrasing_intents:
  - id: create-simulation-scenario
    intent: Create a simulation scenario
    question: How do I save a test coverage scenario for later?
  - id: list-simulation-scenarios
    intent: List simulation scenarios
    question: Which test coverage scenarios have I saved?
  - id: get-simulation-scenario
    intent: Get a simulation scenario
    question: What does a specific simulation scenario verify?
  - id: update-simulation-scenario
    intent: Update a simulation scenario
    question: Can I rename an existing simulation scenario?
  - id: delete-simulation-scenario
    intent: Delete a simulation scenario
    question: How do I delete a test coverage scenario?
  phrasing_ops: 5
  slug: synthflow-simulation-scenarios-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Simulation Suites API from Synthflow — 3 operation(s) for simulation suites.
  name: Synthflow Simulation Suites API
  phrasing_intents:
  - id: create-simulation-suite
    intent: Create a simulation suite for an agent
    question: How do I create a simulation suite for a specific agent model?
  - id: list-simulation-suites
    intent: List simulation suites
    question: Which simulation suites have been created for my agent models?
  - id: get-simulation-suite
    intent: Get a simulation suite
    question: What test cases are in a particular simulation suite?
  - id: update-simulation-suite
    intent: Rename or reassign a simulation suite
    question: Can I rename an existing simulation suite?
  - id: delete-simulation-suite
    intent: Delete a simulation suite
    question: How do I delete a simulation suite I no longer need?
  - id: execute-simulation-suite
    intent: Run a simulation suite
    question: How do I run all test cases in a simulation suite?
  phrasing_ops: 6
  slug: synthflow-simulation-suites-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Simulations API from Synthflow — 4 operation(s) for simulations.
  name: Synthflow Simulations API
  phrasing_intents:
  - id: start-simulation
    intent: Start a simulation
    question: How do I start a simulation with a case and target agent?
  - id: list-simulations
    intent: List simulations
    question: Which simulations have I run?
  - id: list-simulation-sessions
    intent: List simulation sessions
    question: What simulation sessions have been run?
  - id: get-simulation-session
    intent: Get a simulation session
    question: What happened in a particular simulation session?
  - id: get-simulation
    intent: Get a simulation
    question: How do I look up a simulation by its ID?
  phrasing_ops: 5
  slug: synthflow-simulations-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Subaccounts API from Synthflow — 3 operation(s) for subaccounts.
  name: Synthflow Subaccounts API
  phrasing_intents:
  - id: create-subaccount
    intent: Create a subaccount
    question: How do I create a subaccount under my main account?
  - id: update-subaccount
    intent: Update a subaccount
    question: How do I change the concurrency limit on an existing subaccount?
  - id: delete-subaccount
    intent: Delete a subaccount
    question: How do I delete a subaccount?
  - id: get-subaccount
    intent: Get a subaccount's details
    question: What are the details of a subaccount I created?
  - id: list-subaccounts
    intent: List subaccounts
    question: Which subaccounts exist under my main account?
  phrasing_ops: 5
  slug: synthflow-subaccounts-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Voices API from Synthflow — 1 operation(s) for voices.
  name: Synthflow Voices API
  phrasing_intents:
  - id: get-voices
    intent: List voices assigned to a workspace
    question: Which voices are assigned to my workspace?
  phrasing_ops: 1
  slug: synthflow-voices-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Phone Numbers API from Synthflow — 3 operation(s) for phone numbers.
  name: Synthflow Phone Numbers API
  phrasing_intents:
  - id: get-numbers
    intent: List phone numbers in a workspace
    question: Which phone numbers are assigned to my workspace?
  - id: get-phone-number
    intent: Get a phone number's details
    question: What SIP settings are configured on a specific phone number?
  - id: update-phone-number
    intent: Update a phone number's SIP settings
    question: Can I change the SIP termination URI of a phone number?
  - id: delete-phone-number
    intent: Delete a phone number from a workspace
    question: How do I remove a phone number from my workspace?
  - id: create-custom-number
    intent: Import a phone number for direct SIP dialing
    question: How do I import a phone number that doesn't offer elastic SIP trunking?
  phrasing_ops: 5
  slug: synthflow-phone-numbers-api
- baseURL: https://api.synthflow.ai
  baseurl_source: declared
  description: The Webhook Logs API from Synthflow — 2 operation(s) for webhook logs.
  name: Synthflow Webhook Logs API
  phrasing_intents:
  - id: ListWebhookLogs
    intent: List webhook delivery logs
    question: Which webhook deliveries failed in my workspace?
  - id: GetWebhookLogDetail
    intent: Get a webhook delivery log
    question: What happened when a particular webhook was delivered?
  phrasing_ops: 2
  slug: synthflow-webhook-logs-api
artifact_total: 46
asyncapis:
- description: ''
  name: Synthflow Webhooks
  slug: synthflow-webhooks
collections:
- collection_type: open
  name: Platform  API
  slug: open-synthflow-default-api
- collection_type: open
  name: Platform subpackage_chat API
  slug: open-synthflow-subpackage-chat-api
- collection_type: open
  name: Platform subpackage_contacts API
  slug: open-synthflow-subpackage-contacts-api
- collection_type: open
  name: Platform subpackage_mcp API
  slug: open-synthflow-subpackage-mcp-api
- collection_type: open
  name: Platform subpackage_memoryStores API
  slug: open-synthflow-subpackage-memorystores-api
- collection_type: open
  name: Platform subpackage_phoneNumbers API
  slug: open-synthflow-subpackage-phonenumbers-api
- collection_type: open
  name: Platform subpackage_webhookLogs API
  slug: open-synthflow-subpackage-webhooklogs-api
- collection_type: open
  name: Platform API
  slug: open-synthflow
common:
- group: commercial
  href: https://artifacts.apis.io/synthflow/finops/synthflow-finops.yml
  title: ''
  type: FinOps
  url: finops/synthflow-finops.yml
- group: other
  href: https://artifacts.apis.io/synthflow/capabilities/synthflow-capability-edges.yml
  title: Synthflow Business Capability Map
  type: CapabilityMap
  url: capabilities/synthflow-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/synthflow/agentic-access/synthflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synthflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/synthflow/security/synthflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synthflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/synthflow/authentication/synthflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synthflow-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://synthflow.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.synthflow.ai
- group: company
  title: ''
  type: Blog
  url: https://synthflow.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://synthflow.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synthflow.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synthflow.ai/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/synthflowai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synthflowai
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.synthflow.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/synthflow/llms/synthflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synthflow-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.synthflow.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.synthflow.ai/api-reference/platform-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.synthflow.ai/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SynthFlowAI
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.synthflow.ai/roadmap
- group: operate
  title: ''
  type: Support
  url: mailto:support@synthflow.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.synthflow.ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.synthflow.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://security.synthflow.ai/
- group: auth
  href: https://artifacts.apis.io/synthflow/security/synthflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/synthflow-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/synthflow/mcp/synthflow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/synthflow-mcp.yml
- group: build
  href: https://artifacts.apis.io/synthflow/mcp/synthflow-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/synthflow-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/synthflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/synthflow/well-known/synthflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synthflow-well-known.yml
- group: build
  href: https://artifacts.apis.io/synthflow/packages/synthflow-packages.yml
  title: ''
  type: Packages
  url: packages/synthflow-packages.yml
- group: design
  href: https://artifacts.apis.io/synthflow/asyncapi/synthflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/synthflow-webhooks.yml
- group: design
  href: https://artifacts.apis.io/synthflow/errors/synthflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/synthflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/synthflow/conventions/synthflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synthflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/synthflow/lifecycle/synthflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synthflow-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/synthflow/changelog/synthflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/synthflow-changelog.yml
- group: design
  href: https://artifacts.apis.io/synthflow/conformance/synthflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synthflow-conformance.yml
- group: auth
  href: https://artifacts.apis.io/synthflow/scopes/synthflow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/synthflow-scopes.yml
- group: start
  href: https://artifacts.apis.io/synthflow/sandbox/synthflow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/synthflow-sandbox.yml
- group: design
  href: https://artifacts.apis.io/synthflow/data-model/synthflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synthflow-data-model.yml
- group: design
  href: https://artifacts.apis.io/synthflow/components/synthflow-components.yml
  title: ''
  type: Components
  url: components/synthflow-components.yml
- group: other
  href: https://artifacts.apis.io/synthflow/overlays/synthflow-default-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/synthflow-default-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/synthflow/plans/synthflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synthflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/synthflow/rate-limits/synthflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synthflow-rate-limits.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/synthflowai/synthflow-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/synthflowai/AnthropicPlugin
created: '2026-05-23'
description: Synthflow is an enterprise-ready no-code Voice AI platform for automating phone conversations at scale. The product combines a visual agent designer with in-house telephony, sub-100ms latency, and a 99.99% uptime guarantee, so businesses can build, deploy, and operate voice agents without third-party carriers. Synthflow exposes a REST Platform API for assistants, calls, phone numbers, knowledge bases, and custom actions, with bearer token authentication. The platform claims more than 200 integrations including HubSpot, Salesforce, Cal.com, Zapier, and CCaaS systems, plus custom webhook actions. Compliance covers SOC 2, HIPAA, PCI DSS, and GDPR with end-to-end encryption and audit logging.
finops:
- has_sources: true
  method: derived
  name: Synthflow Finops
  primary_unit: subscription
  service_category: ''
  slug: synthflow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synthflow.png
layout: provider
mcp_servers:
- description: ''
  name: Synthflow MCP Server
  slug: mcp
modified: '2026-08-13'
name: Synthflow
nav: Providers
network: true
overview: 'Synthflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Chat API, Contacts API, MCP API, and 16 more. Tagged areas include Voice, Voice Agents, No-Code, Telephony, and Phone.


  The Synthflow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Synthflow''s developer surface includes authentication, documentation, engineering blog, pricing, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: Synthflow Plans Pricing
  plan_count: 1
  slug: synthflow-plans-pricing
- name: Synthflow Price Estimates
  plan_count: 0
  slug: synthflow-price-estimates
random_paper: 6
rate_limits:
- limit_count: 2
  name: Synthflow Rate Limits
  slug: synthflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Synthflow API Rules
  rule_count: 48
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 9
  slug: synthflow-rules
scopes:
- name: Synthflow Scopes
  scope_count: 4
  slug: synthflow-scopes
  summary_line: 4 scopes · authorizationCode/deviceCode/refreshToken
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 17.9
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.99
  coverage:
    artifact_dirs: 38
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 65.0
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/synthflow/synthflow-2026-06-20T194834.png
security:
- kind: authentication
  name: Synthflow Authentication
  slug: synthflow-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Synthflow Domain Security
  slug: synthflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Synthflow Trust Center
  slug: synthflow-trust-center
  summary_line: ISO 27001:2022, SOC 2, GDPR, HIPAA, PCI DSS v4.0.1
skill_count: 7
skills:
- name: create-assistant
  slug: synthflow-create-assistant
  url: https://artifacts.apis.io/synthflow/skills/synthflow-create-assistant.md
- name: create-call
  slug: synthflow-create-call
  url: https://artifacts.apis.io/synthflow/skills/synthflow-create-call.md
- name: create-eval
  slug: synthflow-create-eval
  url: https://artifacts.apis.io/synthflow/skills/synthflow-create-eval.md
- name: create-simulation
  slug: synthflow-create-simulation
  url: https://artifacts.apis.io/synthflow/skills/synthflow-create-simulation.md
- name: manage-actions
  slug: synthflow-manage-actions
  url: https://artifacts.apis.io/synthflow/skills/synthflow-manage-actions.md
- name: setup-api-key
  slug: synthflow-setup-api-key
  url: https://artifacts.apis.io/synthflow/skills/synthflow-setup-api-key.md
- name: synthflow-voice-ai
  slug: synthflow-voice-ai
  url: https://artifacts.apis.io/synthflow/skills/synthflow-voice-ai.md
slug: synthflow
tags:
- Voice
- Voice Agents
- No-Code
- Telephony
- Phone
- Outbound
- Inbound
- CRM
- Webhook
- Custom Actions
- HIPAA
- SOC 2
- MCP
- Agent Skills
- Conversational AI
- SIP
- Simulation
- Knowledge Base
- Voice AI
website: https://synthflow.ai
---
