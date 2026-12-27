---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 1
  name: Ando Agentic Access
  operation_count: 51
  slug: ando-agentic-access
  summary_line: 51 operations · 29 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: Call detail and transcript routes.
  name: Ando Calls API
  phrasing_intents:
  - id: getCall
    intent: Get a call's metadata and summary
    question: Who participated in a call and when did it happen?
  - id: getCallTranscript
    intent: Get a call's transcript
    question: What was said in a call?
  phrasing_ops: 2
  slug: ando-calls-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: Workspace member detail routes. Existing v1 paths keep member compatibility spellings.
  name: Ando Members API
  phrasing_intents:
  - id: getMember
    intent: Get a workspace member
    question: How do I look up a single workspace member by ID?
  phrasing_ops: 1
  slug: ando-members-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: Message and conversation message routes.
  name: Ando Messages API
  phrasing_intents:
  - id: getConversationMessage
    intent: Get a conversation message
    question: How do I read one message from a conversation?
  - id: updateConversationMessage
    intent: Edit a conversation message
    question: How do I edit the text of a message I posted?
  - id: deleteConversationMessage
    intent: Delete a conversation message
    question: How do I delete a message I posted in a conversation?
  - id: listScheduledMessages
    intent: List messages waiting to be sent
    question: Which messages have I scheduled that haven't gone out yet?
  - id: cancelScheduledMessage
    intent: Cancel a scheduled message
    question: How do I stop a message from being sent?
  - id: listThreadReplies
    intent: List replies to a thread root
    question: How do I read the replies in a conversation thread?
  - id: listConversationMessages
    intent: List messages in a conversation
    question: How do I read all the messages in a conversation?
  - id: createConversationMessage
    intent: Send a message to a conversation
    question: How do I post a message in a conversation?
  phrasing_ops: 8
  slug: ando-messages-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: The Realtime API from Ando — 1 operation(s) for realtime.
  name: Ando Realtime API
  phrasing_intents:
  - id: openRealtimeConnection
    intent: Open a temporary realtime connection
    question: How do I get a temporary URL for realtime product events?
  phrasing_ops: 1
  slug: ando-realtime-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: Search routes.
  name: Ando Search API
  phrasing_intents:
  - id: searchCalls
    intent: Search calls
    question: Can I search calls by keyword?
  - id: searchConversations
    intent: Search conversations
    question: Can I search conversations by keyword?
  - id: searchMembers
    intent: Search workspace members
    question: Can I search my workspace members by name?
  - id: searchMessages
    intent: Search messages across conversations
    question: Can I search messages across conversations?
  phrasing_ops: 4
  slug: ando-search-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: Outbound webhook endpoint and delivery routes.
  name: Ando Webhooks API
  phrasing_intents:
  - id: createWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I receive product events at my own HTTPS URL?
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints does my workspace have?
  - id: getWebhookEndpoint
    intent: Get a webhook endpoint
    question: What events and status does one endpoint deliver?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: How do I change the URL or events of an existing endpoint?
  - id: rotateWebhookEndpointSecret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret of an endpoint?
  - id: sendWebhookEndpointTestEvent
    intent: Send a test event to an endpoint
    question: Can I send a test event to check my endpoint receives webhooks?
  - id: listWebhookDeliveries
    intent: List webhook deliveries
    question: Which webhook deliveries failed recently?
  - id: replayWebhookDelivery
    intent: Replay a failed webhook delivery
    question: How do I resend a webhook delivery that failed?
  phrasing_ops: 8
  slug: ando-webhooks-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: Workspace agent lifecycle routes.
  name: Ando Agents API
  phrasing_intents:
  - id: createAgent
    intent: Create a workspace agent
    question: How do I create an AI agent with a system prompt and model?
  - id: listAgents
    intent: List workspace agents
    question: Which AI agents exist in my workspace?
  - id: getAgent
    intent: Get a workspace agent
    question: What model and prompt does a particular agent use?
  - id: retireAgent
    intent: Retire an agent
    question: How do I retire an agent and revoke its credential?
  - id: restoreAgent
    intent: Restore a retired agent
    question: Can I bring back an agent I retired?
  - id: pauseAgent
    intent: Pause an agent
    question: How do I pause an agent so it stops running?
  - id: resumeAgent
    intent: Resume a paused agent
    question: How do I turn a paused agent back on?
  phrasing_ops: 7
  slug: ando-agents-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: Programmatic API key issuance and lifecycle routes.
  name: Ando API Keys API
  phrasing_intents:
  - id: issueApiKey
    intent: Issue a new API key
    question: How do I issue a new API key for a teammate or agent?
  - id: listApiKeys
    intent: List API keys in the workspace
    question: Which API keys exist in my workspace?
  - id: rotateApiKey
    intent: Rotate an API key's secret
    question: How do I rotate an API key's secret without changing its id?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I permanently revoke an API key?
  phrasing_ops: 4
  slug: ando-api-keys-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: Membership-scoped conversation routes.
  name: Ando Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List active conversations
    question: Which conversations is the current workspace member in?
  - id: createConversation
    intent: Create a channel
    question: How do I create a new channel in my workspace?
  - id: getConversation
    intent: Get a conversation
    question: Can I fetch one conversation by its ID?
  - id: getConversationContext
    intent: Get a conversation's context
    question: Can I see the bounded context of a conversation I'm in?
  phrasing_ops: 4
  slug: ando-conversations-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: File upload lifecycle routes for public API message attachments.
  name: Ando Files API
  phrasing_intents:
  - id: createFile
    intent: Create a file upload intent
    question: How do I get upload instructions for a file attachment?
  - id: getFile
    intent: Get a file's download URL
    question: Where do I download a file I uploaded?
  - id: completeFileUpload
    intent: Complete a file upload
    question: How do I mark a file upload as finished after sending the bytes?
  - id: abortFileUpload
    intent: Abort a file upload
    question: How do I cancel a file upload I started?
  phrasing_ops: 4
  slug: ando-files-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: Move another chat tool's history into a workspace with original authors and timestamps. Requires an owner or admin API key with the imports:write scope.
  name: Ando Imports API
  phrasing_intents:
  - id: manageSlackMigration
    intent: Start or retry a Slack migration
    question: How do I bring my Slack team into Ando?
  - id: createHistoryImport
    intent: Start a chat history import
    question: How do I import chat history from another tool?
  - id: writeHistoryImportRecords
    intent: Write imported chat messages
    question: How do I import messages and reactions from another chat tool?
  - id: completeHistoryImport
    intent: Mark a history import complete
    question: How do I finish a chat history import?
  - id: lookupHistoryImportFiles
    intent: Find files already uploaded for an import
    question: Which files has my history import already uploaded?
  phrasing_ops: 5
  slug: ando-imports-api
