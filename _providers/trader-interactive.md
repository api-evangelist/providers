---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The TraderOnline REST API is the integration surface behind Trader Interactive's marketplace network. It is an OAuth 2.0 protected, JSON, offset/limit paginated REST API served from api.traderonline.c
  name: TraderOnline (TOL) API
  slug: tol-api
artifact_total: 5
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/traderinteractive/tol-api-php/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.traderinteractive.com/
- group: company
  title: ''
  type: About
  url: https://www.traderinteractive.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.traderinteractive.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.traderinteractive.com/feed/
- group: company
  title: ''
  type: Press
  url: https://www.traderinteractive.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://www.traderinteractive.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.traderinteractive.com/tradertraxxhelp/
- group: start
  title: ''
  type: Login
  url: https://dealers.traderinteractive.com/tradertraxx/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.traderinteractive.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.traderinteractive.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/traderinteractive
- group: build
  href: https://artifacts.apis.io/trader-interactive/packages/trader-interactive-packages.yml
  title: ''
  type: Packages
  url: packages/trader-interactive-packages.yml
- group: build
  href: https://artifacts.apis.io/trader-interactive/packages/trader-interactive-packages.yml
  title: ''
  type: SDKs
  url: packages/trader-interactive-packages.yml
- group: auth
  href: https://artifacts.apis.io/trader-interactive/authentication/trader-interactive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trader-interactive-authentication.yml
- group: design
  href: https://artifacts.apis.io/trader-interactive/conventions/trader-interactive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trader-interactive-conventions.yml
- group: design
  href: https://artifacts.apis.io/trader-interactive/errors/trader-interactive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trader-interactive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trader-interactive/lifecycle/trader-interactive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trader-interactive-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trader-interactive/conformance/trader-interactive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trader-interactive-conformance.yml
- group: operate
  href: https://artifacts.apis.io/trader-interactive/rate-limits/trader-interactive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trader-interactive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trader-interactive/plans/trader-interactive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trader-interactive-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trader-interactive/llms/trader-interactive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trader-interactive-llms.txt
- group: auth
  href: https://artifacts.apis.io/trader-interactive/security/trader-interactive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trader-interactive-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trader-interactive/terms/trader-interactive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trader-interactive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trader-interactive/privacy/trader-interactive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trader-interactive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trader-interactive/eligibility/trader-interactive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trader-interactive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trader-interactive/ai-preferences/trader-interactive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trader-interactive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trader-interactive/data-license/trader-interactive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trader-interactive-data-license.yml
created: '2026-08-30'
description: Trader Interactive is a Norfolk, Virginia digital marketplace and dealer-services company operating a portfolio of vertical vehicle marketplaces — RV Trader, Cycle Trader, ATV Trader, PWC Trader, Snowmobile Trader, Aero Trader, Boatmart, Trade-A-Plane, Commercial Truck Trader, Equipment Trader, Next Truck, Rock & Dirt and Tradequip — alongside the Commercial Web Services and RV Web Services dealer website businesses and Statistical Surveys market research. It reaches over 13 million monthly unique visitors and has been wholly owned by CAR Group (formerly carsales.com Ltd) since 2022. Its integration surface is the TraderOnline (TOL) REST API, served from api.traderonline.com behind AWS API Gateway and consumed by dealers and syndication partners through first-party OAuth 2.0 client-credentials clients that Trader Interactive publishes as open source on GitHub, Packagist and npm. There is no public developer portal, no published API reference, and no machine-readable specification.
image: https://www.traderinteractive.com/wp-content/uploads/2026/08/TI-favicon.png
layout: provider
modified: '2026-08-30'
name: Trader Interactive
nav: Providers
network: true
overview: 'Trader Interactive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Classifieds, Automotive, and Power-Sports.


  Trader Interactive''s developer surface includes engineering blog, support, authentication, and 25 more developer resources.'
plans:
- name: Trader Interactive Plans Pricing
  plan_count: 0
  slug: trader-interactive-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Trader Interactive Rate Limits
  slug: trader-interactive-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 22.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.83
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 22.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trader-interactive/trader-interactive-2026-09-02T164055.png
security:
- kind: authentication
  name: Trader Interactive Authentication
  slug: trader-interactive-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Trader Interactive Domain Security
  slug: trader-interactive-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trader-interactive
tags:
- Company
- Marketplace
- Classifieds
- Automotive
- Power-Sports
- Recreational Vehicles
- Commercial Trucks
- Heavy Equipment
- Dealer Services
- Digital Advertising
- Vehicle Listings
- Media
website: https://www.traderinteractive.com/
---
