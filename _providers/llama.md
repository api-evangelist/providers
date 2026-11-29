---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://www.llama.com/'', ''status'': 301, ''note'': ''declared website redirects to https://developer.meta.com/ai/ — a different registrable domain (llama.com -> meta.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-11-28'
api_count: 4
apis:
- description: Meta's hosted REST API providing access to Llama large language models for chat completions, text generation, and embeddings. Authentication is via API key issued through llama.developer.meta.com.
  name: Llama API
  slug: llama-api
- description: Open-weight Llama model family available for direct download and self-hosted inference, distributed under Meta's Llama Community License.
  name: Llama Models (open weights)
  slug: llama-models
- description: Open-source framework standardizing the building blocks for Llama-based generative AI applications, including inference, safety, agents, and evaluation, with REST and SDK access across multiple provid
  name: Llama Stack
  slug: llama-stack
- description: Open-source project providing tools and evaluations for assessing and improving the safety and security of generative AI models, including Llama Guard and CyberSecEval.
  name: PurpleLlama
  slug: purple-llama
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/llama/plans/llama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/llama-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/llama/rate-limits/llama-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/llama-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/llama/finops/llama-finops.yml
  title: ''
  type: FinOps
  url: finops/llama-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://dev.meta.ai/resources/blog
- group: auth
  href: https://artifacts.apis.io/llama/security/llama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llama-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.llama.com/
- group: docs
  title: ''
  type: Documentation
  url: https://llama.developer.meta.com/docs/overview/
- group: start
  title: ''
  type: Portal
  url: https://llama.developer.meta.com/
- group: docs
  title: ''
  type: Reference
  url: https://ai.meta.com/llama/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meta-llama
- group: commercial
  title: ''
  type: License
  url: https://www.llama.com/llama3/license/
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.llama.com/llama3/use-policy/
- group: commercial
  href: https://artifacts.apis.io/llama/terms/llama-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/llama-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/llama/data-license/llama-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/llama-data-license.yml
created: '2024-01-15'
description: Llama is Meta's family of open-weight large language models, available for download, self-hosting, and via Meta's hosted Llama API for chat completions, text generation, and embeddings. The ecosystem also includes the open-source llama-models, llama-stack, and PurpleLlama safety projects on GitHub.
finops:
- has_sources: false
  method: generated
  name: Llama Finops
  primary_unit: request
  service_category: API
  slug: llama-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/llama.png
layout: provider
modified: '2026-10-06'
name: Llama
nav: Providers
network: true
overview: 'Llama is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LLM, Machine Learning, Meta, and Open Source.


  Llama''s developer surface includes engineering blog, documentation, developer portal, and 11 more developer resources.'
plans:
- name: Llama Plans Pricing
  plan_count: 3
  slug: llama-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Llama Rate Limits
  slug: llama-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.39
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 28.6
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/llama/llama-2026-06-20T184621.png
security:
- kind: domain-security
  name: Llama Domain Security
  slug: llama-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: llama
tags:
- Artificial Intelligence
- LLM
- Machine Learning
- Meta
- Open Source
- Natural Language Processing
- Foundation Models
website: https://www.llama.com/
---
