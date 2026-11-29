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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: The Graco Inc API provides access to platform services and data for enterprise integration and automation.
  name: Graco Inc API
  slug: graco-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/graco/plans/graco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/graco/rate-limits/graco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/graco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/graco/finops/graco-finops.yml
  title: ''
  type: FinOps
  url: finops/graco-finops.yml
- group: auth
  href: https://artifacts.apis.io/graco/security/graco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graco-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/graco
- group: company
  title: ''
  type: Website
  url: https://www.graco.com
created: '2026-04-19'
description: Graco Inc is a major US corporation and Fortune 1000 company. The Graco Inc API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: Graco Finops
  primary_unit: ''
  service_category: Industrial Equipment / Manufacturing
  slug: graco-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/graco.png
layout: provider
modified: '2026-04-19'
name: Graco
nav: Providers
network: true
overview: Graco is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fluid Handling, Manufacturing, and Industrial.
plans:
- name: Graco Plans Pricing
  plan_count: 1
  slug: graco-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Graco Rate Limits
  slug: graco-rate-limits
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.9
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
screenshot: https://apis.io/screenshots/graco/graco-2026-06-20T182313.png
security:
- kind: domain-security
  name: Graco Domain Security
  slug: graco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: graco
tags:
- Fluid Handling
- Manufacturing
- Industrial
website: https://www.graco.com
---
