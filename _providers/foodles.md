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
  href: https://artifacts.apis.io/foodles/hosts/foodles-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foodles-hosts.yml
- group: other
  href: https://artifacts.apis.io/foodles/vendors/foodles-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foodles-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foodles.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foodles.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.foodles.com/blog
- group: auth
  href: https://artifacts.apis.io/foodles/security/foodles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foodles-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foodles.com/
coverage:
  checked: '2026-12-02'
  detail: No public machine‑readable API specification was found on Foodles' website or API hosts.
  evidence:
  - status: 200
    url: https://www.foodles.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Foodles is a UK‑based workplace meals platform that designs, prepares and delivers fresh, healthy meals to office environments. Over nine years, they have built a sustainable, gourmet canteen concept, offering a range of dietary options, nutrition‑focused menus and a digital ordering system for employees. Their service aims to improve employee wellbeing, boost productivity and reduce the environmental impact of office catering. Foodles partners with employers to provide flexible subscription plans, catering to diverse workplace sizes and dietary needs.
layout: provider
modified: '2026-12-01'
name: Foodles
nav: Providers
network: true
overview: 'Foodles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Offices, Hotels, Real Estate, Catering, and Smart Fridges.


  Foodles'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.5
  coverage:
    artifact_dirs: 10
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
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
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
screenshot: https://apis.io/screenshots/foodles/foodles-2026-12-08T210349.png
security:
- kind: domain-security
  name: Foodles Domain Security
  slug: foodles-domain-security
  summary_line: TLSv1.3 · HSTS
slug: foodles
tags:
- Offices
- Hotels
- Real Estate
- Catering
- Smart Fridges
- Group Order
- Workplace Meals
website: https://www.foodles.com/
---
