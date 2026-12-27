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
  type: Website
  url: https://regular.eu/
- group: company
  title: ''
  type: Blog
  url: https://www.regular.eu/blog
- group: operate
  title: ''
  type: Support
  url: https://support-regular.zendesk.com/hc/fr
- group: start
  title: ''
  type: SignUp
  url: https://app.regular.eu/signup
- group: start
  title: ''
  type: Login
  url: https://app.regular.eu/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.regular.eu/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.regular.eu/mention-legales
- group: auth
  href: https://artifacts.apis.io/regular-finance/security/regular-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regular-finance-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/regular-finance/terms/regular-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/regular-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/regular-finance/privacy/regular-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/regular-finance-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/regular-finance/data-license/regular-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/regular-finance-data-license.yml
created: '2026-07-17'
description: Regular Finance (Regular) is a French fintech offering a consumer digital-asset yield account. Customers deposit euros by bank transfer and earn roughly 5.50% annual interest paid daily, backed by regulated stablecoins such as EURC and USDC placed into on-chain liquidity pools and yield protocols. Withdrawals are free at any time and no crypto knowledge is required. Regular is a Techstars-backed company headquartered in France; the product is entirely consumer-facing (web and mobile app at app.regular.eu) and publishes no public developer API, SDK, MCP server, or technical documentation surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regular-finance.png
layout: provider
modified: '2026-07-21'
name: Regular Finance
nav: Providers
network: true
overview: 'Regular Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Fintech, Stablecoins, and Digital Assets.


  Regular Finance''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/regular-finance/regular-finance-2026-09-02T153250.png
security:
- kind: domain-security
  name: Regular Finance Domain Security
  slug: regular-finance-domain-security
  summary_line: TLSv1.2 · DMARC
slug: regular-finance
tags:
- Company
- Finance
- Fintech
- Stablecoins
- Digital Assets
- Yield
- Savings
- Cryptocurrency
- France
website: https://regular.eu/
---
