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
- group: company
  title: ''
  type: BlogRSS
  url: https://vestedfinance.com/feed/
- group: auth
  href: https://artifacts.apis.io/vested/security/vested-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vested-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vestedfinance.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.vestedfinance.com/
- group: operate
  title: ''
  type: Support
  url: https://support.vestedfinance.com/portal/en/home
- group: company
  title: ''
  type: Blog
  url: https://vestedfinance.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://vestedfinance.com/in/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.vestedfinance.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.vestedfinance.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vestedfinance.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vestedfinance.com/legal/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://vestedfinance.com/our-story/
- group: commercial
  href: https://artifacts.apis.io/vested/terms/vested-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vested-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vested/privacy/vested-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vested-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vested/eligibility/vested-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vested-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vested/ai-preferences/vested-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vested-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vested/data-license/vested-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vested-data-license.yml
created: '2026-07-17'
description: Vested Finance is an investment platform that enables Indian residents to build globally diversified portfolios by investing in US markets. It provides access to 10,000+ US stocks and 2,000+ ETFs, professionally managed portfolios (Vests), global mutual funds spanning 50+ countries, and private-market opportunities, alongside INR-to-USD remittance handling and US tax-reporting tools for Indian investors. Vested also operates a login-gated Partner API developer portal at developer.vestedfinance.com that exposes its brokerage and investing capabilities to partners. The company was originally surfaced as a portfolio company of Techstars and is profiled in the API Evangelist network.
image: https://developer.vestedfinance.com/assets/images/logo-light.svg
layout: provider
modified: '2026-10-06'
name: Vested
nav: Providers
network: true
overview: 'Vested is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Investing, and Stocks.


  Vested''s developer surface includes support, engineering blog, pricing, signup flow, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vested/vested-2026-09-02T165827.png
security:
- kind: domain-security
  name: Vested Domain Security
  slug: vested-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vested
tags:
- Company
- Financial Services
- Fintech
- Investing
- Stocks
- ETFs
- Wealth Management
- Brokerage
- India
- US Markets
website: https://vestedfinance.com/
---
