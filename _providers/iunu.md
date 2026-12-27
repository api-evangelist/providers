---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for IUNU platform providing agricultural data and management operations.
  name: IUNU API
  slug: iunu-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/iunu/conventions/iunu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iunu-conventions.yml
- group: auth
  href: https://artifacts.apis.io/iunu/authentication/iunu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iunu-authentication.yml
- group: other
  href: https://artifacts.apis.io/iunu/hosts/iunu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iunu-hosts.yml
- group: other
  href: https://artifacts.apis.io/iunu/vendors/iunu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iunu-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.iunu.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iunu.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://iunu.com/newsroom
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.iunu.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.iunu.com/
- group: auth
  href: https://artifacts.apis.io/iunu/security/iunu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iunu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iunu.com/
created: '2026-12-04'
description: IUNU is a Seattle‑based ag‑tech company founded in 2013 that builds autonomous, data‑driven platforms for controlled environment agriculture. Their mission is to make real food accessible by increasing greenhouse productivity, profitability and resilience through AI‑powered monitoring, robotics and the Luna suite of solutions for growers, investors and C‑suite stakeholders.
image: https://cdn.prod.website-files.com/649bf3e706749d63843402eb/6812782420a10100d4509cf9_IUNU%20Logo.png
layout: provider
modified: '2026-12-04'
name: IUNU
nav: Providers
network: true
overview: 'IUNU is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Greenhouse, Artificial Intelligence, Computer Vision, and Data Analytics.


  IUNU''s developer surface includes authentication, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.56
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iunu/iunu-2026-12-08T221436.png
security:
- kind: authentication
  name: IUNU Authentication
  slug: iunu-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: IUNU Domain Security
  slug: iunu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iunu
tags:
- Agriculture
- Greenhouse
- Artificial Intelligence
- Computer Vision
- Data Analytics
website: https://iunu.com/
---
