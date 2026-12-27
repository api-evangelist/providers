---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.mealticket.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mealticket.com/blog
- group: operate
  title: ''
  type: Support
  url: https://mealticket.my.site.com/helpcenter/s/
- group: operate
  title: ''
  type: HelpCenter
  url: https://mealticket.my.site.com/helpcenter/s/
- group: start
  title: ''
  type: Login
  url: https://login.mealticket.com/
- group: start
  title: ''
  type: Demo
  url: https://www.mealticket.com/get-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mealticket.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mealticket.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/meal-ticket/well-known/meal-ticket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meal-ticket-well-known.yml
- group: auth
  href: https://artifacts.apis.io/meal-ticket/authentication/meal-ticket-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meal-ticket-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meal-ticket/security/meal-ticket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meal-ticket-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/meal-ticket/terms/meal-ticket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meal-ticket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meal-ticket/privacy/meal-ticket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meal-ticket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meal-ticket/eligibility/meal-ticket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meal-ticket-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/meal-ticket/data-license/meal-ticket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meal-ticket-data-license.yml
created: '2026-07-17'
description: Meal Ticket is a Boise, Idaho-based SaaS company (founded 2011) delivering profitability management software for the foodservice supply chain. Its TrackMax+ platform helps food distributors and suppliers manage rebates, allowances, trade programs, payments, and operator-level intelligence at line-item detail, while its MarketMan platform provides AI-powered inventory and food-cost management to 15,000+ restaurant locations across 55+ countries. Meal Ticket serves 100+ distributors and suppliers and processes $40B+ in annual sales and rebate volume. The company operates as a customer-facing SaaS with a single-sign-on login surface (OpenID Connect) but does not publish a public developer API, developer portal, or API documentation.
image: https://cdn.prod.website-files.com/69bb9bea9c683b00952f085d/69bbbd9b487f6dacf569a385_main_logo.svg
layout: provider
modified: '2026-07-20'
name: Meal Ticket
nav: Providers
network: true
overview: 'Meal Ticket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Service, Foodservice Distribution, Restaurant, and Rebate Management.


  Meal Ticket''s developer surface includes engineering blog, support, authentication, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meal-ticket/meal-ticket-2026-08-07T172255.png
security:
- kind: authentication
  name: Meal Ticket Authentication
  slug: meal-ticket-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Meal Ticket Domain Security
  slug: meal-ticket-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: meal-ticket
tags:
- Company
- Food Service
- Foodservice Distribution
- Restaurant
- Rebate Management
- Profitability Management
- Supply Chain
- Software-as-a-Service
website: https://www.mealticket.com/
---
