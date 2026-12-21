---
access_model:
  confidence: high
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://intrinio.com/pricing
  - https://intrinio.com/mcp
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Intrinio's REST API for financial data — stock prices, options, fundamentals, estimates, ETFs, indices, corporate actions, and ESG — with API-key authentication, next_page cursor pagination, and swagg
  name: Intrinio Web API v2
  slug: intrinio-web-api-v2
artifact_total: 10
asyncapis:
- description: ''
  name: Intrinio Websockets
  slug: intrinio-websockets
common:
- group: company
  title: ''
  type: Website
  url: https://intrinio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://account.intrinio.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.intrinio.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.intrinio.com/documentation/api_v2
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.intrinio.com/documentation/api_v2/getting_started
- group: operate
  title: ''
  type: Support
  url: https://help.intrinio.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intrinio
- group: commercial
  title: ''
  type: Pricing
  url: https://intrinio.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://account.intrinio.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.intrinio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.intrinio.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.intrinio.com
- group: company
  title: ''
  type: Blog
  url: https://intrinio.com/blog/rss.xml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  href: https://artifacts.apis.io/intrinio/packages/intrinio-packages.yml
  title: ''
  type: Packages
  url: packages/intrinio-packages.yml
- group: build
  href: https://artifacts.apis.io/intrinio/packages/intrinio-packages.yml
  title: ''
  type: SDKs
  url: packages/intrinio-packages.yml
- group: agent
  href: https://artifacts.apis.io/intrinio/well-known/intrinio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intrinio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/intrinio/mcp/intrinio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/intrinio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/intrinio/llms/intrinio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intrinio-llms.txt
- group: design
  href: https://artifacts.apis.io/intrinio/conformance/intrinio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intrinio-conformance.yml
- group: design
  href: https://artifacts.apis.io/intrinio/errors/intrinio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intrinio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intrinio/lifecycle/intrinio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/intrinio-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/intrinio/scopes/intrinio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/intrinio-scopes.yml
- group: auth
  href: https://artifacts.apis.io/intrinio/authentication/intrinio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intrinio-authentication.yml
- group: design
  href: https://artifacts.apis.io/intrinio/conventions/intrinio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intrinio-conventions.yml
- group: operate
  href: https://artifacts.apis.io/intrinio/rate-limits/intrinio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intrinio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/intrinio/plans/intrinio-plans.yml
  title: ''
  type: Plans
  url: plans/intrinio-plans.yml
- group: auth
  href: https://artifacts.apis.io/intrinio/security/intrinio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intrinio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/intrinio/terms/intrinio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intrinio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intrinio/privacy/intrinio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intrinio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intrinio/eligibility/intrinio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intrinio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/intrinio/ai-preferences/intrinio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/intrinio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/intrinio/data-license/intrinio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intrinio-data-license.yml
created: '2026-05-28'
description: Intrinio is a financial data platform delivering real-time, delayed, and historical US stock prices, options data with Greeks and implied volatility, standardized and as-reported company fundamentals, analyst estimates, ETF and mutual fund holdings, indices, corporate actions, and ESG data through a REST API, WebSocket streaming feeds, bulk files, Snowflake and S3 delivery, and an official hosted MCP server that connects Claude, ChatGPT, Cursor, and other AI assistants directly to its data catalog.
finops:
- has_sources: true
  method: derived
  name: Intrinio Finops
  primary_unit: 1 seat license
  service_category: ''
  slug: intrinio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intrinio.png
layout: provider
mcp_servers:
- description: Official hosted Intrinio MCP server ("AI-native access to the full Intrinio data catalog"). Connects Claude, ChatGPT, Cursor, Zed, Goose, Continue, and any MCP-compatible client directly to Intrinio's
  name: Intrinio MCP Server
  slug: intrinio-mcp-server
modified: '2026-07-22'
name: Intrinio
nav: Providers
network: true
overview: 'Intrinio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Financial Data, Market Data, Stocks, and Options.


  The Intrinio catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Intrinio''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, engineering blog, and 26 more developer resources.'
plans:
- name: Intrinio Plans
  plan_count: 3
  slug: intrinio-plans
- name: Intrinio Price Estimates
  plan_count: 0
  slug: intrinio-price-estimates
random_paper: 36
rate_limits:
- limit_count: 4
  name: Intrinio Rate Limits
  slug: intrinio-rate-limits
scopes:
- name: Intrinio Scopes
  scope_count: 1
  slug: intrinio-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 20.6
      score: 31.8
      weight: 0.15
    base: 50.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.46
  coverage:
    artifact_dirs: 29
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 52.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intrinio/intrinio-2026-08-17T082615.png
security:
- kind: authentication
  name: Intrinio Authentication
  slug: intrinio-authentication
  summary_line: apiKey/http-bearer/oauth2 · 4 schemes
- kind: domain-security
  name: Intrinio Domain Security
  slug: intrinio-domain-security
  summary_line: TLSv1.3
slug: intrinio
tags:
- Finance
- Financial Data
- Market Data
- Stocks
- Options
- Fundamentals
- ETFs
- Real-Time Data
website: https://intrinio.com/
---
