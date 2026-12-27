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
  href: https://artifacts.apis.io/theaa/hosts/theaa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theaa-hosts.yml
- group: other
  href: https://artifacts.apis.io/theaa/vendors/theaa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theaa-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theaa.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.theaa.com/car-insurance/help
- group: auth
  title: ''
  type: Security
  url: https://www.theaa.com/driving-advice/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theaa.com/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.theaa.com/media/the-aa/pdf/modern-slavery-act-statement-2026.pdf
- group: start
  title: ''
  type: Login
  url: https://auth.theaa.com/login/
- group: auth
  href: https://artifacts.apis.io/theaa/security/theaa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theaa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theaa.com
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contracts were found on api.theaa.com or related hosts.
  evidence:
  - status: 0
    url: https://api.theaa.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: The AA (Automobile Association) is a UK‑based motoring and insurance organisation offering breakdown cover, car, home and travel insurance, route planning, and a range of member services. It operates a large network of patrols, approved garages and digital tools such as a mobile app, providing 24/7 assistance, claims handling and financial products to individuals and businesses across the United Kingdom.
layout: provider
modified: '2026-12-14'
name: The AA
nav: Providers
network: true
overview: 'The AA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Motoring, Insurance, United Kingdom, and Transportation.


  The AA''s developer surface includes support and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 16.6
      score: 15.4
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 46.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The AA Domain Security
  slug: theaa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theaa
tags:
- Company
- Motoring
- Insurance
- United Kingdom
- Transportation
website: https://theaa.com
---
