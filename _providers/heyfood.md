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
  href: https://artifacts.apis.io/heyfood/hosts/heyfood-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyfood-hosts.yml
- group: auth
  href: https://artifacts.apis.io/heyfood/security/heyfood-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyfood-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyfood.africa/
- group: company
  title: ''
  type: Blog
  url: https://heyfood.medium.com/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.heyfood.africa/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.heyfood.africa/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyfood.africa/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyfood.africa/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heyfood
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/HeyfoodAfrica
created: '2026-12-16'
description: Heyfood is a Nigerian food delivery platform operated by Hey Technologies Limited. Customers order meals from restaurants, local favorites and online vendors through its iOS and Android apps or the web, with service in cities including Ibadan, Abuja and Lagos. Merchants sign up their stores through a web dashboard for order management, automatic payouts to their bank accounts and QR-code dine-in ordering, and riders can join to deliver orders and earn. No public developer API or API documentation is advertised on its site.
image: https://heyfood.africa/icons/favicon.ico
layout: provider
modified: '2026-12-16'
name: Heyfood
nav: Providers
network: true
overview: 'Heyfood is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Restaurant, Marketplace, and Logistics.


  Heyfood''s developer surface includes engineering blog, signup flow, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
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
  name: Heyfood Domain Security
  slug: heyfood-domain-security
  summary_line: TLSv1.3 · DMARC
slug: heyfood
tags:
- Company
- Food Delivery
- Restaurant
- Marketplace
- Logistics
- Nigeria
- Africa
website: https://heyfood.africa/
---
