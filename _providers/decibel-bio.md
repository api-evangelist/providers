---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real-time trait delivery platform for crops, enabling growers to apply new genetic traits via foliar spray or seed treatment.
  name: Decibel Bio API
  slug: decibel-bio-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/decibel-bio/hosts/decibel-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/decibel-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/decibel-bio/vendors/decibel-bio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/decibel-bio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.decibel.bio/news
- group: auth
  href: https://artifacts.apis.io/decibel-bio/security/decibel-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decibel-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.decibel.bio
coverage:
  detail: The website renders a JavaScript shell and no machine‑readable API documentation is available.
  evidence:
  - status: 200
    url: https://www.decibel.bio
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-22'
description: Decibel Bio provides a real-time trait delivery platform for crops, enabling growers to apply new genetic traits via foliar spray or seed treatment, accelerating crop improvement 100x faster than traditional breeding. The company aims to help American farmers increase productivity, disease resistance, nutrient uptake, and stress tolerance through programmable plant traits, addressing modern agricultural challenges.
image: http://static1.squarespace.com/static/674f5ca850d1603367537cd7/t/67b7a6522ee7b80fdb53c84a/1740088914561/decibel-shareimage.jpg?format=1500w
layout: provider
modified: '2026-10-22'
name: Decibel Bio
nav: Providers
network: true
overview: Decibel Bio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Biotechnology, and Real-Time Data.
random_paper: 31
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/decibel-bio/decibel-bio-2026-11-03T130401.png
security:
- kind: domain-security
  name: Decibel Bio Domain Security
  slug: decibel-bio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: decibel-bio
tags:
- Company
- Agriculture
- AgTech
- Biotechnology
- Real-Time Data
website: https://www.decibel.bio
---
