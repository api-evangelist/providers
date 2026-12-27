---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kaiko Agentic Access
  operation_count: 5
  slug: kaiko-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: REST endpoints for trades, order books, OHLCV, market reference, trade flows, FX rates, and derivatives across 100+ exchanges. Historical depth back to 2014. Authentication via X-Api-Key header.
  name: Kaiko REST API
  slug: rest-api
- description: Real-time crypto market data delivered over gRPC server-streaming. Feeds include tick-level trades, top-of-book (best bid/ask), level-2 order book updates, level-1 aggregations (OHLCV, VWAP), derivati
  name: Kaiko Stream
  slug: stream
- description: On-chain metrics including DEX trades, liquidity, lending markets, and MEV signals across major chains.
  name: Kaiko On-chain API
  slug: on-chain-api
- description: Regulated benchmark crypto indices designed for fund administrators and ETF/ETP issuers.
  name: Kaiko Indices
  slug: indices
- baseURL: https://us.market-api.kaiko.io/v2
  baseurl_source: declared
  description: Canton oracle pricing endpoints.
  name: Kaiko Canton Oracle API
  phrasing_intents:
  - id: getCantonOracleBtcUsdPrice
    intent: Get the BTC-USD oracle price
    question: What is the current BTC-USD price according to the Canton oracle?
  - id: getCantonOracleBtcUsdBrr
    intent: Get the BTC-USD benchmark reference rate
    question: What is the benchmark reference rate for BTC-USD?
  phrasing_ops: 2
  slug: kaiko-canton-oracle-api
- baseURL: https://us.market-api.kaiko.io/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Reference-rate data for Kaiko indices.
  name: Kaiko Index Reference Data API
  phrasing_intents:
  - id: getIndexReferenceRates
    intent: Get reference rates for indices
    question: What reference rates are published for Kaiko indices?
  phrasing_ops: 1
  slug: kaiko-index-reference-data-api
- baseURL: https://us.market-api.kaiko.io/v2
  baseurl_source: declared
  description: Index composition and replication data.
  name: Kaiko Indices API
  phrasing_intents:
  - id: getIndexDigitalAssetRatesComposition
    intent: Get digital asset index composition
    question: What does each digital asset rate index hold?
  phrasing_ops: 1
  slug: kaiko-indices-api
- baseURL: https://us.market-api.kaiko.io/v2
  baseurl_source: declared
  description: Asset supply and market-capitalization rankings.
  name: Kaiko Supply API
  phrasing_intents:
  - id: getTopSupplyAssets
    intent: Get top market-cap rankings
    question: Which assets rank highest by market cap?
  phrasing_ops: 1
  slug: kaiko-supply-api
artifact_total: 27
collections:
- collection_type: postman
  name: Kaiko Market Data REST Canton Oracle API
  slug: postman-kaiko-canton-oracle-api
- collection_type: postman
  name: Kaiko Market Data REST Canton Oracle Index Reference Data API
  slug: postman-kaiko-index-reference-data-api
- collection_type: postman
  name: Kaiko Market Data REST Canton Oracle Indices API
  slug: postman-kaiko-indices-api
- collection_type: postman
  name: Kaiko Market Data REST Canton Oracle Supply API
  slug: postman-kaiko-supply-api
- collection_type: open
  name: Kaiko Market Data REST Canton Oracle API
  slug: open-kaiko-canton-oracle-api
- collection_type: open
  name: Kaiko Market Data REST Canton Oracle Index Reference Data API
  slug: open-kaiko-index-reference-data-api
- collection_type: open
  name: Kaiko Market Data REST Canton Oracle Indices API
  slug: open-kaiko-indices-api
- collection_type: open
  name: Kaiko Market Data REST Canton Oracle Supply API
  slug: open-kaiko-supply-api
- collection_type: open
  name: Kaiko Market Data REST API
  slug: open-kaiko
common:
- group: build
  href: https://artifacts.apis.io/kaiko/packages/kaiko-packages.yml
  title: ''
  type: Packages
  url: packages/kaiko-packages.yml
- group: start
  title: ''
  type: Login
  url: https://app.kaiko.com/login
- group: design
  href: https://artifacts.apis.io/kaiko/rules/kaiko-rules.yml
  title: ''
  type: Spectral
  url: rules/kaiko-rules.yml
- group: design
  href: https://artifacts.apis.io/kaiko/vocabulary/kaiko-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kaiko-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kaiko/well-known/kaiko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaiko-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaiko/hosts/kaiko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaiko-hosts.yml
- group: build
  href: https://artifacts.apis.io/kaiko/integrations/kaiko-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kaiko-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kaiko/vendors/kaiko-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaiko-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kaiko.com/news
- group: company
  title: ''
  type: Website
  url: https://www.kaiko.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kaiko/overview
- group: agent
  href: https://artifacts.apis.io/kaiko/agentic-access/kaiko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kaiko-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kaiko/security/kaiko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaiko-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kaiko/authentication/kaiko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaiko-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kaikodata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kaikodata
- group: start
  title: ''
  type: Portal
  url: https://www.kaiko.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kaiko.com/
