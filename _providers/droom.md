---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/droom/plans/droom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/droom-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/droom/conformance/droom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/droom-conformance.yml
- group: other
  href: https://artifacts.apis.io/droom/hosts/droom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/droom-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://droom.in/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://droom.in/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://droom.in/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://droom.in/news
- group: start
  title: ''
  type: Login
  url: https://droom.in/user/login
- group: docs
  title: ''
  type: Documentation
  url: https://droom.in/guides
- group: company
  title: ''
  type: Blog
  url: https://blog.droom.in/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/droom/security/droom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/droom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://droom.in/
coverage:
  checked: '2026-11-30'
  detail: No public OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract discovered despite documentation pages.
  evidence:
  - status: 0
    url: https://api.droom.in/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Droom is an automotive e‑commerce platform based in India that enables users to buy, sell, rent, and exchange new and used vehicles, including cars, bikes, scooters, and even planes. It offers services such as vehicle valuation, history reports, financing, insurance, and after‑sales support, serving over 580,000 vehicles sold and millions of listings across more than a thousand cities.
image: https://cdn1.acedms.com/photos/images/web/promotions/fb-og/droom.png
layout: provider
modified: '2026-11-30'
name: Droom
nav: Providers
network: true
overview: 'Droom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Marketplace, E-Commerce, Vehicles, and India.


  Droom''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Droom Plans Pricing
  plan_count: 2
  slug: droom-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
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
  previous_composite: 19.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Droom Domain Security
  slug: droom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: droom
tags:
- Automotive
- Marketplace
- E-Commerce
- Vehicles
- India
website: https://droom.in/
---
