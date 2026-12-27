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
- description: 'The Discovery API allows you to surface both WorldCat and WorldCat Discovery central index data in search results, including: Materials held by your library and ...'
  name: OCLC
  slug: oclc
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/oclc/plans/oclc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oclc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oclc/rate-limits/oclc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oclc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oclc/finops/oclc-finops.yml
  title: ''
  type: FinOps
  url: finops/oclc-finops.yml
- group: company
  title: ''
  type: Website
  url: https://oclc.org
- group: auth
  href: https://artifacts.apis.io/oclc/security/oclc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oclc-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oclc
- group: company
  title: ''
  type: Blog
  url: https://www.oclc.org/en/news.html
created: '2025-01-08'
description: 'The Discovery API allows you to surface both WorldCat and WorldCat Discovery central index data in search results, including: Materials held by your library and ...'
finops:
- has_sources: false
  method: generated
  name: OCLC Finops
  primary_unit: request
  service_category: API
  slug: oclc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oclc.png
layout: provider
modified: '2026-09-16'
name: OCLC
nav: Providers
network: true
overview: 'OCLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Library, WorldCat, Discovery, and Bibliographic Records.


  OCLC''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: OCLC Plans Pricing
  plan_count: 3
  slug: oclc-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: OCLC Rate Limits
  slug: oclc-rate-limits
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.92
      facet: regulatory
      mean: 18.4
      score: 5.6
      weight: 0.15
    base: 8.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 7.1
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oclc/oclc-2026-06-20T190605.png
security:
- kind: domain-security
  name: OCLC Domain Security
  slug: oclc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: oclc
tags:
- Library
- WorldCat
- Discovery
- Bibliographic Records
website: https://oclc.org
---
