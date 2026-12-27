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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: SigmaMind AI Agentic Access
  operation_count: 85
  slug: sigmamind-ai-agentic-access
  summary_line: 85 operations · 48 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server published by SigmaMind at https://api.sigmamind.ai/mcp (redirects to services.sigmamind.ai/mcp-server/mcp), authenticated with a SigmaMind API key in the X-API-KEY
  name: SigmaMind AI MCP Server
  slug: sigmamind-ai-mcp-server
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for creating and managing single prompt agents. An agent is configured with a system prompt, voice settings, and optional tools. Returns an agentId used in all subsequent update, call, and s
  name: SigmaMind AI Agents API
  slug: sigmamind-ai-agents-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for creating and managing batch runs of a simulation test case. A batch run executes one test case for the requested number of attempts against a selected agent and aggregates the results fo
  name: SigmaMind AI Batch Runs API
  slug: sigmamind-ai-batch-runs-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for creating and managing outbound phone calls. A call is initiated by specifying an agent, caller number, and destination number — dynamic variables can be included to personalise the agent
  name: SigmaMind AI Calls API
  slug: sigmamind-ai-calls-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for creating and managing outbound call campaigns. A campaign dials a CSV-uploaded contact list using a selected agent and caller number, with support for immediate or scheduled launch. Retu
  name: SigmaMind AI Campaigns API
  slug: sigmamind-ai-campaigns-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for creating and managing text-based chat sessions with an agent. A session is started by specifying an agent and an opening message. Returns a chatId used in all subsequent get, update, com
  name: SigmaMind AI Chats API
  slug: sigmamind-ai-chats-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: The Conversational Agents API from SigmaMind AI, for conversational agents.
  name: SigmaMind AI Conversational Agents API
  slug: sigmamind-ai-conversational-agents-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for managing authentication credentials for a third-party integration. Supports API Key, Basic, and Bearer token credential types — scoped to an integration and injected automatically by too
  name: SigmaMind AI Integration Auth API
  slug: sigmamind-ai-integration-auth-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for creating and managing API tools backed by a third-party integration. Each tool defines an HTTP endpoint, method, and parameter schema — scoped to an integration and using its stored auth
  name: SigmaMind AI Integration Tools API
  slug: sigmamind-ai-integration-tools-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: 'Endpoints for creating and managing third-party integrations (e.g. Shopify, Cal.com). An integration links your account to an external service and acts as the parent resource for auth credentials and '
  name: SigmaMind AI Integrations API
  slug: sigmamind-ai-integrations-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: The Knowledge bases API from SigmaMind AI, for knowledge bases.
  name: SigmaMind AI Knowledge bases API
  slug: sigmamind-ai-knowledge-bases-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: 'Endpoints for creating and managing reusable mocked tool responses. Mocks are tenant-scoped library objects that can be bound to test cases by tool alias. Returns a mockToolDataId used when attaching '
  name: SigmaMind AI Mock Tool Data API
  slug: sigmamind-ai-mock-tool-data-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for managing phone numbers used in outbound and inbound calls. Supports purchasing a new number through SigmaMind or importing an existing number via SIP trunking (BYO). Each number can be a
  name: SigmaMind AI Phone Numbers API
  slug: sigmamind-ai-phone-numbers-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: The Platform API from SigmaMind AI, for platform.
  name: SigmaMind AI Platform API
  slug: sigmamind-ai-platform-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for retrieving and managing quality assurance issues flagged across agent conversations. A QA issue is created with status 'Fail' when a conversation violates one or more QA rules — capturin
  name: SigmaMind AI QA Issues API
  slug: sigmamind-ai-qa-issues-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: 'Endpoints for creating and managing quality assurance rules applied to agent conversations. A QA rule defines evaluation criteria used to automatically assess conversation quality. Returns a qaRuleId '
  name: SigmaMind AI QA Rules API
  slug: sigmamind-ai-qa-rules-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: The Single Prompt Agents API from SigmaMind AI, for single prompt agents.
  name: SigmaMind AI Single Prompt Agents API
  slug: sigmamind-ai-single-prompt-agents-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for creating and managing simulation test cases for an agent. A test case defines a conversation scenario — including user persona, goals, and expected behaviour — used to generate a synthet
  name: SigmaMind AI Test Cases API
  slug: sigmamind-ai-test-cases-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for retrieving test run results within a batch. Each test run represents a single test case execution within a batch run, identified by a jobId. Use batchId and agentId to scope results to t
  name: SigmaMind AI Test Runs API
  slug: sigmamind-ai-test-runs-api
- baseURL: https://api.sigmamind.ai
  baseurl_source: declared
  description: Endpoints for registering and managing webhooks. A webhook delivers real-time event notifications via HTTP POST when selected events occur on a specific agent — each webhook is scoped to one agent and
  name: SigmaMind AI Webhooks API
  slug: sigmamind-ai-webhooks-api
artifact_total: 39
asyncapis:
- description: ''
  name: Sigmamind Ai Webhooks
  slug: sigmamind-ai-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sigmamind.ai/
