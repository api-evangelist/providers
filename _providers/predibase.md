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
  - '{''url'': ''https://predibase.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.rubrik.com/products/rubrik-agent-cloud — a different registrable domain (predibase.com -> rubrik.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Predibase Agentic Access
  operation_count: 23
  slug: predibase-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://serving.app.predibase.com/{tenant}/deployments/v2/llms/{model}/v1
  baseurl_source: declared
  description: The Adapters API from Predibase — 2 operation(s) for adapters.
  name: Predibase Adapters API
  slug: predibase-adapters-api
- baseURL: https://serving.app.predibase.com/{tenant}/deployments/v2/llms/{model}/v1
  baseurl_source: declared
  description: The Batch Inference API from Predibase — 2 operation(s) for batch inference.
  name: Predibase Batch Inference API
  slug: predibase-batch-inference-api
- baseURL: https://serving.app.predibase.com/{tenant}/deployments/v2/llms/{model}/v1
  baseurl_source: declared
  description: The Datasets API from Predibase — 2 operation(s) for datasets.
  name: Predibase Datasets API
  slug: predibase-datasets-api
- baseURL: https://serving.app.predibase.com/{tenant}/deployments/v2/llms/{model}/v1
  baseurl_source: declared
  description: The Deployments API from Predibase — 2 operation(s) for deployments.
  name: Predibase Deployments API
  slug: predibase-deployments-api
- baseURL: https://serving.app.predibase.com/{tenant}/deployments/v2/llms/{model}/v1
  baseurl_source: declared
  description: The Fine-Tuning API from Predibase — 3 operation(s) for fine-tuning.
  name: Predibase Fine-Tuning API
  slug: predibase-fine-tuning-api
- baseURL: https://serving.app.predibase.com/{tenant}/deployments/v2/llms/{model}/v1
  baseurl_source: declared
  description: The Inference API from Predibase — 4 operation(s) for inference.
  name: Predibase Inference API
  slug: predibase-inference-api
- baseURL: https://serving.app.predibase.com/{tenant}/deployments/v2/llms/{model}/v1
  baseurl_source: declared
  description: The Models API from Predibase — 1 operation(s) for models.
  name: Predibase Models API
  slug: predibase-models-api
artifact_total: 23
asyncapis:
- description: AsyncAPI 2.6 description of Predibase's **inference streaming** surface. Predibase does not publish a WebSocket API. The only asynchronous / event-style transport documented at https://docs.predibase.
  name: Predibase Inference Streaming (HTTP + SSE)
  slug: predibase-asyncapi
collections:
- collection_type: open
  name: Predibase Adapters API
  slug: open-predibase-adapters-api
- collection_type: open
  name: Predibase Adapters Batch Inference API
  slug: open-predibase-batch-inference-api
- collection_type: open
  name: Predibase Adapters Datasets API
  slug: open-predibase-datasets-api
- collection_type: open
  name: Predibase Adapters Deployments API
  slug: open-predibase-deployments-api
- collection_type: open
  name: Predibase Adapters Fine-Tuning API
  slug: open-predibase-fine-tuning-api
- collection_type: open
  name: Predibase Adapters Inference API
  slug: open-predibase-inference-api
- collection_type: open
  name: Predibase Adapters Models API
  slug: open-predibase-models-api
- collection_type: open
  name: Predibase API
  slug: open-predibase
common:
- group: other
  href: https://artifacts.apis.io/predibase/capabilities/predibase-capability-edges.yml
  title: Predibase Business Capability Map
  type: CapabilityMap
  url: capabilities/predibase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/predibase/agentic-access/predibase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/predibase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/predibase/security/predibase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/predibase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/predibase/authentication/predibase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/predibase-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/predibase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/predibase
- group: company
  title: ''
  type: Website
  url: https://predibase.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.predibase.com
- group: commercial
  href: https://artifacts.apis.io/predibase/plans/predibase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/predibase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/predibase/rate-limits/predibase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/predibase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/predibase/finops/predibase-finops.yml
  title: ''
  type: FinOps
  url: finops/predibase-finops.yml
created: '2026-06-20'
description: Predibase is a platform for fine-tuning and serving open-source LLMs. It pairs efficient LoRA / Turbo LoRA supervised and reinforcement (GRPO) fine-tuning with serverless and dedicated inference powered by LoRAX, the open-source multi-LoRA serving stack that packs hundreds of adapters onto a single GPU. Inference is exposed through an OpenAI-compatible API plus native generate endpoints.
finops:
- has_sources: true
  method: generated
  name: Predibase Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: predibase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/predibase.png
layout: provider
modified: '2026-06-20'
name: Predibase
nav: Providers
network: true
overview: 'Predibase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Adapters API, Batch Inference API, Datasets API, and 4 more. Tagged areas include Artificial Intelligence, LLM, Fine-Tuning, Inference, and LoRA.


  The Predibase catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Predibase''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Predibase Plans Pricing
  plan_count: 4
  slug: predibase-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Predibase Rate Limits
  slug: predibase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Predibase — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: predibase-asyncapi-spectral-rules
score:
  band: thin
  composite: 26.9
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
    base: 28.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.91
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 49.3
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/predibase/predibase-2026-06-20T192044.png
security:
- kind: authentication
  name: Predibase Authentication
  slug: predibase-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Predibase Domain Security
  slug: predibase-domain-security
  summary_line: TLSv1.3 · DMARC
slug: predibase
tags:
- Artificial Intelligence
- LLM
- Fine-Tuning
- Inference
- LoRA
- Real-Time
website: https://predibase.com
---
