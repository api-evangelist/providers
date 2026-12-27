---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API for tables data (datatables) — row and column filtered access to hundreds of financial, economic, and alternative datasets, with JSON, XML, and CSV formats, cursor-based pagination, and an as
  name: Nasdaq Data Link Tables API
  slug: nasdaq-data-link-tables-api
- description: REST API (Nasdaq Cloud Data Service) for real-time or delayed exchange data — Nasdaq Basic, Last Sale+, BBO, Global Index Data Service, and Smart Options — authenticated with client credentials exchan
  name: Nasdaq Data Link REST API for Real-Time or Delayed Data
  slug: nasdaq-data-link-rest-api-for-real-time-or-delayed-data
- description: Streaming API (Nasdaq Cloud Data Service) for real-time products — Nasdaq Basic, Last Sale+, TotalView, Consolidated Quotes and Trades, Global Index Data Service, Smart Options, and Benzinga MarketNew
  name: Nasdaq Data Link Streaming API
  slug: nasdaq-data-link-streaming-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://data.nasdaq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.nasdaq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.data.nasdaq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.data.nasdaq.com/docs/in-depth-usage-1
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.data.nasdaq.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.data.nasdaq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nasdaq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.data.nasdaq.com/
- group: start
  title: ''
  type: SignUp
  url: https://data.nasdaq.com/users/sign_up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.nasdaq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nasdaq.com/privacy-statement
- group: build
  title: ''
  type: Postman
  url: https://github.com/Nasdaq/NasdaqCloudDataService-REST-API/tree/main/restapi/postman
- group: agent
  href: https://artifacts.apis.io/nasdaq-data-link/llms/nasdaq-data-link-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nasdaq-data-link-llms.txt
- group: build
  href: https://artifacts.apis.io/nasdaq-data-link/packages/nasdaq-data-link-packages.yml
  title: ''
  type: Packages
  url: packages/nasdaq-data-link-packages.yml
- group: build
  href: https://artifacts.apis.io/nasdaq-data-link/packages/nasdaq-data-link-packages.yml
  title: ''
  type: SDKs
  url: packages/nasdaq-data-link-packages.yml
- group: build
  href: https://artifacts.apis.io/nasdaq-data-link/cli/nasdaq-data-link-cli.yml
  title: ''
  type: CLI
  url: cli/nasdaq-data-link-cli.yml
- group: agent
  href: https://artifacts.apis.io/nasdaq-data-link/mcp/nasdaq-data-link-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nasdaq-data-link-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nasdaq-data-link/well-known/nasdaq-data-link-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nasdaq-data-link-well-known.yml
- group: design
  href: https://artifacts.apis.io/nasdaq-data-link/errors/nasdaq-data-link-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nasdaq-data-link-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/nasdaq-data-link/rate-limits/nasdaq-data-link-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nasdaq-data-link-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nasdaq-data-link/lifecycle/nasdaq-data-link-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nasdaq-data-link-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/nasdaq-data-link/authentication/nasdaq-data-link-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nasdaq-data-link-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nasdaq-data-link/scopes/nasdaq-data-link-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nasdaq-data-link-scopes.yml
- group: design
  href: https://artifacts.apis.io/nasdaq-data-link/conventions/nasdaq-data-link-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nasdaq-data-link-conventions.yml
- group: design
  href: https://artifacts.apis.io/nasdaq-data-link/conformance/nasdaq-data-link-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nasdaq-data-link-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nasdaq-data-link/security/nasdaq-data-link-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nasdaq-data-link-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/nasdaq-data-link/terms/nasdaq-data-link-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nasdaq-data-link-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nasdaq-data-link/privacy/nasdaq-data-link-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nasdaq-data-link-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nasdaq-data-link/eligibility/nasdaq-data-link-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nasdaq-data-link-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nasdaq-data-link/ai-preferences/nasdaq-data-link-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nasdaq-data-link-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nasdaq-data-link/data-license/nasdaq-data-link-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nasdaq-data-link-data-license.yml
created: '2026-05-28'
description: Nasdaq Data Link (formerly Quandl) is Nasdaq's financial, economic, and alternative data platform, offering hundreds of free and premium datasets from publishers like Zacks, Sharadar, QuoteMedia, and the World Bank. Data is delivered through a REST API for tables data, a REST API for real-time or delayed exchange data, and a streaming API (Nasdaq Cloud Data Service), with official Python, R, Excel, and CLI tooling.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nasdaq-data-link.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 5 tools listed.
  name: Nasdaq Data Link MCP Server
  slug: nasdaq-data-link-mcp
modified: '2026-07-22'
name: Nasdaq Data Link
nav: Providers
network: true
overview: 'Nasdaq Data Link is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including REST API for Real-Time or Delayed Data, and 2 more. Tagged areas include Financial Data, Stock Market, Market Data, Economic Data, and Alternative Data.


  Nasdaq Data Link''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, CLI, authentication, and 25 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 10
  name: Nasdaq Data Link Rate Limits
  slug: nasdaq-data-link-rate-limits
scopes:
- name: Nasdaq Data Link Scopes
  scope_count: 9
  slug: nasdaq-data-link-scopes
  summary_line: 9 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    base: 32.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.6
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 24.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 76.7
    operational_transparency: 47.6
  previous_composite: 33.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nasdaq-data-link/nasdaq-data-link-2026-06-20T185954.png
security:
- kind: authentication
  name: Nasdaq Data Link Authentication
  slug: nasdaq-data-link-authentication
  summary_line: apiKey/oauth2/http-bearer · 3 schemes
- kind: domain-security
  name: Nasdaq Data Link Domain Security
  slug: nasdaq-data-link-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nasdaq-data-link
tags:
- Financial Data
- Stock Market
- Market Data
- Economic Data
- Alternative Data
- Time Series
- Open Data
- Public APIs
website: https://data.nasdaq.com/
---
