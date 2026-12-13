---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Bloomberg Agentic Access
  operation_count: 9
  slug: bloomberg-agentic-access
  summary_line: 9 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Provides real-time and historical market data, including stock prices, indices, commodities, and currencies.
  name: Bloomberg Market Data API
  slug: bloomberg-market-data-api
- description: Delivers real-time market data, historical data, reference data, and calculation engine capabilities from the Bloomberg Terminal for server applications.
  name: Bloomberg Server API (SAPI)
  slug: bloomberg-server-api
- description: Provides programmatic access to Bloomberg Data License content including reference, pricing, regulatory, ESG, corporate actions, fundamentals, and alternative data.
  name: Bloomberg Data License API
  slug: bloomberg-data-license-api
- description: Enables programmatic management and automation of equities, futures, and options trading through the Bloomberg Execution Management System.
  name: Bloomberg EMSX API
  slug: bloomberg-emsx-api
- description: The Bloomberg Open API (BLPAPI) Core — the foundational service-oriented, socket-based API used by the Desktop API, Server API (SAPI), B-PIPE, and Bloomberg Platform products. Provides Request/Respons
  name: Bloomberg BLPAPI Core
  slug: bloomberg-blpapi-core
- description: 'BLPAPI is Bloomberg''s core programming interface for the Bloomberg Terminal Desktop API, Server API (SAPI), B-PIPE, and Platform products. It exposes a unified asynchronous session/event/subscription '
  name: Bloomberg BLPAPI (Desktop API)
  slug: bloomberg-blpapi-desktop-api
- description: Bloomberg's flagship enterprise market data feed, delivering normalized, consolidated, real-time and reference data across all asset classes with Bloomberg's entitlement and identifier infrastructure.
  name: Bloomberg B-PIPE
  slug: bloomberg-b-pipe
- description: Bulk reference, pricing, regulatory, and alternative-data delivery service covering over 50 million securities and 30,000+ fields. Accessed via REST API (HAPI / Bloomberg Enterprise Access Point), SFT
  name: Bloomberg Data License (DL / BEAP)
  slug: bloomberg-data-license-dl-beap
- description: 'Bloomberg''s flagship subscription product — a desktop application delivering real-time market data, news, analytics, trading, messaging, and research to financial professionals globally. The Terminal '
  name: Bloomberg Terminal
  slug: bloomberg-terminal
