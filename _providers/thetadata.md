---
access_model:
  confidence: high
  label: Freemium, self-service signup
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://thetadata.net/pricing
  - https://docs.thetadata.us/Articles/Getting-Started/Subscriptions.html
  - https://docs.thetadata.us/Articles/Getting-Started/Sample-Data.html
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: ws://127.0.0.1:25520/v1/events
  baseurl_source: declared
  description: JSON WebSocket streaming of US stock trade/quote, options trade/quote, and index price streams, served locally by the Theta Terminal at ws://127.0.0.1:25520/v1/events. Requires a paid subscription wit
  name: ThetaData Streaming WebSocket API
  slug: thetadata-streaming-websocket-api
- description: Model Context Protocol server built into Theta Terminal v3, exposing the full v3 API to LLM CLIs (documented for Claude CLI and Gemini CLI) over SSE at http://127.0.0.1:25503/mcp/sse. Requires the ter
  name: ThetaData MCP Server
  slug: thetadata-mcp-server
- baseURL: http://127.0.0.1:25503/v3
  baseurl_source: declared
  description: The Calendar API from ThetaData — 3 operation(s) for calendar.
  name: ThetaData Calendar API
  slug: thetadata-calendar-api
- baseURL: http://127.0.0.1:25503/v3
  baseurl_source: declared
  description: The Index API from ThetaData — 10 operation(s) for index.
  name: ThetaData Index API
  slug: thetadata-index-api
- baseURL: http://127.0.0.1:25503/v3
  baseurl_source: declared
  description: The Interest Rate API from ThetaData — 1 operation(s) for interest rate.
  name: ThetaData Interest Rate API
  slug: thetadata-interest-rate-api
- baseURL: http://127.0.0.1:25503/v3
  baseurl_source: declared
  description: The Option API from ThetaData — 37 operation(s) for option.
  name: ThetaData Option API
  slug: thetadata-option-api
- baseURL: http://127.0.0.1:25503/v3
  baseurl_source: declared
  description: The Stock API from ThetaData — 15 operation(s) for stock.
  name: ThetaData Stock API
  slug: thetadata-stock-api
artifact_total: 42
asyncapis:
- description: JSON WebSocket streaming of US stock trade/quote, option trade/quote/full-trade, and index price/market-value streams, served locally by Theta Terminal v3. A single connection per user is permitted; a
  name: ThetaData Streaming WebSocket API (derived)
  slug: thetadata-streaming-asyncapi
collections:
- collection_type: postman
  name: Theta Data v3 At-Time API
  slug: postman-thetadata-at-time-api
- collection_type: postman
  name: Theta Data v3 At-Time Calendar API
  slug: postman-thetadata-calendar-api
- collection_type: postman
  name: Theta Data v3 At-Time FlatFile API
  slug: postman-thetadata-flatfile-api
- collection_type: postman
  name: Theta Data v3 At-Time History API
  slug: postman-thetadata-history-api
- collection_type: postman
  name: Theta Data v3 At-Time Index API
  slug: postman-thetadata-index-api
- collection_type: postman
  name: Theta Data v3 At-Time Interest Rate API
  slug: postman-thetadata-interest-rate-api
- collection_type: postman
  name: Theta Data v3 At-Time List API
  slug: postman-thetadata-list-api
- collection_type: postman
  name: Theta Data v3 At-Time Option API
  slug: postman-thetadata-option-api
- collection_type: postman
  name: Theta Data v3 At-Time Single Day API
  slug: postman-thetadata-single-day-api
- collection_type: postman
  name: Theta Data v3 At-Time Snapshot API
  slug: postman-thetadata-snapshot-api
- collection_type: postman
  name: Theta Data v3 At-Time Stock API
  slug: postman-thetadata-stock-api
- collection_type: postman
  name: Theta Data v3 At-Time Year API
  slug: postman-thetadata-year-api
