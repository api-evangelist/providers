---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: OHLC.io Agentic Access
  operation_count: 156
  slug: ohlc-io-agentic-access
  summary_line: 156 operations · 4 acting
api_count: 2
apis:
- description: 'Hosted remote MCP server (Streamable HTTP) giving Claude, ChatGPT and other MCP clients read-only tools for OHLC.io market data plus get_api_documentation, authenticated with OAuth 2.1 dynamic client '
  name: OHLC.io MCP Server
  slug: ohlc-mcp-server
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Analytics API from OHLC.io, for analytics.
  name: OHLC.io Analytics API
  slug: ohlc-io-analytics-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Company data API from OHLC.io, for company data.
  name: OHLC.io Company data API
  slug: ohlc-io-company-data-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Company events API from OHLC.io, for company events.
  name: OHLC.io Company events API
  slug: ohlc-io-company-events-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Delivery API from OHLC.io, for delivery.
  name: OHLC.io Delivery API
  slug: ohlc-io-delivery-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Economics API from OHLC.io, for economics.
  name: OHLC.io Economics API
  slug: ohlc-io-economics-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Financials API from OHLC.io, for financials.
  name: OHLC.io Financials API
  slug: ohlc-io-financials-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Funds and indices API from OHLC.io, for funds and indices.
  name: OHLC.io Funds and indices API
  slug: ohlc-io-funds-and-indices-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Market prices API from OHLC.io, for market prices.
  name: OHLC.io Market prices API
  slug: ohlc-io-market-prices-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The News and sentiment API from OHLC.io, for news and sentiment.
  name: OHLC.io News and sentiment API
  slug: ohlc-io-news-and-sentiment-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Options API from OHLC.io, for options.
  name: OHLC.io Options API
  slug: ohlc-io-options-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Ownership and trading API from OHLC.io, for ownership and trading.
  name: OHLC.io Ownership and trading API
  slug: ohlc-io-ownership-and-trading-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Reference data API from OHLC.io, for reference data.
  name: OHLC.io Reference data API
  slug: ohlc-io-reference-data-api
- baseURL: https://api.ohlc.io
  baseurl_source: declared
  description: The Specialist data API from OHLC.io, for specialist data.
  name: OHLC.io Specialist data API
  slug: ohlc-io-specialist-data-api
artifact_total: 39
common:
- group: build
  title: ''
  type: SDKs
  url: https://ohlc.io/sdks/history.ipynb
- group: agent
  href: https://artifacts.apis.io/ohlc-io/agentic-access/ohlc-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ohlc-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ohlc-io/rate-limits/ohlc-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ohlc-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ohlc-io/plans/ohlc-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ohlc-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ohlc-io/rules/ohlc-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ohlc-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ohlc-io/json-ld/ohlc-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ohlc-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ohlc-io/vocabulary/ohlc-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ohlc-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ohlc-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ohlc-io/data-model/ohlc-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ohlc-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ohlc-io/conventions/ohlc-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ohlc-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ohlc-io/security/ohlc-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ohlc-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ohlc-io/scopes/ohlc-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ohlc-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/ohlc-io/lifecycle/ohlc-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ohlc-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ohlc-io/lifecycle/ohlc-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ohlc-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ohlc-io/errors/ohlc-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ohlc-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ohlc-io/conformance/ohlc-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ohlc-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ohlc-io/overlays/ohlc-io-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ohlc-io-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ohlc-io/llms/ohlc-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ohlc-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ohlc-io/mcp/ohlc-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ohlc-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ohlc-io/mcp/ohlc-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ohlc-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ohlc-io/well-known/ohlc-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ohlc-io-security.txt
- group: auth
  href: https://artifacts.apis.io/ohlc-io/well-known/ohlc-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ohlc-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/ohlc-io/well-known/ohlc-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ohlc-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ohlc-io/hosts/ohlc-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ohlc-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ohlc-io/integrations/ohlc-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ohlc-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ohlc-io/vendors/ohlc-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ohlc-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ohlc-io/packages/ohlc-io-packages.yml
  title: ''
  type: Packages
  url: packages/ohlc-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ohlc-io/authentication/ohlc-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ohlc-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ohlc-io/security/ohlc-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ohlc-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ohlc-io/security/ohlc-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohlc-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ohlc.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ohlc.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://ohlc.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ohlc.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://ohlc.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://ohlc.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ohlc-io
