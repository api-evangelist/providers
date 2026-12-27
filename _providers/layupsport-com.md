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
- description: LayUp provides a platform to search and book sports facility slots; however no machine‑readable API contract is published.
  name: LayUp API
  slug: layup-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/layupsport-com/hosts/layupsport-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layupsport-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/layupsport-com/vendors/layupsport-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/layupsport-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/layupsport-com/security/layupsport-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layupsport-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layupsport.com/
- group: company
  title: ''
  type: Blog
  url: https://www.layupsport.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.layupsport.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.layupsport.com/privacy
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found despite probing known hosts.
  evidence:
  - status: no-response
    url: https://api.layupsport.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LayUp is a London‑based platform that aggregates live availability of sports facilities—including tennis, padel, football, swimming and squash—across dozens of venues. Users can search, compare and book slots through the venue’s own booking pages, while LayUp provides a single real‑time search interface without charging booking fees.
image: https://www.layupsport.com/og-default.png
layout: provider
modified: '2026-11-15'
name: LayUp
nav: Providers
network: true
overview: 'LayUp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sports Booking, Venue Search, Live Availability, Tennis, and Padel.


  LayUp''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/layupsport-com/layupsport-com-2026-12-08T224056.png
security:
- kind: domain-security
  name: LayUp Domain Security
  slug: layupsport-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: layupsport-com
tags:
- Sports Booking
- Venue Search
- Live Availability
- Tennis
- Padel
- Football
- Swimming
- Squash
website: https://layupsport.com/
---
