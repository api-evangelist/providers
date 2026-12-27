---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST programmatic interface to ASX Online's Market Information Application (Information Services), letting subscribers test connectivity, test token authentication, list the files of a subscribed prod
  name: ASX Market Information Application (MIA) REST API
  slug: asx-market-information-application-mia-rest-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/asx/plans/asx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asx-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/asx/conventions/asx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/asx-conventions.yml
- group: auth
  href: https://artifacts.apis.io/asx/authentication/asx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asx-authentication.yml
- group: design
  href: https://artifacts.apis.io/asx/lifecycle/asx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/asx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/asx/errors/asx-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/asx-error-codes.yml
- group: other
  href: https://artifacts.apis.io/asx/hosts/asx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asx-hosts.yml
- group: other
  href: https://artifacts.apis.io/asx/vendors/asx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asx-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.asx.com.au/blog/investor-update/2026/the-rise-of-young-women-investors-nine-top-tips-for-getting-started
- group: auth
  href: https://artifacts.apis.io/asx/security/asx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asx.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.asx.com.au/connectivity-and-data/information-services
- group: docs
  title: ''
  type: Documentation
  url: https://asxonline.com/public/documents/asxonline-information-services-user-guide.html
- group: docs
  title: ''
  type: APIReference
  url: https://asxonline.com/content/asxonline/public/documents/market-information-application--mia----rest-programmatic-interfa.html
- group: operate
  title: ''
  type: Support
  url: https://www.asx.com.au/about/contact-asx
- group: company
  title: ''
  type: Blog
  url: https://www.asx.com.au/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asx
- group: operate
  title: ''
  type: StatusPage
  url: https://www.asx.com.au/content/asx/home/markets/market-resources/system-status.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.asx.com.au/issuers/issuer-services/pricing-calculator
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asx.com.au/content/asx/home/legals/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asx.com.au/legals/privacy-statement
- group: commercial
  href: https://artifacts.apis.io/asx/terms/asx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asx/privacy/asx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asx/eligibility/asx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asx/ai-preferences/asx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/asx/data-license/asx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asx-data-license.yml
created: '2026-10-21'
description: ASX Limited (ABN 98 008 624 691) operates the Australian Securities Exchange, Australia's primary securities exchange. The ASX Group's activities span primary and secondary market services, including capital formation and hedging, trading and price discovery, clearing and settlement, and connectivity and market data. Through ASX Information Services (ASX Online) it licenses price, reference, benchmark and company-announcement data to subscribers, with a documented REST programmatic interface and Java downloader for the Market Information Application.
image: https://www.asx.com.au/content/asx/home.thumb.1000.1000.png
layout: provider
modified: '2026-10-21'
name: ASX
nav: Providers
network: true
overview: 'ASX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stock Exchange, Financial Markets, Market Data, and Clearing and Settlement.


  ASX''s developer surface includes authentication, getting-started guide, documentation, API reference, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: ASX Plans Pricing
  plan_count: 5
  slug: asx-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: ASX Rate Limits
  slug: asx-rate-limits
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 20.6
      score: 20.7
      weight: 0.15
    base: 33.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.46
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asx/asx-2026-11-03T121234.png
security:
- kind: authentication
  name: ASX Authentication
  slug: asx-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ASX Domain Security
  slug: asx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asx
tags:
- Company
- Stock Exchange
- Financial Markets
- Market Data
- Clearing and Settlement
- Trading
- Australia
website: https://www.asx.com.au/
---