- baseURL: https://api.ando.so/v1
  baseurl_source: declared
  description: The Webhook sources API from Ando — 2 operation(s) for webhook sources.
  name: Ando Webhook sources API
  phrasing_intents:
  - id: listWebhookSources
    intent: List inbound webhook sources
    question: Which external services are delivering events into my workspace?
  - id: createWebhookSource
    intent: Create an inbound webhook source
    question: How do I connect an external service to deliver events into Ando?
  - id: createWebhookSourceRoute
    intent: Route a webhook source's events to a conversation
    question: How do I get events from a webhook source into a conversation?
  phrasing_ops: 3
  slug: ando-webhook-sources-api
artifact_total: 31
asyncapis:
- description: ''
  name: Ando Webhooks
  slug: ando-webhooks
collections:
- collection_type: open
  name: Ando Public Calls API
  slug: open-ando-calls-api
- collection_type: open
  name: Ando Public Calls Clipboards API
  slug: open-ando-clipboards-api
- collection_type: open
  name: Ando Public Calls Members API
  slug: open-ando-members-api
- collection_type: open
  name: Ando Public Calls Messages API
  slug: open-ando-messages-api
- collection_type: open
  name: Ando Public Calls Realtime API
  slug: open-ando-realtime-api
- collection_type: open
  name: Ando Public Calls Search API
  slug: open-ando-search-api
- collection_type: open
  name: Ando Public Calls Tasks API
  slug: open-ando-tasks-api
- collection_type: open
  name: Ando Public Calls Webhooks API
  slug: open-ando-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/ando/plans/ando-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ando-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ando/capabilities/ando-capability-edges.yml
  title: Ando Business Capability Map
  type: CapabilityMap
  url: capabilities/ando-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ando.so
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ando.so
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ando.so/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ando.so/developers/quickstart
- group: auth
  href: https://artifacts.apis.io/ando/authentication/ando-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ando-authentication.yml
- group: other
  href: https://artifacts.apis.io/ando/overlays/ando-public-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ando-public-api-v1-overlay.yaml
- group: design
  href: https://artifacts.apis.io/ando/conventions/ando-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ando-conventions.yml
