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
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Open-source Python library for evaluating and tracking LLM applications. Provides feedback functions (groundedness, relevance, etc.), tracing, and a local dashboard. Distributed via PyPI under Apache '
  name: TruLens (Open Source)
  slug: trulens
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/truera/security/truera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truera-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truera
- group: company
  title: ''
  type: Website
  url: https://truera.com/
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/truera/trulens
- group: commercial
  href: https://artifacts.apis.io/truera/plans/truera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truera-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truera/rate-limits/truera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truera-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truera/finops/truera-finops.yml
  title: ''
  type: FinOps
  url: finops/truera-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://truera.com/feed/
created: '2026-05-08'
description: TruEra was an AI quality, observability, and governance platform that was acquired by Snowflake in May 2024. The standalone TruEra product is being absorbed into Snowflake's Cortex/AI platform. The open-source TruLens evaluation library (originally from TruEra) remains active as a standalone Python project for LLM and RAG evaluation.
finops:
- has_sources: true
  method: generated
  name: TruEra (Snowflake) Finops
  primary_unit: ''
  service_category: AI Observability
  slug: truera-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truera.png
layout: provider
modified: '2026-07-25'
name: TruEra (Snowflake)
nav: Providers
network: true
overview: 'TruEra (Snowflake) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Evaluation, Observability, AI Governance, LLM, and RAG.


  TruEra (Snowflake)''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: TruEra (Snowflake) Plans Pricing
  plan_count: 2
  slug: truera-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: TruEra (Snowflake) Rate Limits
  slug: truera-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 10.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truera/truera-2026-06-20T195755.png
security:
- kind: domain-security
  name: TruEra (Snowflake) Domain Security
  slug: truera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: truera
tags:
- AI Evaluation
- Observability
- AI Governance
- LLM
- RAG
- Snowflake
website: https://truera.com/
---
