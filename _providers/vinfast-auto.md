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
  href: https://artifacts.apis.io/vinfast-auto/hosts/vinfast-auto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vinfast-auto-hosts.yml
- group: other
  href: https://artifacts.apis.io/vinfast-auto/vendors/vinfast-auto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vinfast-auto-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vinfast-auto/security/vinfast-auto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinfast-auto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vinfastauto.us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vinfastauto.us/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vinfastauto.us/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://vinfastauto.us/newsroom
coverage:
  checked: '2026-12-15'
  detail: No public API documentation or machine‑readable contract was found on the provider's website or subdomains.
  evidence:
  - status: 200
    url: https://vinfastauto.us
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: VinFast Auto is a Vietnamese automotive manufacturer focused on electric vehicles, offering a range of electric cars, e‑bikes, and related services in the United States. The company’s website provides information on its vehicle lineup, dealer locations, financing options, after‑sales support, and corporate initiatives, including sustainability and global expansion. VinFast emphasizes innovative electric mobility solutions and aims to deliver affordable, high‑quality EVs to consumers.
layout: provider
modified: '2026-12-14'
name: Vinfast Auto
nav: Providers
network: true
overview: 'Vinfast Auto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Vehicles, Auto Financing, Retail Bonus Cash, E-Bikes, and US Market.


  Vinfast Auto''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vinfast Auto Domain Security
  slug: vinfast-auto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vinfast-auto
tags:
- Electric Vehicles
- Auto Financing
- Retail Bonus Cash
- E-Bikes
- US Market
website: https://vinfastauto.us
---