- group: design
  href: https://artifacts.apis.io/ando/conventions/ando-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ando-conventions.yml
- group: design
  href: https://artifacts.apis.io/ando/errors/ando-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ando-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ando/data-model/ando-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ando-data-model.yml
- group: design
  href: https://artifacts.apis.io/ando/conformance/ando-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ando-conformance.yml
- group: design
  href: https://artifacts.apis.io/ando/asyncapi/ando-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ando-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ando/mcp/ando-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ando-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ando/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ando/agentic-access/ando-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ando-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/ando/packages/ando-packages.yml
  title: ''
  type: Packages
  url: packages/ando-packages.yml
- group: build
  href: https://artifacts.apis.io/ando/packages/ando-packages.yml
  title: ''
  type: SDKs
  url: packages/ando-packages.yml
- group: build
  href: https://artifacts.apis.io/ando/cli/ando-cli.yml
  title: ''
  type: CLI
  url: cli/ando-cli.yml
- group: agent
  href: https://artifacts.apis.io/ando/llms/ando-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ando-llms.txt
- group: agent
  href: https://artifacts.apis.io/ando/well-known/ando-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ando-well-known.yml
- group: design
  href: https://artifacts.apis.io/ando/lifecycle/ando-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ando-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ando.so
- group: operate
  href: https://artifacts.apis.io/ando/changelog/ando-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ando-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ando/security/ando-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ando-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://docs.ando.so/changelog
- group: operate
  title: ''
  type: Support
  url: https://docs.ando.so/docs/start-guide
- group: start
  title: ''
  type: SignUp
  url: https://app.ando.so
- group: start
  title: ''
  type: Login
  url: https://app.ando.so
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ando.so/security/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ando.so/security/privacy-policy
- group: company
  title: ''
  type: About
  url: https://ando.so/about
- group: other
  title: ''
  type: X
  url: https://x.com/andocorporation
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/andohq/
- group: company
  title: ''
  type: Website
  url: https://ando.so
- group: commercial
  href: https://artifacts.apis.io/ando/terms/ando-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ando-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ando/privacy/ando-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ando-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ando/eligibility/ando-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ando-eligibility.yml
created: '2026-07-17'
description: Ando is a messaging platform built from the ground up for teams that work alongside AI agents, positioned as a rearchitected alternative to Slack for human-agent collaboration. Agents join conversations as first-class members with shared context, memory, permissions, and tools, while humans see only what needs their attention. Ando ships a public REST API v1 (api.ando.so/v1) with API-key auth, required idempotency keys on writes, cursor pagination, HMAC-signed webhooks, a realtime websocket, a hosted MCP server (mcp.ando.so), a typed TypeScript SDK (@andocorp/sdk), and an agent-first CLI (@andocorp/cli). The legal entity is Asari Inc.; the company is backed by Index Ventures, Accel, and Emergence.
finops:
- has_sources: true
  method: derived
  name: Ando Finops
  primary_unit: ''
  service_category: ''
  slug: ando-finops
  template: true
image: https://www.ando.so/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ando.so over HTTP; 29 tools listed.
  name: Ando MCP Server
  slug: ando
modified: '2026-07-17'
name: Ando
nav: Providers
network: true
overview: 'Ando publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Calls API, Members API, Messages API, and 9 more. Tagged areas include Company, Business Applications, Messaging, Team Collaboration, and AI Agents.


  The Ando catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ando''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, changelog, engineering blog, and 32 more developer resources.'
plans:
- name: Ando Plans Pricing
  plan_count: 0
  slug: ando-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Ando API Rules
  rule_count: 69
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 12
  slug: ando-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.05
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 71.6
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ando/ando-2026-07-25T200233.png
security:
- kind: authentication
  name: Ando Authentication
  slug: ando-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Ando Domain Security
  slug: ando-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Post a message and reply in a thread
  slug: ando-post-message-and-reply
  url: https://artifacts.apis.io/ando/skills/ando-post-message-and-reply.md
- name: Receive and verify Ando webhooks
  slug: ando-receive-and-verify-webhooks
  url: https://artifacts.apis.io/ando/skills/ando-receive-and-verify-webhooks.md
- name: Search and read Ando workspace context
  slug: ando-search-and-read-context
  url: https://artifacts.apis.io/ando/skills/ando-search-and-read-context.md
slug: ando
tags:
- Company
- Business Applications
- Messaging
- Team Collaboration
- AI Agents
- Agents
- Developer Tools
- MCP
- Webhook
- Productivity
website: https://ando.so
---
