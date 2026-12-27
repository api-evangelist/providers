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
  - sandbox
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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://s3.amazonaws.com/iqx.imperativex.com/
  baseurl_source: declared
  description: 'IQX is the IntelligentCross proprietary market data feed. It disseminates all visible ASPEN resting orders, cancels for ASPEN visible orders, and all ASPEN executions, plus per-symbol reference data, '
  name: IntelligentCross IQX Market Data Feed
  slug: intelligentcross-iqx-market-data-feed
- description: Order entry into the IntelligentCross ATS books (Midpoint, ASPEN Fee/Fee, ASPEN Maker/Taker, ASPEN Taker/Maker) is accepted only over FIX connections; the ATS currently supports FIX 4.2. Subscribers m
  name: IntelligentCross FIX Order Entry API
  slug: intelligentcross-fix-order-entry-api
artifact_total: 5
asyncapis:
- description: ''
  name: Imperative Execution Iqx Asyncapi
  slug: imperative-execution-iqx-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://www.imperativex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.imperativex.com/market-data
- group: docs
  title: IntelligentCross Market Data Feed Specification v1.11
  type: APIReference
  url: http://iqx.imperativex.com/IntelligentCrossMarketDataFeedSpec.v.1.11.pdf
- group: operate
  title: ''
  type: Support
  url: https://www.imperativex.com/contact
- group: operate
  title: IntelligentCross FAQ
  type: HelpCenter
  url: https://www.imperativex.com/faq
- group: company
  title: IntelligentCross News
  type: Blog
  url: https://www.imperativex.com/news
- group: commercial
  title: Disclaimers
  type: TermsOfService
  url: https://www.imperativex.com/disclaimers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.imperativex.com/privacy-policy
- group: auth
  title: IntelligentCross Form ATS-N (SEC EDGAR)
  type: Compliance
  url: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001746102&type=ATS-N&dateb=&owner=include&count=40
- group: other
  title: Forge Global secondary-market listing
  type: Profile
  url: https://forgeglobal.com/imperative-execution_stock/
- group: agent
  href: https://artifacts.apis.io/imperative-execution/llms/imperative-execution-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imperative-execution-llms.txt
- group: docs
  href: https://artifacts.apis.io/imperative-execution/asyncapi/imperative-execution-iqx-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/imperative-execution-iqx-asyncapi.yml
- group: build
  href: https://artifacts.apis.io/imperative-execution/examples/imperative-execution-iqx-sample-data.yml
  title: ''
  type: Examples
  url: examples/imperative-execution-iqx-sample-data.yml
- group: start
  href: https://artifacts.apis.io/imperative-execution/sandbox/imperative-execution-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/imperative-execution-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/imperative-execution/changelog/imperative-execution-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/imperative-execution-changelog.yml
- group: design
  href: https://artifacts.apis.io/imperative-execution/conventions/imperative-execution-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imperative-execution-conventions.yml
- group: auth
  href: https://artifacts.apis.io/imperative-execution/authentication/imperative-execution-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imperative-execution-authentication.yml
- group: design
  href: https://artifacts.apis.io/imperative-execution/conformance/imperative-execution-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imperative-execution-conformance.yml
- group: design
  href: https://artifacts.apis.io/imperative-execution/lifecycle/imperative-execution-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/imperative-execution-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/imperative-execution/data-model/imperative-execution-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imperative-execution-data-model.yml
- group: auth
  href: https://artifacts.apis.io/imperative-execution/security/imperative-execution-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imperative-execution-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/imperative-execution/terms/imperative-execution-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imperative-execution-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imperative-execution/eligibility/imperative-execution-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imperative-execution-eligibility.yml
created: '2026-08-04'
description: Imperative Execution is a New York financial technology company and the parent of IntelligentCross, an SEC-registered US equities Alternative Trading System (ATS) that applies machine learning to order matching and price discovery. IntelligentCross operates a non-displayed Midpoint book and ASPEN, a full limit order book with optional displayed capability that is split into three independent books by fee model (Fee/Fee, Maker/Taker, Taker/Maker), all under MPID INCR, with primary matching engines in the Equinix NY4 data center in Secaucus, New Jersey. Registered broker-dealer subscribers reach the venue for order entry over FIX 4.2 across Pico cross-connects, and the venue publishes its own IQX market data feed - a binary, multicast-UDP full depth-of-book and execution feed whose message specification, recovery/rerequest specification, daily symbol mapping file and sample PCAP captures are all published openly.
image: https://cdn.prod.website-files.com/5ee92e3bd621402efc7f2d3f/67e1c4d359b8c0966be92f8d_intelligentCross-logo.png
layout: provider
modified: '2026-08-04'
name: Imperative Execution
nav: Providers
network: true
overview: 'Imperative Execution is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including IntelligentCross IQX Market Data Feed, and 1 more. Tagged areas include Company, Financial Services, Capital Markets, Trading, and Market Data.


  The Imperative Execution catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Imperative Execution''s developer surface includes documentation, API reference, support, engineering blog, code examples, sandbox, changelog, and 16 more developer resources.'
random_paper: 23
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 20.6
      score: 23.2
      weight: 0.15
    base: 34.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.19
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 36.4
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 35.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imperative-execution/imperative-execution-2026-08-07T170628.png
security:
- kind: authentication
  name: Imperative Execution Authentication
  slug: imperative-execution-authentication
  summary_line: none-public/network-access-control/contractual-eligibility · 4 schemes
- kind: domain-security
  name: Imperative Execution Domain Security
  slug: imperative-execution-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imperative-execution
tags:
- Company
- Financial Services
- Capital Markets
- Trading
- Market Data
- Stocks
- Alternative Trading System
- FIX Protocol
- Multicast Market Data
- Fintech
website: https://www.imperativex.com/
---
