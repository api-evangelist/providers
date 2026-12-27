---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CryptoNews API Agentic Access
  operation_count: 11
  slug: cryptonews-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://cryptonews-api.com/api/v1
  baseurl_source: declared
  description: Account and reference data
  name: CryptoNews API Account API
  slug: cryptonews-account-api
- baseURL: https://cryptonews-api.com/api/v1
  baseurl_source: declared
  description: News by category or sector
  name: CryptoNews API Categories API
  slug: cryptonews-categories-api
- baseURL: https://cryptonews-api.com/api/v1
  baseurl_source: declared
  description: Curated digest endpoints
  name: CryptoNews API Digest API
  slug: cryptonews-digest-api
- baseURL: https://cryptonews-api.com/api/v1
  baseurl_source: declared
  description: Cryptocurrency news articles aggregated from 50+ sources
  name: CryptoNews API News API
  slug: cryptonews-news-api
- baseURL: https://cryptonews-api.com/api/v1
  baseurl_source: declared
  description: Delayed cryptocurrency pricing data
  name: CryptoNews API Prices API
  slug: cryptonews-prices-api
- baseURL: https://cryptonews-api.com/api/v1
  baseurl_source: declared
  description: Sentiment analysis and statistical summaries
  name: CryptoNews API Sentiment & Stats API
  slug: cryptonews-sentiment-stats-api
- baseURL: https://cryptonews-api.com/api/v1
  baseurl_source: declared
  description: Trending headlines and top mentions
  name: CryptoNews API Trending API
  slug: cryptonews-trending-api
- baseURL: https://cryptonews-api.com/api/v1
  baseurl_source: declared
  description: Large on-chain whale transaction tracking
  name: CryptoNews API Whale Transactions API
  slug: cryptonews-whale-transactions-api
artifact_total: 30
collections:
- collection_type: open
  name: CryptoNews Account API
  slug: open-cryptonews-account-api
- collection_type: open
  name: CryptoNews Account Categories API
  slug: open-cryptonews-categories-api
- collection_type: open
  name: CryptoNews Account Digest API
  slug: open-cryptonews-digest-api
- collection_type: open
  name: CryptoNews Account News API
  slug: open-cryptonews-news-api
- collection_type: open
  name: CryptoNews Account Prices API
  slug: open-cryptonews-prices-api
- collection_type: open
  name: CryptoNews Account Sentiment & Stats API
  slug: open-cryptonews-sentiment-stats-api
- collection_type: open
  name: CryptoNews Account Trending API
  slug: open-cryptonews-trending-api
- collection_type: open
  name: CryptoNews Account Whale Transactions API
  slug: open-cryptonews-whale-transactions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cryptonews-api/overview
- group: agent
  href: https://artifacts.apis.io/cryptonews/agentic-access/cryptonews-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cryptonews-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cryptonews/security/cryptonews-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptonews-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cryptonews/authentication/cryptonews-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cryptonews-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cryptonews-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cryptonews-api.com/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://cryptonews-api.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://cryptonews-api.com/blog
- group: operate
  title: ''
  type: FAQ
  url: https://cryptonews-api.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cryptonews-api.com/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cryptonews-api.com/privacypolicy
- group: other
  title: ''
  type: X
  url: https://x.com/cryptonewsapi
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/cryptonews/refs/heads/main/plans/cryptonews-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/cryptonews/refs/heads/main/rate-limits/cryptonews-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/cryptonews/refs/heads/main/finops/cryptonews-finops.yml
- group: commercial
  href: https://artifacts.apis.io/cryptonews/terms/cryptonews-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cryptonews-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cryptonews/privacy/cryptonews-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cryptonews-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cryptonews/eligibility/cryptonews-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cryptonews-eligibility.yml
created: 2026-06-13
description: REST API aggregating cryptocurrency news, Bitcoin sentiment analysis, and crypto market news from 50+ sources with filtering by currency and time range. Provides AI-powered sentiment analysis, delayed pricing for 600+ coins, whale transaction tracking, and historical data from December 2020.
examples:
- key_count: 3
  name: Get Crypto News
  slug: get-crypto-news
- key_count: 1
  name: Get Ticker Price
  slug: get-ticker-price
- key_count: 2
  name: Get Whale Transactions
  slug: get-whale-transactions
finops:
- has_sources: false
  method: generated
  name: CryptoNews API Finops
  primary_unit: ''
  service_category: ''
  slug: cryptonews-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cryptonews.png
json_schemas:
- name: CryptoNews Article
  property_count: 10
  slug: news-article
- name: Ticker Price
  property_count: 5
  slug: ticker-price
- name: Whale Transaction
  property_count: 9
  slug: whale-transaction
jsonld:
- class_count: 44
  name: Cryptonews Context
  property_count: 5
  slug: cryptonews-context
layout: provider
modified: '2026-06-13'
name: CryptoNews API
nav: Providers
network: true
overview: 'CryptoNews API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Categories API, Digest API, and 5 more. Tagged areas include Cryptocurrency, News, Sentiment Analysis, Bitcoin, and Market Data.


  The CryptoNews API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CryptoNews API''s developer surface includes authentication, documentation, pricing, engineering blog, FAQ, and 13 more developer resources.'
plans:
- name: CryptoNews API Plans Pricing
  plan_count: 4
  slug: cryptonews-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: CryptoNews API Rate Limits
  slug: cryptonews-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CryptoNews API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cryptonews-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 20.6
      score: 21.9
      weight: 0.15
    base: 36.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 9.8
    contract_quality: 60.9
    developer_ergonomics: 22.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cryptonews/cryptonews-2026-06-20T175312.png
security:
- kind: authentication
  name: CryptoNews API Authentication
  slug: cryptonews-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CryptoNews API Domain Security
  slug: cryptonews-domain-security
  summary_line: TLSv1.2
slug: cryptonews
tags:
- Cryptocurrency
- News
- Sentiment Analysis
- Bitcoin
- Market Data
- Whale Transactions
- Crypto Prices
website: https://cryptonews-api.com/
---
