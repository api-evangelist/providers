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
  - scopes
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
api_count: 4
apis:
- description: Real-time datafeeds (OMD-C SS, SP, SF tiers) for all securities traded on the Stock Exchange of Hong Kong, published in a proprietary binary message format over one-to-many IP multicast/UDP for high t
  name: HKEX Orion Market Data Platform - Securities Market (OMD-C)
  slug: hkex-orion-market-data-securities-omd-c
- description: Real-time datafeeds (OMD-D DS, DP, DF tiers) for futures and options traded on the Hong Kong Futures Exchange, delivered in binary format over IP multicast/UDP with separate channel sets for stock opt
  name: HKEX Orion Market Data Platform - Derivatives Market (OMD-D)
  slug: hkex-orion-market-data-derivatives-omd-d
- description: Web-based storefront for HKEX historical and reference data straight from the exchange - historical full order book tick data for securities and derivatives (CSV), CCASS shareholding data, and securit
  name: HKEX Data Marketplace Historical Data
  slug: hkex-data-marketplace-historical-data
- description: The FINI (Fast Interface for New Issuance) API Gateway offers RESTful JSON endpoints (e.g. GET /api/ipos/list/v1, GET /api/ipos/refdata/v1) for market participants to automate IPO workflows - IPO refe
  name: HKEX FINI API
  slug: hkex-fini-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/hkex/authentication/hkex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hkex-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hkex/scopes/hkex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hkex-scopes.yml
- group: design
  href: https://artifacts.apis.io/hkex/conventions/hkex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hkex-conventions.yml
- group: design
  href: https://artifacts.apis.io/hkex/errors/hkex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hkex-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/hkex/rate-limits/hkex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hkex-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/hkex/changelog/hkex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hkex-changelog.yml
- group: design
  href: https://artifacts.apis.io/hkex/lifecycle/hkex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hkex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hkex/conformance/hkex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hkex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hkex/llms/hkex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hkex-llms.txt
- group: agent
  href: https://artifacts.apis.io/hkex/well-known/hkex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hkex-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hkex/security/hkex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hkex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hkex.com.hk/
- group: start
  title: ''
  type: Portal
  url: https://data.hkex.com.hk/catalog
- group: docs
  title: ''
  type: Documentation
  url: https://www.hkex.com.hk/Services/Market-Data-Services?sc_lang=en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hkex
- group: company
  title: ''
  type: Blog
  url: https://www.hkexgroup.com/Media-Centre/Insight?sc_lang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hkex.com.hk/Services/Rules-and-Forms-and-Fees/Fees/Overview?sc_lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hkex.com.hk/Global/Exchange/Terms-of-Use?sc_lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hkex.com.hk/Global/Exchange/HKEX-Privacy-Notices?sc_lang=en
- group: operate
  title: ''
  type: Support
  url: https://www.hkex.com.hk/Global/Exchange/Contact?sc_lang=en
- group: commercial
  href: https://artifacts.apis.io/hkex/terms/hkex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hkex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hkex/eligibility/hkex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hkex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hkex/ai-preferences/hkex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hkex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hkex/data-license/hkex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hkex-data-license.yml
created: '2026-07-21'
description: HKEX (Hong Kong Exchanges and Clearing Limited, SEHK 388) operates the Stock Exchange of Hong Kong, the Hong Kong Futures Exchange, and their clearing houses, and also owns the London Metal Exchange. As an exchange data arm it sells real-time securities and derivatives market data through the sales-gated HKEX Orion Market Data (OMD) platform - binary multicast datafeeds licensed to vendors and subscribers rather than a self-serve HTTP API - plus historical tick, full order book, and CCASS shareholding reference data through the HKEX Data Marketplace, delivered via SFTP, cloud-to-cloud transfer, and direct download. Its one publicly documented RESTful JSON API is the FINI API Gateway for IPO settlement workflows, restricted to registered market participants using OAuth 2.0 JWT credentials.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hkex.png
layout: provider
modified: '2026-07-22'
name: HKEX
nav: Providers
network: true
overview: 'HKEX is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Stocks, Derivatives, and Exchange.


  HKEX''s developer surface includes authentication, changelog, developer portal, documentation, engineering blog, pricing, support, and 17 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 2
  name: HKEX Rate Limits
  slug: hkex-rate-limits
scopes:
- name: HKEX Scopes
  scope_count: 0
  slug: hkex-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 20.6
      score: 33.9
      weight: 0.15
    base: 28.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 62.5
    operational_transparency: 33.3
  previous_composite: 30.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hkex/hkex-2026-07-22T202427.png
security:
- kind: authentication
  name: HKEX Authentication
  slug: hkex-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: HKEX Domain Security
  slug: hkex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hkex
tags:
- Finance
- Market Data
- Stocks
- Derivatives
- Exchange
- Real-Time
- Historical Data
- Order Book
- Reference Data
- IPO
website: https://www.hkex.com.hk/
---
