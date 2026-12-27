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
  href: https://artifacts.apis.io/baccarat/hosts/baccarat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baccarat-hosts.yml
- group: other
  href: https://artifacts.apis.io/baccarat/vendors/baccarat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/baccarat-vendors.yml
- group: auth
  href: https://artifacts.apis.io/baccarat/security/baccarat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baccarat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baccarat.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.baccarat.com/en_us/preferences
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.baccarat.com/en_us/policies
coverage:
  checked: '2026-11-24'
  detail: baccarat.com is a consumer crystal storefront and stores.baccarat.com a store locator; no docs host, API reference, spec or developer program was found, api.baccarat.com does not resolve, and stores.baccarat.com/mcp answers 403 with no documentation advertising it.
  evidence:
  - status: 200
    url: https://www.baccarat.com/en_us/
  - status: 200
    url: https://stores.baccarat.com/
  - status: 403
    url: https://stores.baccarat.com/mcp
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Baccarat is the French crystal manufacturer founded in 1764 in Baccarat, Lorraine, making crystal tableware, lighting, jewelry and decorative objects sold through its own boutiques and e-commerce site at baccarat.com. It publishes no public API, developer portal or machine-readable contract; its web presence is a consumer storefront and a store locator.
image: https://www.baccarat.com/on/demandware.static/-/Sites-NORA-Library/default/dw794a87a9/images/Logo.svg
layout: provider
modified: '2026-11-24'
name: Baccarat
nav: Providers
network: true
overview: 'Baccarat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Luxury, Crystal, Retail, and E-Commerce.


  Baccarat''s developer surface includes signup flow and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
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
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Baccarat Domain Security
  slug: baccarat-domain-security
  summary_line: TLSv1.3
slug: baccarat
tags:
- Company
- Luxury
- Crystal
- Retail
- E-Commerce
- France
website: https://baccarat.com/
---
