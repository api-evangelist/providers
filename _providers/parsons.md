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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Parsons Corporation API provides access to platform services and data for enterprise integration and automation.
  name: Parsons Corporation API
  slug: parsons-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/parsons/plans/parsons-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parsons-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parsons/rate-limits/parsons-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parsons-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parsons/finops/parsons-finops.yml
  title: ''
  type: FinOps
  url: finops/parsons-finops.yml
- group: auth
  href: https://artifacts.apis.io/parsons/security/parsons-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsons-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.parsons.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parsons
- group: company
  title: ''
  type: Website
  url: https://www.parsons.com
- group: build
  title: ''
  type: Integrations
  url: https://www.parsons.com/partners/
created: '2026-04-19'
description: Parsons Corporation is a major US corporation and Fortune 1000 company. The Parsons Corporation API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: Parsons Finops
  primary_unit: ''
  service_category: Engineering Services
  slug: parsons-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parsons.png
layout: provider
modified: '2026-04-19'
name: Parsons
nav: Providers
network: true
overview: 'Parsons is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Defense, Engineering, and Government.


  Parsons'' developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Parsons Plans Pricing
  plan_count: 1
  slug: parsons-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Parsons Rate Limits
  slug: parsons-rate-limits
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 9.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.18
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 4.8
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parsons/parsons-2026-06-20T191422.png
security:
- kind: domain-security
  name: Parsons Domain Security
  slug: parsons-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: parsons
tags:
- Defense
- Engineering
- Government
website: https://www.parsons.com
---