- group: commercial
  href: https://artifacts.apis.io/kaiko/plans/kaiko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaiko-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kaiko/rate-limits/kaiko-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kaiko-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kaiko/finops/kaiko-finops.yml
  title: ''
  type: FinOps
  url: finops/kaiko-finops.yml
- group: agent
  href: https://artifacts.apis.io/kaiko/llms/kaiko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaiko-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.kaiko.com/llms.txt
- group: other
  href: https://artifacts.apis.io/kaiko/grpc/kaiko-equities.proto
  title: ''
  type: Protobuf
  url: grpc/kaiko-equities.proto
- group: agent
  href: https://artifacts.apis.io/kaiko/mcp/kaiko-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kaiko-mcp.yml
- group: design
  href: https://artifacts.apis.io/kaiko/conformance/kaiko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaiko-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.kaiko.com/compliance
- group: auth
  href: https://artifacts.apis.io/kaiko/security/kaiko-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kaiko-trust-center.yml
- group: design
  href: https://artifacts.apis.io/kaiko/errors/kaiko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kaiko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kaiko/lifecycle/kaiko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kaiko-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kaiko.com/
- group: design
  href: https://artifacts.apis.io/kaiko/conventions/kaiko-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kaiko-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kaiko/changelog/kaiko-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kaiko-changelog.yml
- group: agent
  href: https://artifacts.apis.io/kaiko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/kaiko/collections/kaiko.postman_collection.json
  title: ''
  type: Postman
  url: collections/kaiko.postman_collection.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kaiko.com/about-kaiko/pricing-and-contracts
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kaiko.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketing.kaiko.com/hubfs/Website%20documents/Kaiko%20-%20Privacy%20Policy%20(v.1.0).pdf
- group: company
  title: ''
  type: Blog
  url: https://www.kaiko.com/resources/categories/data-blog
- group: operate
  title: ''
  type: Support
  url: https://www.kaiko.com/contact-kaiko
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kaiko.com/rest-api/general/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kaiko.com/rest-api/general/introduction
- group: other
  href: https://artifacts.apis.io/kaiko/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/kaiko/terms/kaiko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kaiko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kaiko/privacy/kaiko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kaiko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kaiko/compliance/kaiko-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kaiko-compliance.yml
- group: other
  href: https://artifacts.apis.io/kaiko/eligibility/kaiko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kaiko-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kaiko/data-license/kaiko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kaiko-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: API spec endpoints return 403 Unauthenticated, requiring API key authentication.
  evidence:
  - status: 403
    url: https://us.market-api.kaiko.io/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-08'
description: Kaiko is an institutional-grade crypto market data provider. Its product line spans Kaiko REST (historical and reference data), Kaiko Stream (real-time WebSocket and gRPC), Cloud Delivery (S3 and Snowflake direct shares), Kaiko On-chain, and Kaiko Indices (regulated benchmark indices). Authentication uses API keys; access is sales-led.
finops:
- has_sources: true
  method: derived
  name: Kaiko Finops
  primary_unit: ''
  service_category: ''
  slug: kaiko-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kaiko.png
layout: provider
modified: '2026-07-22'
name: Kaiko
nav: Providers
network: true
overview: 'Kaiko publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Canton Oracle API, Index Reference Data API, Indices API, and 5 more. Tagged areas include Web3, Cryptocurrency, Market Data, Institutional, and Foreign Exchange.


  The Kaiko catalog on APIs.io includes 1 Spectral governance ruleset.


  Kaiko''s developer surface includes authentication, developer portal, documentation, changelog, pricing, engineering blog, support, and 41 more developer resources.'
plans:
- name: Kaiko Plans Pricing
  plan_count: 0
  slug: kaiko-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Kaiko Rate Limits
  slug: kaiko-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Kaiko API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: kaiko-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 20.6
      score: 28.4
      weight: 0.15
    base: 55.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.25
  coverage:
    artifact_dirs: 43
    catalog_earned: 39.8
    catalog_earned_first_party: 0.0
    catalog_gap: 75.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 55.3
    developer_ergonomics: 65.7
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kaiko/kaiko-2026-06-20T183855.png
security:
- kind: authentication
  name: Kaiko Authentication
  slug: kaiko-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kaiko Domain Security
  slug: kaiko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kaiko Trust Center
  slug: kaiko-trust-center
  summary_line: SOC 2 Type II
skill_count: 2
skills:
- name: read-canton-oracle-btc-usd-pricing
  slug: kaiko-canton-oracle-pricing
  url: https://artifacts.apis.io/kaiko/skills/kaiko-canton-oracle-pricing.md
- name: pull-kaiko-index-rates-composition-and-supply-rankings
  slug: kaiko-index-rates-and-supply
  url: https://artifacts.apis.io/kaiko/skills/kaiko-index-rates-and-supply.md
slug: kaiko
tags:
- Web3
- Cryptocurrency
- Market Data
- Institutional
- Foreign Exchange
- Indices
- Onchain
- Streaming
website: https://www.kaiko.com/
---
