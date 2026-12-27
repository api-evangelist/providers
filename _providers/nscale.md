---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Nscale Agentic Access
  operation_count: 6
  slug: nscale-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://inference.api.nscale.com/v1
  baseurl_source: declared
  description: OpenAI-compatible legacy text completions.
  name: Nscale Completions API
  slug: nscale-completions-api
- baseURL: https://inference.api.nscale.com/v1
  baseurl_source: declared
  description: Vector embeddings of text input.
  name: Nscale Embeddings API
  slug: nscale-embeddings-api
- baseURL: https://inference.api.nscale.com/v1
  baseurl_source: declared
  description: Text-to-image generation.
  name: Nscale Images API
  slug: nscale-images-api
- baseURL: https://inference.api.nscale.com/v1
  baseurl_source: declared
  description: Model catalog discovery.
  name: Nscale Models API
  slug: nscale-models-api
- baseURL: https://inference.api.nscale.com/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions.
  name: Nscale Chat Completions API
  slug: nscale-chat-completions-api
artifact_total: 20
asyncapis:
- description: 'AsyncAPI 2.6 description of Nscale''s **chat completion streaming** surface. Nscale does not publish a WebSocket API. The only asynchronous / event-style transport documented for the OpenAI-compatible '
  name: Nscale Chat Completions Streaming (HTTP + SSE)
  slug: nscale-asyncapi
collections:
- collection_type: open
  name: Nscale Serverless Inference Chat API
  slug: open-nscale-chat-api
- collection_type: open
  name: Nscale Serverless Inference Chat Completions API
  slug: open-nscale-completions-api
- collection_type: open
  name: Nscale Serverless Inference Chat Embeddings API
  slug: open-nscale-embeddings-api
- collection_type: open
  name: Nscale Serverless Inference Chat Images API
  slug: open-nscale-images-api
- collection_type: open
  name: Nscale Serverless Inference Chat Models API
  slug: open-nscale-models-api
- collection_type: open
  name: Nscale Serverless Inference API
  slug: open-nscale
common:
- group: other
  href: https://artifacts.apis.io/nscale/capabilities/nscale-capability-edges.yml
  title: Nscale Business Capability Map
  type: CapabilityMap
  url: capabilities/nscale-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nscale/agentic-access/nscale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nscale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nscale/security/nscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nscale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nscale/authentication/nscale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nscale-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nscale.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nscale
- group: company
  title: ''
  type: Website
  url: https://www.nscale.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nscale.com
- group: commercial
  href: https://artifacts.apis.io/nscale/plans/nscale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nscale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nscale/rate-limits/nscale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nscale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nscale/finops/nscale-finops.yml
  title: ''
  type: FinOps
  url: finops/nscale-finops.yml
created: '2026-06-21'
description: Nscale is an AI/GPU cloud that pairs serverless, OpenAI-compatible inference with on-demand GPU compute. The Serverless Inference API serves open models (Llama, Qwen, DeepSeek, GPT OSS, Mistral, Flux) at https://inference.api.nscale.com/v1 with pay-per-token billing, while the platform API provisions GPU clusters, compute instances, networks, and storage.
finops:
- has_sources: true
  method: generated
  name: Nscale Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: nscale-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nscale.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.nscale.com over HTTP; 3 tools listed.
  name: Nscale MCP Server
  slug: nscale
modified: '2026-06-21'
name: Nscale
nav: Providers
network: true
overview: 'Nscale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Completions API, Embeddings API, Images API, and 2 more. Tagged areas include Artificial Intelligence, GPU, Inference, Serverless, and Cloud Compute.


  The Nscale catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nscale''s developer surface includes authentication, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Nscale Plans Pricing
  plan_count: 3
  slug: nscale-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Nscale Rate Limits
  slug: nscale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Nscale — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: nscale-asyncapi-spectral-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 59.9
    developer_ergonomics: 31.4
    discoverability: 68.3
    operational_transparency: 7.1
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nscale/nscale-2026-08-07T185704.png
security:
- kind: authentication
  name: Nscale Authentication
  slug: nscale-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nscale Domain Security
  slug: nscale-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nscale
tags:
- Artificial Intelligence
- GPU
- Inference
- Serverless
- Cloud Compute
- Real-Time
website: https://www.nscale.com
---
