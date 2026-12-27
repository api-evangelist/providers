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
- description: Real-time media intelligence API (no public machine-readable spec discovered)
  name: Drishti API
  slug: drishti-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/getdrishti-in/hosts/getdrishti-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getdrishti-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/getdrishti-in/vendors/getdrishti-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getdrishti-in-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getdrishti.in/home/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getdrishti.in/home/privacy
- group: start
  title: ''
  type: Login
  url: https://www.getdrishti.in/login
- group: company
  title: ''
  type: Blog
  url: https://www.getdrishti.in/home/blog
- group: auth
  href: https://artifacts.apis.io/getdrishti-in/security/getdrishti-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getdrishti-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getdrishti.in/
coverage:
  checked: '2026-11-09'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found on the provider's documented hosts.
  evidence:
  - status: 0
    url: https://api.getdrishti.in/openapi.json
  - status: 200
    url: https://www.getdrishti.in/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Drishti provides real-time media intelligence for Indian public figures and brands, aggregating mentions across news, print, YouTube, X, Instagram and Facebook in regional languages, clustering them into stories and delivering briefings.
image: https://www.getdrishti.in/brand/og-square.png
layout: provider
modified: '2026-11-09'
name: Drishti
nav: Providers
network: true
overview: 'Drishti is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Intelligence, Real-Time, and India.


  Drishti''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/getdrishti-in/getdrishti-in-2026-12-08T212039.png
security:
- kind: domain-security
  name: Drishti Domain Security
  slug: getdrishti-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getdrishti-in
tags:
- Company
- Media
- Intelligence
- Real-Time
- India
- Analytics
website: https://getdrishti.in/
---
