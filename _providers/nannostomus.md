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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: The Nannostomus Sex Offender API enables search of 771k+ offender records by state and name across all 50 U.S. states and 14 territories. Records are updated monthly with per-state change reporting an
  name: Nannostomus Sex Offender API
  slug: nannostomus
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/nannostomus/plans/nannostomus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nannostomus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nannostomus/rate-limits/nannostomus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nannostomus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nannostomus/finops/nannostomus-finops.yml
  title: ''
  type: FinOps
  url: finops/nannostomus-finops.yml
- group: auth
  href: https://artifacts.apis.io/nannostomus/security/nannostomus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nannostomus-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/intsurfing
- group: company
  title: ''
  type: Website
  url: https://www.nannostomus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nannostomus.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nannostomus.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.nannostomus.com/contact/
created: '2024-11-13'
description: Nannostomus provides a sex offender search API covering 771k+ offender records across all 50 U.S. states and 14 territories. It supports search by state and name, with monthly per-state record updates, deduplication, and 99.9% uptime backed by cloud infrastructure. A free tier covers up to 100 requests per month with tiered pay-as-you-go pricing beyond that.
finops:
- has_sources: false
  method: generated
  name: Nannostomus Finops
  primary_unit: request
  service_category: API
  slug: nannostomus-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nannostomus.png
layout: provider
modified: '2026-04-28'
name: Nannostomus
nav: Providers
network: true
overview: 'Nannostomus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public Safety, Sex Offenders, Government, Search, and Records.


  Nannostomus'' developer surface includes documentation, pricing, support, and 6 more developer resources.'
plans:
- name: Nannostomus Plans Pricing
  plan_count: 3
  slug: nannostomus-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Nannostomus Rate Limits
  slug: nannostomus-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 13.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nannostomus/nannostomus-2026-06-20T185936.png
security:
- kind: domain-security
  name: Nannostomus Domain Security
  slug: nannostomus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nannostomus
tags:
- Public Safety
- Sex Offenders
- Government
- Search
- Records
website: https://www.nannostomus.com/
---
