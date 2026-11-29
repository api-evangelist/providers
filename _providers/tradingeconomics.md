---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Trading Economics Agentic Access
  operation_count: 30
  slug: tradingeconomics-agentic-access
  summary_line: 30 operations
api_count: 1
apis:
- baseURL: wss://stream.tradingeconomics.com
  baseurl_source: declared
  description: Persistent WebSocket connection at wss://stream.tradingeconomics.com delivering live market quote ticks by symbol and push notifications for economic calendar releases, news, and earnings via subscrib
  name: Trading Economics Streaming API
  slug: tradingeconomics-streaming-api
- baseURL: https://api.tradingeconomics.com
  baseurl_source: declared
  description: The Economic Calendar API from Trading Economics — 5 operation(s) for economic calendar.
  name: Trading Economics Economic Calendar API
  slug: tradingeconomics-economic-calendar-api
- baseURL: https://api.tradingeconomics.com
  baseurl_source: declared
  description: The Financials API from Trading Economics — 2 operation(s) for financials.
  name: Trading Economics Financials API
  slug: tradingeconomics-financials-api
- baseURL: https://api.tradingeconomics.com
  baseurl_source: declared
  description: The Forecasts API from Trading Economics — 4 operation(s) for forecasts.
  name: Trading Economics Forecasts API
  slug: tradingeconomics-forecasts-api
- baseURL: https://api.tradingeconomics.com
  baseurl_source: declared
  description: The Historical API from Trading Economics — 5 operation(s) for historical.
  name: Trading Economics Historical API
  slug: tradingeconomics-historical-api
- baseURL: https://api.tradingeconomics.com
  baseurl_source: declared
  description: The Indicators API from Trading Economics — 5 operation(s) for indicators.
  name: Trading Economics Indicators API
  slug: tradingeconomics-indicators-api
- baseURL: https://api.tradingeconomics.com
  baseurl_source: declared
  description: The Markets API from Trading Economics — 9 operation(s) for markets.
  name: Trading Economics Markets API
  slug: tradingeconomics-markets-api
artifact_total: 24
asyncapis:
- description: 'AsyncAPI 2.6 description of the Trading Economics **WebSocket streaming surface** at `wss://stream.tradingeconomics.com/`. Unlike many data providers whose "streaming" is HTTP polling or SSE, Trading '
  name: Trading Economics Streaming API (WebSocket)
  slug: tradingeconomics-asyncapi
collections:
- collection_type: open
  name: Trading Economics Economic Calendar API
  slug: open-tradingeconomics-economic-calendar-api
- collection_type: open
  name: Trading Economics Economic Calendar Financials API
  slug: open-tradingeconomics-financials-api
- collection_type: open
  name: Trading Economics Economic Calendar Forecasts API
  slug: open-tradingeconomics-forecasts-api
- collection_type: open
  name: Trading Economics Economic Calendar Historical API
  slug: open-tradingeconomics-historical-api
- collection_type: open
  name: Trading Economics Economic Calendar Indicators API
  slug: open-tradingeconomics-indicators-api
- collection_type: open
  name: Trading Economics Economic Calendar Markets API
  slug: open-tradingeconomics-markets-api
- collection_type: open
  name: Trading Economics API
  slug: open-tradingeconomics
common:
- group: agent
  href: https://artifacts.apis.io/tradingeconomics/agentic-access/tradingeconomics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradingeconomics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tradingeconomics/security/tradingeconomics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tradingeconomics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tradingeconomics/security/tradingeconomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradingeconomics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tradingeconomics/authentication/tradingeconomics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradingeconomics-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tradingeconomics.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tradingeconomics.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tradingeconomics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradingeconomics
- group: commercial
  title: ''
  type: Pricing
  url: https://tradingeconomics.com/api/pricing.aspx
- group: commercial
  href: https://artifacts.apis.io/tradingeconomics/plans/tradingeconomics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradingeconomics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tradingeconomics/rate-limits/tradingeconomics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tradingeconomics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tradingeconomics/finops/tradingeconomics-finops.yml
  title: ''
  type: FinOps
  url: finops/tradingeconomics-finops.yml
created: '2026-07-11'
description: Trading Economics provides economic data for 196 countries - more than 20 million time series covering economic indicators like interest rates, inflation, GDP, and unemployment - alongside an economic calendar, proprietary macro forecasts, historical data, and live market quotes, all delivered through a single REST API and a WebSocket streaming service.
finops:
- has_sources: true
  method: generated
  name: Trading Economics Finops
  primary_unit: ''
  service_category: Analytics
  slug: tradingeconomics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tradingeconomics.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tradingeconomics.com over HTTP.
  name: Trading Economics MCP Server
  slug: tradingeconomics
modified: '2026-07-11'
name: Trading Economics
nav: Providers
network: true
overview: 'Trading Economics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Streaming API, Economic Calendar API, Financials API, and 4 more. Tagged areas include Economic Indicators, Interest Rates, Macroeconomics, Financial Data, and Economic Calendar.


  The Trading Economics catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Trading Economics'' developer surface includes authentication, documentation, pricing, and 9 more developer resources.'
plans:
- name: Trading Economics Plans Pricing
  plan_count: 4
  slug: tradingeconomics-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Trading Economics Rate Limits
  slug: tradingeconomics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Trading Economics — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: tradingeconomics-asyncapi-spectral-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 31.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 11.4
    contract_quality: 52.5
    developer_ergonomics: 21.4
    discoverability: 68.3
    operational_transparency: 21.4
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tradingeconomics/tradingeconomics-2026-08-17T082424.png
security:
- kind: authentication
  name: Trading Economics Authentication
  slug: tradingeconomics-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Trading Economics Domain Security
  slug: tradingeconomics-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Trading Economics Vulnerability Disclosure
  slug: tradingeconomics-vulnerability-disclosure
  summary_line: no policy recorded
slug: tradingeconomics
tags:
- Economic Indicators
- Interest Rates
- Macroeconomics
- Financial Data
- Economic Calendar
- Forecast
- Markets
- Real-Time
website: https://tradingeconomics.com
---
