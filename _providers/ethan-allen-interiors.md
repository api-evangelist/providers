---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    markdown_negotiation: na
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
  score: 0.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: The Ethan Allen Interiors API provides access to platform services and data for enterprise integration and automation.
  name: Ethan Allen Interiors API
  slug: ethan-allen-interiors-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ethan-allen-interiors/plans/ethan-allen-interiors-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ethan-allen-interiors-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ethan-allen-interiors/rate-limits/ethan-allen-interiors-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ethan-allen-interiors-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ethan-allen-interiors/finops/ethan-allen-interiors-finops.yml
  title: ''
  type: FinOps
  url: finops/ethan-allen-interiors-finops.yml
- group: auth
  href: https://artifacts.apis.io/ethan-allen-interiors/security/ethan-allen-interiors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethan-allen-interiors-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ethan-allen
- group: company
  title: ''
  type: Website
  url: https://www.ethanallen.com
created: '2026-04-19'
description: Ethan Allen Interiors is a major US corporation and Fortune 1000 company. The Ethan Allen Interiors API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: Ethan Allen Interiors Finops
  primary_unit: ''
  service_category: Retail / Furniture
  slug: ethan-allen-interiors-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ethan-allen-interiors.png
layout: provider
modified: '2026-04-19'
name: Ethan Allen Interiors
nav: Providers
network: true
overview: Ethan Allen Interiors is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Furniture, Home Design, and Retail.
plans:
- name: Ethan Allen Interiors Plans Pricing
  plan_count: 1
  slug: ethan-allen-interiors-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Ethan Allen Interiors Rate Limits
  slug: ethan-allen-interiors-rate-limits
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 9.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.83
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 9.5
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ethan-allen-interiors/ethan-allen-interiors-2026-06-20T180834.png
security:
- kind: domain-security
  name: Ethan Allen Interiors Domain Security
  slug: ethan-allen-interiors-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ethan-allen-interiors
tags:
- Furniture
- Home Design
- Retail
website: https://www.ethanallen.com
---
