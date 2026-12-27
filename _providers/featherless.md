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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Featherless AI Agentic Access
  operation_count: 5
  slug: featherless-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 2
apis:
- baseURL: https://api.featherless.ai/v1
  baseurl_source: declared
  description: OpenAI-compatible legacy text completions.
  name: Featherless AI Completions API
  slug: featherless-completions-api
- baseURL: https://api.featherless.ai/v1
  baseurl_source: declared
  description: OpenAI-compatible text embeddings.
  name: Featherless AI Embeddings API
  slug: featherless-embeddings-api
- baseURL: https://api.featherless.ai/v1
  baseurl_source: declared
  description: Model catalog discovery.
  name: Featherless AI Models API
  slug: featherless-models-api
- baseURL: https://api.featherless.ai/v1
  baseurl_source: declared
  description: Plan and concurrency information
  name: Featherless AI Account API
  slug: featherless-account-api
- baseURL: https://api.featherless.ai/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions.
  name: Featherless AI Chat Completions API
  slug: featherless-chat-completions-api
artifact_total: 18
asyncapis:
- description: AsyncAPI 2.6 description of Featherless AI's **chat completion streaming** surface. Featherless AI's core inference API is OpenAI-compatible and does not publish a WebSocket API for chat. The asynchro
  name: Featherless AI Chat Completions Streaming (HTTP + SSE)
  slug: featherless-asyncapi
collections:
- collection_type: open
  name: Featherless AI Chat API
  slug: open-featherless-chat-api
- collection_type: open
  name: Featherless AI Chat Completions API
  slug: open-featherless-completions-api
- collection_type: open
  name: Featherless AI Chat Embeddings API
  slug: open-featherless-embeddings-api
- collection_type: open
  name: Featherless AI Chat Models API
  slug: open-featherless-models-api
- collection_type: open
  name: Featherless AI API
  slug: open-featherless
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://featherless.ai/pricing
- group: agent
  href: https://artifacts.apis.io/featherless/agentic-access/featherless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/featherless-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/featherless/security/featherless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/featherless-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/featherless/authentication/featherless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/featherless-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/featherless-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/featherless-ai
- group: company
  title: ''
  type: Website
  url: https://featherless.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://featherless.ai/docs/quickstart-guide
- group: commercial
  href: https://artifacts.apis.io/featherless/plans/featherless-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/featherless-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/featherless/rate-limits/featherless-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/featherless-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/featherless/finops/featherless-finops.yml
  title: ''
  type: FinOps
  url: finops/featherless-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://featherless.ai/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/featherless-ai/open-agent-loops
created: '2026-06-21'
description: Featherless AI is a serverless LLM inference platform that serves thousands of open-weight models from the Hugging Face catalog behind a single OpenAI-compatible REST API. It uses flat monthly subscription pricing with unlimited tokens rather than per-token billing, exposing chat completions, text completions, an embeddings endpoint, and a large models catalog.
finops:
- has_sources: true
  method: generated
  name: Featherless AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: featherless-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/featherless.png
layout: provider
modified: '2026-06-21'
name: Featherless AI
nav: Providers
network: true
overview: 'Featherless AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Completions API, Embeddings API, Models API, and 2 more. Tagged areas include Artificial Intelligence, LLM, Inference, Serverless, and Open Models.


  The Featherless AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Featherless AI''s developer surface includes pricing, authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Featherless AI Plans Pricing
  plan_count: 3
  slug: featherless-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Featherless AI Rate Limits
  slug: featherless-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Featherless AI — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: featherless-asyncapi-spectral-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.56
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
    contract_quality: 55.5
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 20.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/featherless/featherless-2026-07-25T214310.png
security:
- kind: authentication
  name: Featherless AI Authentication
  slug: featherless-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Featherless AI Domain Security
  slug: featherless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: featherless
tags:
- Artificial Intelligence
- LLM
- Inference
- Serverless
- Open Models
- Real-Time
website: https://featherless.ai/
---