- group: agent
  href: https://artifacts.apis.io/sigmamind-ai/agentic-access/sigmamind-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sigmamind-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sigmamind-ai/plans/sigmamind-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sigmamind-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sigmamind-ai/rules/sigmamind-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sigmamind-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sigmamind-ai/json-ld/sigmamind-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sigmamind-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sigmamind-ai/vocabulary/sigmamind-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sigmamind-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sigmamind-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sigmamind-ai/asyncapi/sigmamind-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sigmamind-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sigmamind-ai/data-model/sigmamind-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sigmamind-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/sigmamind-ai/conventions/sigmamind-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sigmamind-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/sigmamind-ai/sandbox/sigmamind-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sigmamind-ai-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/sigmamind-ai/lifecycle/sigmamind-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sigmamind-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sigmamind.ai/
- group: design
  href: https://artifacts.apis.io/sigmamind-ai/lifecycle/sigmamind-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sigmamind-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sigmamind-ai/errors/sigmamind-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sigmamind-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sigmamind-ai/errors/sigmamind-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sigmamind-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sigmamind-ai/conformance/sigmamind-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sigmamind-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sigmamind-ai/llms/sigmamind-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigmamind-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sigmamind-ai/a2a/sigmamind-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sigmamind-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/sigmamind-ai/mcp/sigmamind-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sigmamind-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sigmamind-ai/mcp/sigmamind-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sigmamind-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sigmamind-ai/well-known/sigmamind-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sigmamind-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sigmamind-ai/hosts/sigmamind-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sigmamind-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/sigmamind-ai/integrations/sigmamind-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sigmamind-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sigmamind-ai/vendors/sigmamind-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sigmamind-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sigmamind-ai/authentication/sigmamind-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sigmamind-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sigmamind-ai/security/sigmamind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigmamind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sigmamind.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sigmamind.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sigmamind.ai/api-reference/calls/create-phone-call
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sigmamind.ai/documentation/getting-started/quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.sigmamind.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sigmamind.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.sigmamind.ai/p/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sigmamind.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sigmamind.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/jSWGcw5Wyx
created: '2026-12-23'
description: SigmaMind AI is a Y Combinator-backed voice AI platform for contact center call operations. It lets teams build, test and deploy AI voice and chat agents for inbound and outbound calls on top of their existing telephony (Twilio, Telnyx, SIP trunking, Five9, Genesys, NICE, Amazon Connect, VICIdial), with a REST Agent Builder API for calls, chats, phone numbers, agents, campaigns, integrations, tools, knowledge bases, simulation test cases, QA rules and webhooks, plus a remote MCP server and a documentation MCP server.
image: https://cdn.prod.website-files.com/6a3cc1b7e3decedf3a212445/6a8431bd91e9a8d8fe25d8bd_Group%203%20(2).png
json_schemas:
- name: CallResponse
  property_count: 15
  slug: sigmamind-ai-call-response
- name: CreateCampaignRequest
  property_count: 10
  slug: sigmamind-ai-create-campaign-request
- name: CreateIntegrationToolRequest
  property_count: 7
  slug: sigmamind-ai-create-integration-tool-request
- name: ImportPhoneNumberRequest_Byo
  property_count: 8
  slug: sigmamind-ai-import-phone-number-request-byo
- name: UpdateCampaignRequest
  property_count: 9
  slug: sigmamind-ai-update-campaign-request
- name: UpdateIntegrationToolRequest
  property_count: 8
  slug: sigmamind-ai-update-integration-tool-request
jsonld:
- class_count: 120
  name: Sigmamind Ai Context
  property_count: 204
  slug: sigmamind-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.sigmamind.ai requiring an API key.
  name: SigmaMind AI MCP Server
  slug: sigmamind-ai-mcp-server
modified: '2026-12-23'
name: SigmaMind AI
nav: Providers
network: true
overview: 'SigmaMind AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Agents API, Batch Runs API, Calls API, and 17 more. Tagged areas include Company, Voice AI, AI Agents, Contact Center, and Conversational AI.


  The SigmaMind AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SigmaMind AI''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: SigmaMind AI Plans Pricing
  plan_count: 2
  slug: sigmamind-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: SigmaMind AI Rate Limits
  slug: sigmamind-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: SigmaMind AI API Rules
  rule_count: 62
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 12
  slug: sigmamind-ai-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.87
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: SigmaMind AI Authentication
  slug: sigmamind-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SigmaMind AI Domain Security
  slug: sigmamind-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: place-outbound-call
  slug: sigmamind-ai-place-outbound-call
  url: https://artifacts.apis.io/sigmamind-ai/skills/sigmamind-ai-place-outbound-call.md
- name: run-agent-simulation
  slug: sigmamind-ai-run-agent-simulation
  url: https://artifacts.apis.io/sigmamind-ai/skills/sigmamind-ai-run-agent-simulation.md
- name: run-chat-session
  slug: sigmamind-ai-run-chat-session
  url: https://artifacts.apis.io/sigmamind-ai/skills/sigmamind-ai-run-chat-session.md
- name: subscribe-agent-webhooks
  slug: sigmamind-ai-subscribe-agent-webhooks
  url: https://artifacts.apis.io/sigmamind-ai/skills/sigmamind-ai-subscribe-agent-webhooks.md
slug: sigmamind-ai
tags:
- Company
- Voice AI
- AI Agents
- Contact Center
- Conversational AI
- Telephony
- Chatbots
website: https://www.sigmamind.ai/
---
