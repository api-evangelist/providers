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
  type: Blog
  url: https://stockbit.com/blog
- group: company
  title: ''
  type: Website
  url: https://stockbit.com
- group: company
  title: ''
  type: About
  url: https://stockbit.com/about
- group: operate
  title: ''
  type: Support
  url: https://help.stockbit.com/id/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.stockbit.com/id/
- group: operate
  title: ''
  type: Contact
  url: https://stockbit.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stockbit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stockbit.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stockbit
- group: auth
  href: https://artifacts.apis.io/stockbit/security/stockbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockbit-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/stockbit/terms/stockbit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stockbit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stockbit/privacy/stockbit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stockbit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stockbit/eligibility/stockbit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stockbit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stockbit/ai-preferences/stockbit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stockbit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stockbit/data-license/stockbit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stockbit-data-license.yml
created: '2026-07-17'
description: Stockbit (PT Stockbit Sekuritas Digital) is an Indonesian retail-investing platform and social community for the Indonesia Stock Exchange (IDX), letting members discuss, analyze, and trade stocks with real-time market data, fundamentals, trading ideas, news, and sentiment. The product is delivered as consumer iOS and Android apps plus a web experience, with a separate crypto brand (Stockbit Crypto). It was surfaced as a portfolio company of 500 Global. As of this enrichment pass Stockbit publishes no public developer API, developer portal, OpenAPI/Swagger definition, SDK, or .well-known discovery surface — the profile is maintained as a consumer-app company record rather than an API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stockbit.png
layout: provider
modified: '2026-10-06'
name: Stockbit
nav: Providers
network: true
overview: 'Stockbit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Stock Trading, and Brokerage.


  Stockbit''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stockbit/stockbit-2026-09-02T160913.png
security:
- kind: domain-security
  name: Stockbit Domain Security
  slug: stockbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stockbit
tags:
- Company
- Fintech
- Investing
- Stock Trading
- Brokerage
- Indonesia
- Financial Services
- Cryptocurrency
website: https://stockbit.com
---
