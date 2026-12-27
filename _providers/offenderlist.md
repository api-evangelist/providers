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
- description: OffenderList provides security and information-focused organizations API access, batch requests, remote access, and internal access to a national sex offender database.
  name: OffenderList
  slug: offenderlist
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/offenderlist/plans/offenderlist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/offenderlist-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/offenderlist/rate-limits/offenderlist-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/offenderlist-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/offenderlist/finops/offenderlist-finops.yml
  title: ''
  type: FinOps
  url: finops/offenderlist-finops.yml
- group: auth
  href: https://artifacts.apis.io/offenderlist/security/offenderlist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offenderlist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://offenderlist.us/
- group: company
  title: ''
  type: Blog
  url: https://offenderlist.us/feed/
created: '2024-11-13'
description: OffenderList is a comprehensive online platform that provides information about individuals who have been convicted of criminal offenses. The website allows users to search for offenders based on various criteria such as name, location, or offense type. OffenderList provides important details about each offender, including their mugshot, charges, conviction date, and sentence length. OffenderList provides security and information-focused organizations API access, batch requests, remote access, and internal access to a national sex offender database.
finops:
- has_sources: false
  method: generated
  name: OffenderList Finops
  primary_unit: request
  service_category: API
  slug: offenderlist-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/offenderlist.png
layout: provider
modified: '2026-04-28'
name: OffenderList
nav: Providers
network: true
overview: 'OffenderList is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sex Offenders, Public Safety, and Criminal Records.


  OffenderList''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: OffenderList Plans Pricing
  plan_count: 3
  slug: offenderlist-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: OffenderList Rate Limits
  slug: offenderlist-rate-limits
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/offenderlist/offenderlist-2026-06-20T190626.png
security:
- kind: domain-security
  name: OffenderList Domain Security
  slug: offenderlist-domain-security
  summary_line: TLSv1.3 · DMARC
slug: offenderlist
tags:
- Sex Offenders
- Public Safety
- Criminal Records
website: https://offenderlist.us/
---
