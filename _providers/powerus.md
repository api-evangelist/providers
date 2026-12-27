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
- group: company
  title: ''
  type: Blog
  url: https://powerus.de/fachkraefte/blog
- group: company
  title: ''
  type: Website
  url: https://powerus.de/
- group: start
  title: ''
  type: Login
  url: https://partner.powerus.de/login
- group: auth
  href: https://artifacts.apis.io/powerus/security/powerus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerus-domain-security.yml
created: '2026-07-17'
description: PowerUs is Germany's largest job platform for skilled trades and crafts, connecting tradespeople (electricians, plumbers, roofers, metalworkers, mechanics and more) with employers across construction, electrical and mechanical industries. The platform offers automated job matching based on location, salary and working conditions, one-click applications without cover letters, direct employer-to-worker discovery, and native iOS and Android apps. PowerUs reports 250,000+ registered skilled workers and 6,000+ open positions. It is a consumer/employer marketplace product and does not currently expose a public developer API, developer portal, or OpenAPI-described API surface; its api.powerus.de and docs.powerus.de hosts are private/internal (docs gated behind Cloudflare Access). Backed by General Catalyst and HV Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/powerus.png
layout: provider
modified: '2026-10-06'
name: Powerus
nav: Providers
network: true
overview: 'Powerus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Marketplace, and Skilled Trades.


  Powerus'' developer surface includes engineering blog and 3 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.32
      facet: regulatory
      mean: 18.8
      score: 3.3
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/powerus/powerus-2026-09-02T151849.png
security:
- kind: domain-security
  name: Powerus Domain Security
  slug: powerus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: powerus
tags:
- Company
- Job
- Recruiting
- Marketplace
- Skilled Trades
- Employment
- Human Resources
- Germany
website: https://powerus.de/
---
