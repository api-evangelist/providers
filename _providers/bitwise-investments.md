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
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bitwise index, ETF, and fund data API — crypto asset prices, index values, and index methodologies. Authentication uses an Authorization header; API keys are issued on request via api@bitwiseinvestmen
  name: Bitwise API
  slug: bitwise-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/bitwise-investments/security/bitwise-investments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitwise-investments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitwiseinvestments.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bitwiseinvestments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bitwiseinvestments.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bitwiseinvestments.com/
- group: build
  title: ''
  type: Postman
  url: https://developers.bitwiseinvestments.com/
- group: company
  title: ''
  type: Blog
  url: https://bitwiseinvestments.com/crypto-market-insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitwise-invest
- group: start
  title: ''
  type: SignUp
  url: https://experts.bitwiseinvestments.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.bitwiseinvestments.com/investor-portal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitwiseinvestments.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitwiseinvestments.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bitwiseinvestments.com/
- group: auth
  href: https://artifacts.apis.io/bitwise-investments/authentication/bitwise-investments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitwise-investments-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitwise-investments/lifecycle/bitwise-investments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitwise-investments-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/bitwise-investments/terms/bitwise-investments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitwise-investments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitwise-investments/privacy/bitwise-investments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitwise-investments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitwise-investments/eligibility/bitwise-investments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitwise-investments-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bitwise-investments/data-license/bitwise-investments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitwise-investments-data-license.yml
created: '2026-07-17'
description: Bitwise Asset Management is one of the world's largest crypto asset managers, founded in 2017 and managing roughly $9 billion in client assets across more than 70 investment products — including crypto index funds, ETFs (such as the Bitwise 10 Crypto Index ETF, BITW, and the Bitwise Bitcoin ETF, BITB), separately managed accounts, private funds, hedge fund strategies, and staking. Bitwise serves thousands of financial advisors, RIAs, family offices, and institutional investors, bridging crypto and traditional finance. The Bitwise API (developers.bitwiseinvestments.com) exposes Bitwise index, ETF, and fund data — crypto asset prices, index values, and methodologies — to partners; access uses an Authorization header with API keys issued on request (api@bitwiseinvestments.com).
image: https://www.datocms-assets.com/62087/1674679915-insights.png?auto=format&fit=max&w=1200
layout: provider
modified: '2026-07-18'
name: Bitwise Investments
nav: Providers
network: true
overview: 'Bitwise Investments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Asset Management, ETFs, and Index Funds.


  Bitwise Investments'' developer surface includes documentation, API reference, engineering blog, signup flow, authentication, and 14 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 20.6
      score: 20.7
      weight: 0.15
    base: 26.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 26.0
  provenance: null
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
screenshot: https://apis.io/screenshots/bitwise-investments/bitwise-investments-2026-07-25T203216.png
security:
- kind: authentication
  name: Bitwise Investments Authentication
  slug: bitwise-investments-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bitwise Investments Domain Security
  slug: bitwise-investments-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitwise-investments
tags:
- Company
- Cryptocurrency
- Asset Management
- ETFs
- Index Funds
- Market Data
- Financial Services
- Investment Management
website: https://bitwiseinvestments.com
---
