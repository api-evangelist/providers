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
- group: auth
  href: https://artifacts.apis.io/hodl-media/security/hodl-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hodl-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hodl.mobi
- group: operate
  title: ''
  type: Support
  url: https://flashratings.helpshift.com/a/hodl
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hodl.mobi/privacy.htm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hodl.mobi/terms.htm
- group: commercial
  href: https://artifacts.apis.io/hodl-media/terms/hodl-media-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hodl-media-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hodl-media/privacy/hodl-media-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hodl-media-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hodl-media/eligibility/hodl-media-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hodl-media-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hodl-media/ai-preferences/hodl-media-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hodl-media-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hodl-media/data-license/hodl-media-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hodl-media-data-license.yml
created: '2026-07-17'
description: HODL Media (hodl.mobi) is the maker of HODL Real-Time Cryptocurrency, a consumer mobile application for iOS and Android that tracks cryptocurrency and stock market prices in real time. The app aggregates pricing from 180+ global exchanges, offers customizable charting with technical indicators, price alerts and bracket management, portfolio tracking with exchange and wallet synchronization (Coinbase Pro, Binance, Ethereum wallets), aggregated news and social feeds, and stock market data from NYSE and NASDAQ. It is a portfolio company of 500 Global. As of this profile HODL Media publishes no public API, SDK, developer portal, or programmatic documentation; this repo is maintained as an API Evangelist network lead.
image: https://www.hodl.mobi/icon.png
layout: provider
modified: '2026-07-19'
name: HODL Media
nav: Providers
network: true
overview: 'HODL Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Stocks, Market Data, and Portfolio Tracking.


  HODL Media''s developer surface includes support and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 20.6
      score: 13.3
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hodl-media/hodl-media-2026-07-25T221314.png
security:
- kind: domain-security
  name: HODL Media Domain Security
  slug: hodl-media-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hodl-media
tags:
- Company
- Cryptocurrency
- Stocks
- Market Data
- Portfolio Tracking
- Mobile App
- Finance
website: https://hodl.mobi
---
