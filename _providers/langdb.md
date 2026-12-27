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
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: LangDB Agentic Access
  operation_count: 10
  slug: langdb-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.us-east-1.langdb.ai/{project_id}/v1
  baseurl_source: declared
  description: Usage analytics and cost summaries.
  name: LangDB Analytics API
  slug: langdb-analytics-api
- baseURL: https://api.us-east-1.langdb.ai/{project_id}/v1
  baseurl_source: declared
  description: Vector embeddings for input text.
  name: LangDB Embeddings API
  slug: langdb-embeddings-api
- baseURL: https://api.us-east-1.langdb.ai/{project_id}/v1
  baseurl_source: declared
  description: Image generation.
  name: LangDB Images API
  slug: langdb-images-api
- baseURL: https://api.us-east-1.langdb.ai/{project_id}/v1
  baseurl_source: declared
  description: Catalog of models available through the gateway.
  name: LangDB Models API
  slug: langdb-models-api
- baseURL: https://api.us-east-1.langdb.ai/{project_id}/v1
  baseurl_source: declared
  description: Conversation threads, their messages, and per-thread cost.
  name: LangDB Threads API
  slug: langdb-threads-api
- baseURL: https://api.us-east-1.langdb.ai/{project_id}/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions and model routing.
  name: LangDB Chat Completions API
  slug: langdb-chat-completions-api
artifact_total: 21
asyncapis:
- description: AsyncAPI 2.6 description of LangDB's **chat completion streaming** surface. LangDB does not publish a WebSocket API for chat. The asynchronous / event-style transport documented at https://docs.langdb
  name: LangDB Chat Completions Streaming (HTTP + SSE)
  slug: langdb-asyncapi
collections:
- collection_type: open
  name: LangDB AI Gateway Analytics API
  slug: open-langdb-analytics-api
- collection_type: open
  name: LangDB AI Gateway Analytics Chat API
  slug: open-langdb-chat-api
- collection_type: open
  name: LangDB AI Gateway Analytics Embeddings API
  slug: open-langdb-embeddings-api
- collection_type: open
  name: LangDB AI Gateway Analytics Images API
  slug: open-langdb-images-api
- collection_type: open
  name: LangDB AI Gateway Analytics Models API
  slug: open-langdb-models-api
- collection_type: open
  name: LangDB AI Gateway Analytics Threads API
  slug: open-langdb-threads-api
- collection_type: open
  name: LangDB AI Gateway API
  slug: open-langdb
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://langdb.ai/pricing/
- group: other
  href: https://artifacts.apis.io/langdb/capabilities/langdb-capability-edges.yml
  title: LangDB Business Capability Map
  type: CapabilityMap
  url: capabilities/langdb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/langdb/agentic-access/langdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/langdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/langdb/security/langdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/langdb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/langdb/authentication/langdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/langdb-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/langdb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/langdb
- group: company
  title: ''
  type: Website
  url: https://langdb.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.langdb.ai
- group: commercial
  href: https://artifacts.apis.io/langdb/plans/langdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/langdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/langdb/rate-limits/langdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/langdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/langdb/finops/langdb-finops.yml
  title: ''
  type: FinOps
  url: finops/langdb-finops.yml
created: '2026-06-20'
description: LangDB is an AI gateway and governance platform that routes requests across 250+ models from providers such as OpenAI, Anthropic, Google, Meta, Mistral, and DeepSeek through a single project-scoped, OpenAI-compatible REST API. It layers routing, guardrails, tracing, cost control, and an MCP (Model Context Protocol) gateway on top of that unified interface.
finops:
- has_sources: true
  method: generated
  name: LangDB Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: langdb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/langdb.png
layout: provider
modified: '2026-06-20'
name: LangDB
nav: Providers
network: true
overview: 'LangDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Embeddings API, Images API, and 3 more. Tagged areas include Artificial Intelligence, LLM, AI Gateway, Routing, and Governance.


  The LangDB catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LangDB''s developer surface includes pricing, authentication, documentation, and 9 more developer resources.'
plans:
- name: LangDB Plans Pricing
  plan_count: 4
  slug: langdb-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: LangDB Rate Limits
  slug: langdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: LangDB — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: langdb-asyncapi-spectral-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 11.4
    contract_quality: 59.8
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/langdb/langdb-2026-06-20T184302.png
security:
- kind: authentication
  name: LangDB Authentication
  slug: langdb-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LangDB Domain Security
  slug: langdb-domain-security
  summary_line: TLSv1.3 · DMARC
slug: langdb
tags:
- Artificial Intelligence
- LLM
- AI Gateway
- Routing
- Governance
- MCP
- Real-Time
website: https://langdb.ai
---