- baseURL: https://api.bloomberg.com
  baseurl_source: declared
  description: Bloomberg API Data Dictionary lookup, search, and field metadata (//blp/apiflds).
  name: Bloomberg Field Discovery API
  slug: bloomberg-field-discovery-api
- baseURL: https://api.bloomberg.com
  baseurl_source: declared
  description: End-of-day historical time series with periodicity, currency, and corporate-action adjustments (//blp/refdata · HistoricalDataRequest).
  name: Bloomberg Historical Data API
  slug: bloomberg-historical-data-api
- baseURL: https://api.bloomberg.com
  baseurl_source: declared
  description: Time-bucketed OHLC bar data for a single security (//blp/refdata · IntradayBarRequest).
  name: Bloomberg Intraday Bars API
  slug: bloomberg-intraday-bars-api
- baseURL: https://api.bloomberg.com
  baseurl_source: declared
  description: Raw tick-by-tick trade and quote data for a single security (//blp/refdata · IntradayTickRequest).
  name: Bloomberg Intraday Ticks API
  slug: bloomberg-intraday-ticks-api
- baseURL: https://api.bloomberg.com
  baseurl_source: declared
  description: Streaming interval-based OHLC bar subscriptions (//blp/mktbar).
  name: Bloomberg Real-Time Bars API
  slug: bloomberg-real-time-bars-api
- baseURL: https://api.bloomberg.com
  baseurl_source: declared
  description: Streaming real-time market data subscriptions (//blp/mktdata).
  name: Bloomberg Real-Time Market Data API
  slug: bloomberg-real-time-market-data-api
- baseURL: https://api.bloomberg.com
  baseurl_source: declared
  description: Current reference, descriptive, fundamental, and pricing field values for securities (//blp/refdata · ReferenceDataRequest).
  name: Bloomberg Reference Data API
  slug: bloomberg-reference-data-api
- baseURL: https://api.bloomberg.com
  baseurl_source: declared
  description: Custom Volume-Weighted Average Price subscriptions with override field/value pairings (//blp/mktvwap).
  name: Bloomberg VWAP API
  slug: bloomberg-vwap-api
artifact_total: 89
asyncapis:
- description: Event surface of the Bloomberg Open API (BLPAPI) Subscription paradigm. Clients call Session.subscribe(SubscriptionList) over a BLPAPI SDK session (Desktop API localhost:8194 or SAPI/B-PIPE host); str
  name: Bloomberg BLPAPI Market Data Subscriptions
  slug: bloomberg-market-data-asyncapi
collections:
- collection_type: postman
  name: Bloomberg BLPAPI Core Field Discovery API
  slug: postman-bloomberg-field-discovery-api
- collection_type: postman
  name: Bloomberg BLPAPI Core Field Discovery Historical Data API
  slug: postman-bloomberg-historical-data-api
- collection_type: postman
  name: Bloomberg BLPAPI Core Field Discovery Intraday Bars API
  slug: postman-bloomberg-intraday-bars-api
- collection_type: postman
  name: Bloomberg BLPAPI Core Field Discovery Intraday Ticks API
  slug: postman-bloomberg-intraday-ticks-api
- collection_type: postman
  name: Bloomberg BLPAPI Core Field Discovery Real-Time Bars API
  slug: postman-bloomberg-real-time-bars-api
- collection_type: postman
  name: Bloomberg BLPAPI Core Field Discovery Real-Time Market Data API
  slug: postman-bloomberg-real-time-market-data-api
- collection_type: postman
  name: Bloomberg BLPAPI Core Field Discovery Reference Data API
  slug: postman-bloomberg-reference-data-api
- collection_type: postman
  name: Bloomberg BLPAPI Core Field Discovery Request/Response API
  slug: postman-bloomberg-request-response-api
- collection_type: postman
  name: Bloomberg BLPAPI Core Field Discovery Subscriptions API
  slug: postman-bloomberg-subscriptions-api
- collection_type: postman
  name: Bloomberg BLPAPI Core Field Discovery VWAP API
  slug: postman-bloomberg-vwap-api
- collection_type: open
  name: Bloomberg BLPAPI Core Field Discovery API
  slug: open-bloomberg-field-discovery-api
- collection_type: open
  name: Bloomberg BLPAPI Core Field Discovery Historical Data API
  slug: open-bloomberg-historical-data-api
- collection_type: open
  name: Bloomberg BLPAPI Core Field Discovery Intraday Bars API
  slug: open-bloomberg-intraday-bars-api
- collection_type: open
  name: Bloomberg BLPAPI Core Field Discovery Intraday Ticks API
  slug: open-bloomberg-intraday-ticks-api
- collection_type: open
  name: Bloomberg BLPAPI Core Field Discovery Real-Time Bars API
  slug: open-bloomberg-real-time-bars-api
- collection_type: open
  name: Bloomberg BLPAPI Core Field Discovery Real-Time Market Data API
  slug: open-bloomberg-real-time-market-data-api
- collection_type: open
  name: Bloomberg BLPAPI Core Field Discovery Reference Data API
  slug: open-bloomberg-reference-data-api
- collection_type: open
  name: Bloomberg BLPAPI Core Field Discovery Request/Response API
  slug: open-bloomberg-request-response-api
- collection_type: open
  name: Bloomberg BLPAPI Core Field Discovery Subscriptions API
  slug: open-bloomberg-subscriptions-api
- collection_type: open
  name: Bloomberg BLPAPI Core Field Discovery VWAP API
  slug: open-bloomberg-vwap-api
- collection_type: open
  name: Bloomberg BLPAPI Core
  slug: open-blpapi-core
common:
- group: design
  href: https://artifacts.apis.io/bloomberg/rules/bloomberg-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg/rules/bloomberg-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg/rules/bloomberg-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg/vocabulary/bloomberg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bloomberg-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/bloomberg/hosts/bloomberg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-hosts.yml
- group: build
  href: https://artifacts.apis.io/bloomberg/integrations/bloomberg-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bloomberg-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bloomberg/vendors/bloomberg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-vendors.yml
- group: other
  href: https://artifacts.apis.io/bloomberg/capabilities/bloomberg-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/bloomberg-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg/plans/bloomberg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg/rate-limits/bloomberg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg/finops/bloomberg-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bloomberg/overview
- group: agent
  href: https://artifacts.apis.io/bloomberg/agentic-access/bloomberg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bloomberg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg/security/bloomberg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg/security/bloomberg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bloomberg
- group: start
  title: ''
  type: Portal
  url: https://developer.bloomberg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/professional/support/api-library/
- group: build
  title: ''
  type: SDKs
  url: https://bloomberg.github.io/blpapi-docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomberg
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bloomberg.com/professional/solutions/asset-management/developer/
- group: start
  title: ''
  type: Login
  url: https://console.bloomberg.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: design
  href: https://artifacts.apis.io/bloomberg/rules/bloomberg-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bloomberg-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg/vocabulary/bloomberg-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/bloomberg-vocabulary.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://bloomberg.github.io/blpapi-docs/
- group: company
  title: ''
  type: Blog
  url: https://www.techatbloomberg.com/blog/
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: build
  href: https://artifacts.apis.io/bloomberg/packages/bloomberg-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-packages.yml
- group: agent
  href: https://artifacts.apis.io/bloomberg/well-known/bloomberg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg/well-known/bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-security.txt
- group: design
  href: https://artifacts.apis.io/bloomberg/conformance/bloomberg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bloomberg-conformance.yml
- group: design
  href: https://artifacts.apis.io/bloomberg/errors/bloomberg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bloomberg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bloomberg/lifecycle/bloomberg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bloomberg-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg/scopes/bloomberg-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bloomberg-scopes.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg/authentication/bloomberg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloomberg-authentication.yml
- group: design
  href: https://artifacts.apis.io/bloomberg/conventions/bloomberg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bloomberg-conventions.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg/changelog/bloomberg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bloomberg-changelog.yml
- group: design
  href: https://artifacts.apis.io/bloomberg/data-model/bloomberg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bloomberg-data-model.yml
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-aim/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-apis/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-applications/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-buyside-enterprise-solutions/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-data/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-data-sets/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-data-workflows/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-emsx/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-enterprise/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-esg-products/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-excel-plug-ins/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-financial-solutions/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-government-bgov/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-index-solutions-limited-bisl/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-indices/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-instant-messaging/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-intelligence/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-media-platforms/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-message/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-news/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-platform/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-product-suite/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-products-and-platforms/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-professional-service/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-proprietary-technologies/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-query-language-bql/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-sustainable-finance-products/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-tax-btax/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-tax-research/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-television-and-radio/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-terminal/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-terminals/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-tradebook/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-tv/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/bloomberg-valuation-service-bval/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/second-measure/
- group: commercial
  href: https://artifacts.apis.io/bloomberg/terms/bloomberg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg/eligibility/bloomberg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg/ai-preferences/bloomberg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg/data-license/bloomberg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-data-license.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
created: '2024-01-20'
description: Bloomberg delivers business and markets news, data, analysis, and video to the world, featuring stories from Businessweek and Bloomberg News. Bloomberg provides a suite of developer APIs including BLPAPI, Server API, and the Hypermedia API for programmatic access to market data, analytics, and enterprise services.
examples:
- key_count: 0
  name: Blpapi Core Error Message Example
  slug: blpapi-core-error-message-example
- key_count: 0
  name: Blpapi Core Market Data Event Example
  slug: blpapi-core-market-data-event-example
- key_count: 0
  name: Blpapi Core Subscription Example
  slug: blpapi-core-subscription-example
- key_count: 0
  name: Blpapi Core Subscription List Example
  slug: blpapi-core-subscription-list-example
features:
- description: Stream live market data for equities, fixed income, commodities, and currencies via subscription.
  name: Real-Time Market Data
- description: Access end-of-day historical time series with periodicity, currency, and corporate-action adjustments.
  name: Historical Data
- description: Retrieve raw tick-by-tick trade and quote data for granular intraday analysis.
  name: Intraday Tick Data
- description: Query current reference, descriptive, fundamental, and pricing field values for securities.
  name: Reference Data
- description: Search and discover Bloomberg field mnemonics and metadata via the API Data Dictionary.
  name: Field Discovery
- description: Access BLPAPI through C, C++, Java, .NET, Python, Perl, and COM Excel SDKs.
  name: Multi-Language SDK
finops:
- has_sources: true
  method: generated
  name: Bloomberg Finops
  primary_unit: ''
  service_category: Market Data / Financial Services
  slug: bloomberg-finops
  template: false
image: /assets/icons/bloomberg.png
integrations:
- description: Extend Bloomberg Terminal capabilities through the Desktop API integration.
  name: Bloomberg Terminal
- description: Access BLPAPI data directly from Excel spreadsheets using the COM Excel SDK.
  name: Excel
- description: Build data analytics and machine learning pipelines with the Python BLPAPI SDK.
  name: Python
- description: Distribute Bloomberg data across enterprise infrastructure using the B-PIPE product.
  name: B-PIPE
json_schemas:
- name: ErrorMessage
  property_count: 0
  slug: bloomberg-errormessage
- name: Bloomberg Market Data
  property_count: 0
  slug: bloomberg-market-data
- name: MarketDataEvent
  property_count: 0
  slug: bloomberg-marketdataevent
- name: Bloomberg Security
  property_count: 27
  slug: bloomberg-security
- name: Subscription
  property_count: 0
  slug: bloomberg-subscription
- name: SubscriptionList
  property_count: 0
  slug: bloomberg-subscriptionlist
- name: ErrorMessage
  property_count: 0
  slug: blpapi-core-error-message
- name: MarketDataEvent
  property_count: 0
  slug: blpapi-core-market-data-event
- name: Bloomberg BLPAPI Core Message Types
  property_count: 0
  slug: blpapi-core-messages
- name: SubscriptionList
  property_count: 0
  slug: blpapi-core-subscription-list
- name: Subscription
  property_count: 0
  slug: blpapi-core-subscription
json_structures:
- name: Bloomberg Structure
  property_count: 0
  slug: bloomberg-structure
- name: Blpapi Core Error Message Structure
  property_count: 0
  slug: blpapi-core-error-message-structure
- name: Blpapi Core Market Data Event Structure
  property_count: 0
  slug: blpapi-core-market-data-event-structure
- name: Blpapi Core Subscription List Structure
  property_count: 0
  slug: blpapi-core-subscription-list-structure
- name: Blpapi Core Subscription Structure
  property_count: 0
  slug: blpapi-core-subscription-structure
jsonld:
- class_count: 0
  name: Bloomberg Context
  property_count: 17
  slug: bloomberg-context
- class_count: 0
  name: Blpapi Core Context
  property_count: 0
  slug: blpapi-core-context
layout: provider
modified: '2026-09-16'
name: Bloomberg
nav: Providers
network: true
overview: 'Bloomberg publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Field Discovery API, Historical Data API, Intraday Bars API, and 14 more. Tagged areas include Analytics, Business Intelligence, Data License, Enterprise, and Execution Management.


  The Bloomberg catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 3 Spectral governance rulesets.


  Bloomberg''s developer surface includes developer portal, documentation, getting-started guide, support, API reference, engineering blog, authentication, and 76 more developer resources.'
plans:
- name: Bloomberg Plans Pricing
  plan_count: 2
  slug: bloomberg-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Bloomberg Rate Limits
  slug: bloomberg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Bloomberg — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: bloomberg-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Bloomberg API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: bloomberg-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Bloomberg API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 3
  slug: bloomberg-spectral-rules
scopes:
- name: Bloomberg Scopes
  scope_count: 3
  slug: bloomberg-scopes
  summary_line: 3 scopes · authorizationCode/refreshToken
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 20.6
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.62
  coverage:
    artifact_dirs: 45
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.4
  facets:
    access_clarity: 40.4
    contract_governance: 45.5
    contract_quality: 60.8
    developer_ergonomics: 64.0
    discoverability: 57.1
    operational_transparency: 35.7
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 43.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bloomberg/bloomberg-2026-06-20T173403.png
security:
- kind: authentication
  name: Bloomberg Authentication
  slug: bloomberg-authentication
  summary_line: session-identity/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Bloomberg Domain Security
  slug: bloomberg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Vulnerability Disclosure
  slug: bloomberg-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Pull historical and intraday time series
  slug: bloomberg-historical-analysis
- name: Stream real-time market data
  slug: bloomberg-market-data-stream
- name: Look up reference data for securities
  slug: bloomberg-reference-data-snapshot
slug: bloomberg
tags:
- Analytics
- Business Intelligence
- Data License
- Enterprise
- Execution Management
- Financial Services
- Market Data
- News
- Quantitative Analysis
- Trading
- Transaction Cost Analysis
- Financial Data
- Terminal
- BQL
- Query Language
- Data Query
- Bloomberg
use_cases:
- description: Build quantitative models using historical and real-time market data for alpha generation.
  name: Quantitative Research
- description: Monitor portfolio risk exposure using real-time pricing and reference data feeds.
  name: Risk Management
- description: Feed market data into trading algorithms via EMSX for automated order execution.
  name: Algorithmic Trading
- description: Access regulatory and compliance data through Data License for reporting requirements.
  name: Regulatory Reporting
website: https://bloomberg.com
---
