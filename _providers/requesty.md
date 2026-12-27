---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Requesty Agentic Access
  operation_count: 10
  slug: requesty-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://router.requesty.ai/v1
  baseurl_source: declared
  description: Programmatic management of Requesty API keys.
  name: Requesty API Keys API
  slug: requesty-api-keys-api
- baseURL: https://router.requesty.ai/v1
  baseurl_source: declared
  description: Vector embedding generation.
  name: Requesty Embeddings API
  slug: requesty-embeddings-api
- baseURL: https://router.requesty.ai/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Catalog of routable models.
  name: Requesty Models API
  slug: requesty-models-api
- baseURL: https://router.requesty.ai/v1
  baseurl_source: declared
  description: Usage statistics and spend reporting.
  name: Requesty Usage API
  slug: requesty-usage-api
- baseURL: https://router.requesty.ai/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions routed across providers.
  name: Requesty Chat Completions API
  slug: requesty-chat-completions-api
artifact_total: 21
asyncapis:
- description: AsyncAPI 2.6 description of Requesty's **chat completion streaming** surface. Requesty does not publish a WebSocket API. The only asynchronous / event-style transport documented at https://docs.reques
  name: Requesty Chat Completions Streaming (HTTP + SSE)
  slug: requesty-asyncapi
collections:
- collection_type: open
  name: Requesty Router API Keys API
  slug: open-requesty-api-keys-api
- collection_type: open
  name: Requesty Router API Keys Chat API
  slug: open-requesty-chat-api
- collection_type: open
  name: Requesty Router API Keys Embeddings API
  slug: open-requesty-embeddings-api
- collection_type: open
  name: Requesty Router API Keys Models API
  slug: open-requesty-models-api
- collection_type: open
  name: Requesty Router API Keys Usage API
  slug: open-requesty-usage-api
- collection_type: open
  name: Requesty Router API
  slug: open-requesty
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.requesty.ai/pricing
- group: other
  href: https://artifacts.apis.io/requesty/capabilities/requesty-capability-edges.yml
  title: Requesty Business Capability Map
  type: CapabilityMap
  url: capabilities/requesty-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/requesty/a2a/requesty-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/requesty-a2a.yml
- group: agent
  href: https://artifacts.apis.io/requesty/agentic-access/requesty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/requesty-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/requesty/security/requesty-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/requesty-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/requesty/security/requesty-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/requesty-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/requesty/security/requesty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/requesty-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/requesty/authentication/requesty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/requesty-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/requestyai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/requesty
- group: company
  title: ''
  type: Website
  url: https://www.requesty.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.requesty.ai
- group: commercial
  href: https://artifacts.apis.io/requesty/plans/requesty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/requesty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/requesty/rate-limits/requesty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/requesty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/requesty/finops/requesty-finops.yml
  title: ''
  type: FinOps
  url: finops/requesty-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.requesty.ai/blog
- group: other
  href: https://artifacts.apis.io/requesty/compliance/requesty-compliance.yml
  title: ''
  type: Attestations
  url: compliance/requesty-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/requestyai/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.requesty.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://requesty.ai/.well-known/agent-skills/index.json
created: '2026-06-20'
description: Requesty is an LLM routing and gateway platform that exposes a single OpenAI-compatible API across 300+ models from providers like OpenAI, Anthropic, DeepSeek, and Together AI. The Requesty Router adds intelligent routing, automatic fallbacks, response caching, spend controls, and per-request cost observability on top of unified inference.
finops:
- has_sources: true
  method: generated
  name: Requesty Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: requesty-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-06-20'
name: Requesty
nav: Providers
network: true
overview: 'Requesty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including API Keys API, Embeddings API, Models API, and 2 more. Tagged areas include Artificial Intelligence, LLM, Routing, Gateways, and Observability.


  The Requesty catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Requesty''s developer surface includes pricing, authentication, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Requesty Plans Pricing
  plan_count: 3
  slug: requesty-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Requesty Rate Limits
  slug: requesty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Requesty — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: requesty-asyncapi-spectral-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 11.4
    contract_quality: 56.4
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/requesty/requesty-2026-06-20T192926.png
security:
- kind: authentication
  name: Requesty Authentication
  slug: requesty-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Requesty Domain Security
  slug: requesty-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Requesty Vulnerability Disclosure
  slug: requesty-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Requesty Trust Center
  slug: requesty-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: requesty
tags:
- Artificial Intelligence
- LLM
- Routing
- Gateways
- Observability
- Real-Time
- A2A
website: https://www.requesty.ai
---
