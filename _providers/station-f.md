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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/station-f/hosts/station-f-hosts.yml
  title: ''
  type: Hosts
  url: hosts/station-f-hosts.yml
- group: other
  href: https://artifacts.apis.io/station-f/vendors/station-f-vendors.yml
  title: ''
  type: Vendors
  url: vendors/station-f-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stationf
- group: auth
  href: https://artifacts.apis.io/station-f/security/station-f-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/station-f-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stationf.co/
- group: company
  title: ''
  type: Newsroom
  url: https://stationf.co/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stationf.co/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stationf.co/terms
- group: operate
  title: ''
  type: Support
  url: https://stationf.co/contact
coverage:
  checked: '2026-11-24'
  detail: stationf.co is a Next.js campus site (programs, events, jobs, news) with no developer, API or docs section; /llms.txt, /openapi.json and /api return 404 and api.stationf.co does not resolve.
  evidence:
  - status: 200
    url: https://stationf.co/
  - status: 404
    url: https://stationf.co/api
  - status: 404
    url: https://stationf.co/openapi.json
  - status: 404
    url: https://stationf.co/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Station F is a startup campus in Paris (13th arrondissement) that hosts startup programs run by partner companies and its own in-house programs, alongside event spaces, a jobs board (jobs.stationf.co), co-living for founders (Flatmates) and the Future 40 growth-stage cohort. It publishes no public API, developer portal or machine-readable contract.
image: https://stationf.co/apple-icon.png
layout: provider
modified: '2026-11-24'
name: Station F
nav: Providers
network: true
overview: 'Station F is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Startups, Incubators, Accelerator, and Co-Working.


  Station F''s developer surface includes support and 8 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.3
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Station F Domain Security
  slug: station-f-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: station-f
tags:
- Company
- Startups
- Incubators
- Accelerator
- Co-Working
- Event
- France
website: https://stationf.co/
---
