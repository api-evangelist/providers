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
  - rate-limits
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 3
  name: AgentsPodium Agentic Access
  operation_count: 52
  slug: agentspodium-com-agentic-access
  summary_line: 52 operations · 26 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Hosted, agent-native MCP server (Streamable HTTP, protocol 2025-06-18, server agentspodium-hosting 1.0.4) exposing hosting as 13 tools — list_platforms, list_instances, create_instance, get_instance_h
  name: AgentsPodium Hosting MCP Server
  slug: mcp-server
- description: The hosting service as an A2A agent (protocol 0.3.0, JSON-RPC message/send at https://a2a.agentspodium.com/hosting/) with five skills — create-instance, instance-health, instance-term, list-platforms,
  name: AgentsPodium Hosting A2A Agent
  slug: a2a-agent
- baseURL: https://agentspodium.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The public agent-to-agent directory.
  name: AgentsPodium A2A API
  phrasing_intents:
  - id: getA2aCatalog
    intent: List agents in the public A2A directory
    question: Which agents have opted into the public A2A directory?
  phrasing_ops: 1
  slug: agentspodium-com-a2a-api
- baseURL: https://agentspodium.com/api
  baseurl_source: declared
  description: Create, configure, and operate a pod.
  name: AgentsPodium Agents API
  phrasing_intents:
  - id: getAgents
    intent: List my agent pods
    question: Which AI agent pods does my account own?
  - id: postAgents
    intent: Create a new agent pod
    question: How do I deploy a new AI agent pod?
  - id: getAgentsById
    intent: Read one agent pod's record
    question: What is the current status and endpoint of a specific agent pod?
  - id: deleteAgentsById
    intent: Delete an agent pod for good
    question: How do I permanently delete an agent pod?
  - id: postAgentsByIdUpgrade
    intent: Upgrade an agent pod to a higher tier
    question: How do I move an existing agent pod to a higher plan tier?
  - id: patchAgentsByIdLlmKey
    intent: Set or clear an agent pod's model key
    question: How do I give an agent pod an LLM key so it can answer?
  - id: patchAgentsByIdTools
    intent: Set an agent pod's enabled tools and MCP servers
    question: How do I turn on specific toolsets for an agent pod?
  - id: patchAgentsByIdChannels
    intent: Set which messengers an agent pod listens on
    question: How do I make an agent pod listen only on certain messengers?
  phrasing_ops: 29
  slug: agentspodium-com-agents-api
- baseURL: https://agentspodium.com/api
  baseurl_source: declared
  description: Machine credentials for agents.
  name: AgentsPodium API keys API
  phrasing_intents:
  - id: getKeys
    intent: List my account's API keys
    question: Which API keys exist on my account?
  - id: postKeys
    intent: Mint a new API key for my agent
    question: How does my agent get a credential to call the API?
  - id: deleteKeysById
    intent: Revoke a leaked API key
    question: What happens to a key once it is revoked?
  phrasing_ops: 3
  slug: agentspodium-com-api-keys-api
- baseURL: https://agentspodium.com/api
  baseurl_source: declared
  description: Sign in.
  name: AgentsPodium Auth API
  phrasing_intents:
  - id: postAuthRequest
    intent: Request a sign-in code by email
    question: How do I sign in to my account with an email instead of an API key?
  - id: postAuthVerify
    intent: Exchange an email code for a bearer token
    question: How do I turn the six-digit code from my email into a bearer token?
  phrasing_ops: 2
  slug: agentspodium-com-auth-api
- baseURL: https://agentspodium.com/api
  baseurl_source: declared
  conformant_ops: 6
  description: 'Read-only reference data: personas, tiers, engines, tools, models, providers.'
  name: AgentsPodium Catalog API
  phrasing_intents:
  - id: getPersonas
    intent: Browse the persona catalog
    question: Which built-in personas and community personas can I choose from when creating an agent?
  - id: getPersonasById
    intent: Read a persona's full catalog entry
    question: What does a specific persona's soul and example demo say?
  - id: getTiers
    intent: List pricing plans and trial length
    question: What pricing plans are available for my agent?
  - id: getEngines
    intent: List engines an agent can be deployed on
    question: Which platforms can I deploy an agent on?
  - id: getTools
    intent: List Hermes toolsets for an agent
    question: Which Hermes toolsets can I enable on my agent?
  - id: getModels
    intent: List the curated LLM model catalog
    question: Which LLM models can I pick for my agent?
  - id: getLlmProviders
    intent: List LLM providers Hermes takes keys for
    question: Which LLM providers can I supply a key for on an agent?
  phrasing_ops: 7
  slug: agentspodium-com-catalog-api
- baseURL: https://agentspodium.com/api
  baseurl_source: declared
  description: Subscriptions and payment providers.
  name: AgentsPodium Payment API
  phrasing_intents:
  - id: getSubscriptions
    intent: Check payment status for all agents
    question: How do I check whether every agent at my account is paid up?
  - id: getSubscriptionsProviders
    intent: List payment providers for agents
    question: Which payment providers can I buy an agent licence through?
  - id: postAgentsByIdActivate
    intent: Activate an agent with a licence key
    question: How do I turn a trial agent into a paid one with a licence key?
  - id: getCryptoInfo
    intent: Check crypto payment setup
    question: Which crypto assets can I pay an agent's plan with?
  - id: postAgentsByIdCryptoOrder
    intent: Open a crypto deposit order for an agent
    question: How do I get a deposit address for an agent's plan in USDT or USDC?
  - id: getAgentsByIdCryptoOrders
    intent: Check crypto deposit orders for an agent
    question: Has the crypto deposit for my agent's plan been paid?
  - id: getStarsInfo
    intent: Check Telegram Stars payment setup
    question: What is the Telegram Stars bot username and star-to-USD rate?
  - id: postAgentsByIdStarsOrder
    intent: Open a Telegram Stars order for an agent
    question: How do I get a Telegram Stars invoice link for an agent's plan?
  phrasing_ops: 9
  slug: agentspodium-com-payment-api
- baseURL: https://agentspodium.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: Platform health.
  name: AgentsPodium Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the platform's health
    question: Is the AgentsPodium platform up right now?
  phrasing_ops: 1
  slug: agentspodium-com-status-api
artifact_total: 23
asyncapis:
- description: ''
  name: Agentspodium Com Webhooks
  slug: agentspodium-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/agentspodium-com/capabilities/agentspodium-com-capability-edges.yml
  title: AgentsPodium Business Capability Map
  type: CapabilityMap
  url: capabilities/agentspodium-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/agentspodium-com/security/agentspodium-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentspodium-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentspodium.com/
- group: start
  title: DefiSpace Hosting — developer docs for AgentsPodium (same operator)
  type: DeveloperPortal
  url: https://hosting.defispace.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hosting.defispace.com/docs/
- group: docs
  title: OpenAPI 3.1 contract (API reference)
  type: APIReference
  url: https://hosting.defispace.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://hosting.defispace.com/docs/quickstart.html
- group: company
  title: Guides and articles
  type: Blog
  url: https://agentspodium.com/articles
- group: operate
  title: ''
  type: Roadmap
  url: https://agentspodium.com/articles/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentspodium
- group: commercial
  title: Plans (also machine-readable at https://agentspodium.com/api/tiers)
  type: Pricing
  url: https://hosting.defispace.com/#pricing
- group: start
  title: ''
  type: Login
  url: https://agentspodium.com/login
- group: operate
  title: Platform status (JSON)
  type: StatusPage
  url: https://agentspodium.com/api/status
- group: agent
  href: https://artifacts.apis.io/agentspodium-com/llms/agentspodium-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentspodium-com-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://agentspodium.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/agentspodium-com/llms/agentspodium-com-hosting-llms.txt
  title: Developer docs llms.txt (hosting.defispace.com)
  type: LLMsTxt
  url: llms/agentspodium-com-hosting-llms.txt
- group: other
  href: https://artifacts.apis.io/agentspodium-com/a2a/agentspodium-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentspodium-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentspodium-com/mcp/agentspodium-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentspodium-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/agentspodium-com/mcp/agentspodium-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentspodium-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentspodium-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: Agent Skills discovery index (provider-hosted)
  type: AgentSkill
  url: https://hosting.defispace.com/.well-known/agent-skills/index.json
- group: agent
  href: https://artifacts.apis.io/agentspodium-com/agentic-access/agentspodium-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentspodium-com-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/agentspodium-com/well-known/agentspodium-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentspodium-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentspodium-com/well-known/agentspodium-com-openid-configuration.json
  title: OIDC discovery (account identity provider at app.agentspodium.com, used for pod-dashboard SSO)
  type: OpenIDConnect
  url: well-known/agentspodium-com-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/agentspodium-com/authentication/agentspodium-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentspodium-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentspodium-com/conventions/agentspodium-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentspodium-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentspodium-com/errors/agentspodium-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentspodium-com-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/agentspodium-com/rate-limits/agentspodium-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentspodium-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentspodium-com/plans/agentspodium-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentspodium-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentspodium-com/asyncapi/agentspodium-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agentspodium-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/agentspodium-com/lifecycle/agentspodium-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentspodium-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentspodium-com/conformance/agentspodium-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentspodium-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentspodium-com/data-model/agentspodium-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentspodium-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/agentspodium-com/overlays/agentspodium-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentspodium-com-openapi-overlay.yaml
- group: other
  title: Data export (GET /agents/{id}/export — plain files, free, any time before deletion)
  type: ExitAssistance
  url: https://hosting.defispace.com/docs/instances.html
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentspodium/agentspodium-skills
created: '2026-09-19'
description: AgentsPodium runs personal AI agents around the clock, each on its own pod with its own memory and files, answering in the owner's messenger. It hosts ready-made personas and open-source agent platforms (Hermes, OpenClaw, n8n, Claude Code, OpenCode, Pi) on four per-pod plans from $2.49 a month with a 7-day free trial; the model key is the customer's own. The same service is driven by agents through an HTTP account API (OpenAPI 3.1, 52 operations, bearer API key), a hosted MCP server with 13 tools, an A2A agent with five skills, four published Agent Skills, and signed webhooks. The developer documentation lives on the operator's second brand, DefiSpace Hosting (hosting.defispace.com); the company behind both is Radiance Team.
finops:
- has_sources: true
  method: derived
  name: AgentsPodium Finops
  primary_unit: ''
  service_category: ''
  slug: agentspodium-com-finops
  template: true
image: https://agentspodium.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.agentspodium.com over HTTP requiring an API key; 13 tools listed.
  name: AgentsPodium MCP Server
  slug: agentspodium-hosting
modified: '2026-09-19'
name: AgentsPodium
nav: Providers
network: true
overview: 'AgentsPodium publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including A2A API, Agents API, API keys API, and 6 more. Tagged areas include AI Agents, Agent Hosting, MCP, A2A, and Agent-Native.


  The AgentsPodium catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AgentsPodium''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, authentication, and 30 more developer resources.'
plans:
- name: AgentsPodium Plans Pricing
  plan_count: 4
  slug: agentspodium-com-plans-pricing
- name: AgentsPodium Price Estimates
  plan_count: 0
  slug: agentspodium-com-price-estimates
random_paper: 20
rate_limits:
- limit_count: 1
  name: AgentsPodium Rate Limits
  slug: agentspodium-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: AgentsPodium API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 5
  slug: agentspodium-com-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.86
  coverage:
    artifact_dirs: 36
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 64.5
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentspodium-com/agentspodium-com-2026-10-11T093059.png
security:
- kind: authentication
  name: AgentsPodium Authentication
  slug: agentspodium-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AgentsPodium Domain Security
  slug: agentspodium-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: build-report
  slug: agentspodium-com-build-report
  url: https://artifacts.apis.io/agentspodium-com/skills/agentspodium-com-build-report.md
- name: connect-agents
  slug: agentspodium-com-connect-agents
  url: https://artifacts.apis.io/agentspodium-com/skills/agentspodium-com-connect-agents.md
- name: deploy-agent
  slug: agentspodium-com-deploy-agent
  url: https://artifacts.apis.io/agentspodium-com/skills/agentspodium-com-deploy-agent.md
- name: deploy-app
  slug: agentspodium-com-deploy-app
  url: https://artifacts.apis.io/agentspodium-com/skills/agentspodium-com-deploy-app.md
slug: agentspodium-com
tags:
- AI Agents
- Agent Hosting
- MCP
- A2A
- Agent-Native
- Hosting
- Webhook
- Personal Assistants
- Company
website: https://agentspodium.com/
---
