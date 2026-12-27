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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 2
  name: SandBase Agentic Access
  operation_count: 91
  slug: sandbase-ai-agentic-access
  summary_line: 91 operations · 47 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Organization balance and API execution history
  name: SandBase Account API
  slug: sandbase-ai-account-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Saved, versioned Agent configurations and the public Agent catalog
  name: SandBase Agents API
  slug: sandbase-ai-agents-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: OpenAI-compatible LLM Gateway
  name: SandBase Chat Completions API
  slug: sandbase-ai-chat-completions-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: OpenAI-compatible text embeddings
  name: SandBase Embeddings API
  slug: sandbase-ai-embeddings-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Google Gemini-compatible GenerateContent and Interactions APIs
  name: SandBase Gemini API
  slug: sandbase-ai-gemini-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: OpenAI-compatible image generation and editing
  name: SandBase Images API
  slug: sandbase-ai-images-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Remote HTTPS MCP servers that Agents can call
  name: SandBase MCP Connections API
  slug: sandbase-ai-mcp-connections-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Anthropic-compatible Messages API
  name: SandBase Messages API
  slug: sandbase-ai-messages-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Model catalog
  name: SandBase Models API
  slug: sandbase-ai-models-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Provider-native model protocols, currently ByteDance Seedance content-generation tasks
  name: SandBase Official Native API
  slug: sandbase-ai-official-native-api-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: OpenAI-compatible Responses API
  name: SandBase Responses API
  slug: sandbase-ai-responses-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Write-only Bearer tokens for MCP connections
  name: SandBase Secrets API
  slug: sandbase-ai-secrets-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Run an Agent version, send input, stream events, and read history
  name: SandBase Sessions API
  slug: sandbase-ai-sessions-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Versioned ZIP instruction bundles that Agents can mount
  name: SandBase Skills API
  slug: sandbase-ai-skills-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Asynchronous model task status, settlement, and usage
  name: SandBase Tasks API
  slug: sandbase-ai-tasks-api
- baseURL: https://api.sandbase.ai
  baseurl_source: declared
  description: Register organization webhooks for asynchronous model generation events
  name: SandBase Webhooks API
  slug: sandbase-ai-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Sandbase Ai Webhooks
  slug: sandbase-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sandbase-ai/capabilities/sandbase-ai-capability-edges.yml
  title: SandBase Business Capability Map
  type: CapabilityMap
  url: capabilities/sandbase-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sandbase-ai/agentic-access/sandbase-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sandbase-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sandbase-ai/rules/sandbase-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sandbase-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sandbase-ai/json-ld/sandbase-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sandbase-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sandbase-ai/vocabulary/sandbase-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sandbase-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sandbase-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sandbase-ai/asyncapi/sandbase-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sandbase-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sandbase-ai/data-model/sandbase-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sandbase-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/sandbase-ai/cli/sandbase-ai-cli.yml
  title: ''
  type: CLI
  url: cli/sandbase-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/sandbase-ai/conventions/sandbase-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sandbase-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sandbase-ai/conventions/sandbase-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sandbase-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sandbase-ai/authentication/sandbase-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sandbase-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/sandbase-ai/errors/sandbase-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sandbase-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sandbase-ai/conformance/sandbase-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sandbase-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sandbase-ai/llms/sandbase-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sandbase-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sandbase-ai/well-known/sandbase-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sandbase-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sandbase-ai/hosts/sandbase-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sandbase-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sandbase-ai/vendors/sandbase-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sandbase-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sandbase.ai/terms
- group: start
  title: ''
  type: Sandbox
  url: https://www.sandbase.ai/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sandbase.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sandbase.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.sandbase.ai/apis/baidu/news
- group: start
  title: ''
  type: Login
  url: https://www.sandbase.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sandbaseai
- group: docs
  title: ''
  type: Documentation
  url: https://www.sandbase.ai/docs/
- group: company
  title: ''
  type: Blog
  url: https://blog.sandbase.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sandbase.ai/docs/getting-started/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sandbase.ai`
- group: docs
  title: ''
  type: APIReference
  url: https://www.sandbase.ai/docs/api-reference/
- group: auth
  href: https://artifacts.apis.io/sandbase-ai/security/sandbase-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sandbase-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sandbase.ai/
created: '2026-11-23'
description: SandBase offers a platform that provides AI agents, large language models, image and video models, and live data APIs from over 100 platforms. Developers can combine these services with a sandbox environment to build and run agents that access real‑world data and execute code, all through a single API key with pay‑per‑call pricing.
image: https://www.sandbase.ai/images/og/sandbase-og-image.png
json_schemas:
- name: Agent
  property_count: 24
  slug: sandbase-ai-agent
- name: ChatCompletionRequest
  property_count: 21
  slug: sandbase-ai-chat-completion-request
- name: GeminiGenerateContentRequest
  property_count: 7
  slug: sandbase-ai-gemini-generate-content-request
- name: ResponsesResponse
  property_count: 27
  slug: sandbase-ai-responses-response
- name: SessionCreateRequest
  property_count: 11
  slug: sandbase-ai-session-create-request
- name: Session
  property_count: 25
  slug: sandbase-ai-session
jsonld:
- class_count: 99
  name: Sandbase Ai Context
  property_count: 264
  slug: sandbase-ai-context
layout: provider
modified: '2026-11-23'
name: SandBase
nav: Providers
network: true
overview: 'SandBase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Agents API, Chat Completions API, and 13 more. Tagged areas include AI Agents, LLM APIs, Data API, Image/video APIs, and Sandbox.


  The SandBase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SandBase''s developer surface includes CLI, authentication, sandbox, pricing, documentation, engineering blog, getting-started guide, and 25 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: SandBase API Rules
  rule_count: 71
  severity_counts:
    error: 51
    hint: 0
    info: 7
    warn: 13
  slug: sandbase-ai-rules
score:
  band: developing
  composite: 50.9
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
    base: 51.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.86
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: unknown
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
security:
- kind: authentication
  name: SandBase Authentication
  slug: sandbase-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: SandBase Domain Security
  slug: sandbase-ai-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: sandbase-ai-create-and-interact-session
  slug: sandbase-ai-create-and-interact-session
  url: https://artifacts.apis.io/sandbase-ai/skills/sandbase-ai-create-and-interact-session.md
- name: sandbase-ai-manage-webhooks
  slug: sandbase-ai-manage-webhooks
  url: https://artifacts.apis.io/sandbase-ai/skills/sandbase-ai-manage-webhooks.md
- name: sandbase-ai-run-model
  slug: sandbase-ai-run-model
  url: https://artifacts.apis.io/sandbase-ai/skills/sandbase-ai-run-model.md
slug: sandbase-ai
tags:
- AI Agents
- LLM APIs
- Data API
- Image/video APIs
- Sandbox
website: https://sandbase.ai/
---