- collection_type: open
  name: Theta Data v3 At-Time API
  slug: open-thetadata-at-time-api
- collection_type: open
  name: Theta Data v3 At-Time Calendar API
  slug: open-thetadata-calendar-api
- collection_type: open
  name: Theta Data v3 At-Time FlatFile API
  slug: open-thetadata-flatfile-api
- collection_type: open
  name: Theta Data v3 At-Time History API
  slug: open-thetadata-history-api
- collection_type: open
  name: Theta Data v3 At-Time Index API
  slug: open-thetadata-index-api
- collection_type: open
  name: Theta Data v3 At-Time Interest Rate API
  slug: open-thetadata-interest-rate-api
- collection_type: open
  name: Theta Data v3 At-Time List API
  slug: open-thetadata-list-api
- collection_type: open
  name: Theta Data v3 At-Time Option API
  slug: open-thetadata-option-api
- collection_type: open
  name: Theta Data v3 At-Time Single Day API
  slug: open-thetadata-single-day-api
- collection_type: open
  name: Theta Data v3 At-Time Snapshot API
  slug: open-thetadata-snapshot-api
- collection_type: open
  name: Theta Data v3 At-Time Stock API
  slug: open-thetadata-stock-api
- collection_type: open
  name: Theta Data v3 At-Time Year API
  slug: open-thetadata-year-api
common:
- group: other
  href: https://artifacts.apis.io/thetadata/overlays/thetadata-at-time-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thetadata-at-time-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/thetadata/overlays/thetadata-flatfile-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thetadata-flatfile-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/thetadata/overlays/thetadata-history-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thetadata-history-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/thetadata/overlays/thetadata-list-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thetadata-list-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/thetadata/overlays/thetadata-single-day-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thetadata-single-day-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/thetadata/overlays/thetadata-snapshot-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thetadata-snapshot-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/thetadata/overlays/thetadata-year-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thetadata-year-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/thetadata/overview
- group: auth
  href: https://artifacts.apis.io/thetadata/security/thetadata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thetadata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thetadata.net/
- group: start
  title: ''
  type: Portal
  url: https://thetadata.net/portal
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thetadata.us/
- group: company
  title: ''
  type: Blog
  url: https://thetadata.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://thetadata.net/pricing
- group: start
  title: ''
  type: SignUp
  url: https://thetadata.net/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thetadata.net/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thetadata.net/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.thetadata.us/
- group: operate
  title: ''
  type: StatusPage
  url: https://thetadata.statuspage.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/axiomx-theta-data
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.thetadata.us/Articles/Getting-Started/Getting-Started.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.thetadata.us/
- group: operate
  title: ''
  type: Roadmap
  url: https://thetadata.net/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AXIOMXLLC
- group: build
  title: ''
  type: SampleData
  url: https://docs.thetadata.us/Articles/Getting-Started/Sample-Data.html
- group: build
  href: https://artifacts.apis.io/thetadata/packages/thetadata-packages.yml
  title: ''
  type: Packages
  url: packages/thetadata-packages.yml
- group: build
  href: https://artifacts.apis.io/thetadata/packages/thetadata-packages.yml
  title: ''
  type: SDKs
  url: packages/thetadata-packages.yml
- group: agent
  href: https://artifacts.apis.io/thetadata/well-known/thetadata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thetadata-well-known.yml
- group: agent
  href: https://artifacts.apis.io/thetadata/llms/thetadata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thetadata-llms.txt
- group: design
  href: https://artifacts.apis.io/thetadata/conformance/thetadata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thetadata-conformance.yml
- group: design
  href: https://artifacts.apis.io/thetadata/errors/thetadata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thetadata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thetadata/lifecycle/thetadata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thetadata-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.thetadata.us/Articles/Getting-Started/v2-migration-guide.html
- group: auth
  href: https://artifacts.apis.io/thetadata/authentication/thetadata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thetadata-authentication.yml