- group: commercial
  title: ''
  type: Pricing
  url: https://ohlc.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ohlc.io/register
- group: start
  title: ''
  type: Login
  url: https://ohlc.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ohlc.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ohlc.io/privacy
- group: build
  title: ''
  type: PostmanCollection
  url: https://ohlc.io/specs/ohlc-v2-postman-collection.json
- group: operate
  title: ''
  type: StatusPage
  url: https://ohlc.io/status
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ohlc.io/privacy
created: '2026-12-25'
description: 'OHLC.io is a stock market data API for developers and AI agents: end-of-day and intraday prices, quotes delayed at least 15 minutes, fundamentals, dividends, splits, SEC filings, news, options, ETFs, bonds, crypto, forex and macroeconomic data for listings in the U.S., Canada, the UK, France, the Netherlands and Australia. It is delivered over a REST API (v2 default, v1 still supported), WebSocket streaming, flat files, bulk exports and a hosted remote MCP server at api.ohlc.io/mcp, with point-in-time as_of replay, effective-dated MIC:TICKER symbols and RFC 9457 errors.'
image: https://api.ohlc.io/icon-512.png
json_schemas:
- name: AnalystEstimateV2
  property_count: 26
  slug: ohlc-io-analyst-estimate-v2
- name: Bond
  property_count: 26
  slug: ohlc-io-bond
- name: DatasetCoverageV2
  property_count: 15
  slug: ohlc-io-dataset-coverage-v2
- name: Dividend
  property_count: 20
  slug: ohlc-io-dividend
- name: DividendV2
  property_count: 16
  slug: ohlc-io-dividend-v2
- name: HealthRowV2
  property_count: 8
  slug: ohlc-io-health-row-v2
- name: InstrumentEventV2
  property_count: 10
  slug: ohlc-io-instrument-event-v2
- name: ResourceExportRequest
  property_count: 0
  slug: ohlc-io-resource-export-request
- name: ResponseMeta
  property_count: 7
  slug: ohlc-io-response-meta
- name: ShortVolumeV2
  property_count: 8
  slug: ohlc-io-short-volume-v2
- name: Snapshot
  property_count: 14
  slug: ohlc-io-snapshot
- name: Ticker
  property_count: 20
  slug: ohlc-io-ticker
jsonld:
- class_count: 120
  name: Ohlc Io Context
  property_count: 414
  slug: ohlc-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ohlc.io over streamable HTTP requiring OAuth; 70 tools listed.
  name: OHLC.io MCP Server
  slug: io-ohlc-mcp
modified: '2026-12-25'
name: OHLC.io
nav: Providers
network: true
overview: 'OHLC.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Analytics API, Company data API, Company events API, and 11 more. Tagged areas include Company, Market Data, Stock Market Data, Financial Data, and Fundamentals.


  The OHLC.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OHLC.io''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: OHLC.io Plans Pricing
  plan_count: 5
  slug: ohlc-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 17
  name: OHLC.io Rate Limits
  slug: ohlc-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: OHLC.io API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 13
  slug: ohlc-io-rules
scopes:
- name: OHLC.io Scopes
  scope_count: 38
  slug: ohlc-io-scopes
  summary_line: 38 scopes
score:
  band: exemplar
  composite: 68.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 20.6
      score: 46.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.3
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 74.8
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OHLC.io Authentication
  slug: ohlc-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: OHLC.io Domain Security
  slug: ohlc-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OHLC.io Vulnerability Disclosure
  slug: ohlc-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: ohlc-io-bulk-export
  slug: ohlc-io-bulk-export
  url: https://artifacts.apis.io/ohlc-io/skills/ohlc-io-bulk-export.md
- name: ohlc-io-daily-price-history
  slug: ohlc-io-daily-price-history
  url: https://artifacts.apis.io/ohlc-io/skills/ohlc-io-daily-price-history.md
- name: ohlc-io-filing-research
  slug: ohlc-io-filing-research
  url: https://artifacts.apis.io/ohlc-io/skills/ohlc-io-filing-research.md
slug: ohlc-io
tags:
- Company
- Market Data
- Stock Market Data
- Financial Data
- Fundamentals
- SEC Filings
- MCP
- Fintech
website: https://ohlc.io/
---