- group: start
  href: https://artifacts.apis.io/thetadata/sandbox/thetadata-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/thetadata-sandbox.yml
- group: design
  href: https://artifacts.apis.io/thetadata/conventions/thetadata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thetadata-conventions.yml
- group: design
  href: https://artifacts.apis.io/thetadata/conventions/thetadata-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/thetadata-conventions.yml
- group: operate
  href: https://artifacts.apis.io/thetadata/changelog/thetadata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thetadata-changelog.yml
- group: design
  href: https://artifacts.apis.io/thetadata/components/thetadata-components.yml
  title: ''
  type: Components
  url: components/thetadata-components.yml
- group: design
  href: https://artifacts.apis.io/thetadata/data-model/thetadata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thetadata-data-model.yml
- group: operate
  href: https://artifacts.apis.io/thetadata/rate-limits/thetadata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thetadata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thetadata/plans/thetadata-plans.yml
  title: ''
  type: Plans
  url: plans/thetadata-plans.yml
- group: agent
  href: https://artifacts.apis.io/thetadata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/thetadata/terms/thetadata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thetadata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thetadata/privacy/thetadata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thetadata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thetadata/eligibility/thetadata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thetadata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thetadata/ai-preferences/thetadata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thetadata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thetadata/data-license/thetadata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thetadata-data-license.yml
created: '2026-07-21'
description: ThetaData is a developer-first US market data vendor founded in 2022 by Bailey Danseglio, selling real-time and historical options, stocks, indices, and interest-rates data with unfiltered tick-level trades, quotes, and Greeks. Delivery is self-serve via the Theta Terminal, a local Java application that authenticates with an API key or account credentials and exposes a local REST API (127.0.0.1:25503/v3), a WebSocket streaming API (127.0.0.1:25520), and an MCP server, backed by a published OpenAPI 3.1 spec, Python library, flat files, and tiered monthly subscriptions.
finops:
- has_sources: true
  method: derived
  name: ThetaData Finops
  primary_unit: subscription
  service_category: ''
  slug: thetadata-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thetadata.png
layout: provider
modified: '2026-07-22'
name: ThetaData
nav: Providers
network: true
overview: 'ThetaData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Streaming WebSocket API, Calendar API, Index API, and 4 more. Tagged areas include Finance, Market Data, Options, Stocks, and Indices.


  The ThetaData catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ThetaData''s developer surface includes developer portal, documentation, engineering blog, pricing, signup flow, support, getting-started guide, and 41 more developer resources.'
plans:
- name: ThetaData Plans
  plan_count: 3
  slug: thetadata-plans
- name: ThetaData Price Estimates
  plan_count: 0
  slug: thetadata-price-estimates
random_paper: 8
rate_limits:
- limit_count: 6
  name: ThetaData Rate Limits
  slug: thetadata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: ThetaData API Rules
  rule_count: 36
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 3
  slug: thetadata-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 20.6
      score: 23.1
      weight: 0.15
    base: 62.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.19
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 52.8
    developer_ergonomics: 69.6
    discoverability: 73.2
    operational_transparency: 73.8
  previous_composite: 63.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/thetadata/thetadata-2026-07-22T202634.png
security:
- kind: authentication
  name: ThetaData Authentication
  slug: thetadata-authentication
  summary_line: apiKey/credentials · 2 schemes
- kind: domain-security
  name: ThetaData Domain Security
  slug: thetadata-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Pull historical option data for research or backtesting
  slug: thetadata-historical-options-research
- name: Snapshot a live option chain with Greeks
  slug: thetadata-option-chain-snapshot
- name: Read a stock's market day (calendar, history, live snapshot)
  slug: thetadata-stock-market-day
slug: thetadata
tags:
- Finance
- Market Data
- Options
- Stocks
- Indices
- Real-Time
- Historical Data
- Trading
website: https://thetadata.net/
---
