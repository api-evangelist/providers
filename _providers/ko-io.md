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
  trial: false
  try_now: false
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
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 2
  name: ko.io Agentic Access
  operation_count: 142
  slug: ko-io-agentic-access
  summary_line: 142 operations · 10 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Web-app account, keys and billing (console session, not API keys).
  name: ko.io Account API
  slug: ko-io-account-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Bulk export (Builder plan).
  name: ko.io Bulk API
  slug: ko-io-bulk-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: STOCK Act periodic transaction reports.
  name: ko.io Congress API
  slug: ko-io-congress-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Institutional holders of U.S. spot crypto ETFs.
  name: ko.io Crypto API
  slug: ko-io-crypto-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Aggregates used by the ko.io web app.
  name: ko.io Dashboards API
  slug: ko-io-dashboards-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: 'European market disclosures (Sweden, Netherlands, Denmark, United Kingdom): insider dealings, major holdings, short positions and annual reports, with per-row source credit.'
  name: ko.io Europe API
  slug: ko-io-europe-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: 'The EDGAR gateway: list filings and open source documents.'
  name: ko.io Filings API
  slug: ko-io-filings-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: N-PORT fund holdings.
  name: ko.io Funds API
  slug: ko-io-funds-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Federal prime-contract actions, issuer obligations and monthly link coverage.
  name: ko.io Government contracts API
  slug: ko-io-government-contracts-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Form 4 insider trades and Form 144 notices.
  name: ko.io Insiders API
  slug: ko-io-insiders-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: 13F filers, their holdings and history.
  name: ko.io Institutions API
  slug: ko-io-institutions-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Treasury, Federal Reserve, BLS, CFTC, FDIC, EIA and OFR series, plus FRED bond series and the MOVE index.
  name: ko.io Macro API
  slug: ko-io-macro-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Service health and dataset freshness.
  name: ko.io Meta API
  slug: ko-io-meta-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: '13F quarter research: holder changes, manager quarters, cohorts, insider signals, short stress and watch lists.'
  name: ko.io Research API
  slug: ko-io-research-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Resolve a name to a CIK, ticker or congress-member slug.
  name: ko.io Search API
  slug: ko-io-search-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: 13D / 13G, Form D and 8-K buybacks.
  name: ko.io SEC Filings API
  slug: ko-io-sec-filings-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Fails-to-deliver and Reg SHO threshold lists.
  name: ko.io Short Data API
  slug: ko-io-short-data-api
- baseURL: https://api.ko.io
  baseurl_source: declared
  description: Stocks, companies, prices, financials and institutional holders.
  name: ko.io Stocks API
  slug: ko-io-stocks-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/ko-io/agentic-access/ko-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ko-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ko-io/rules/ko-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ko-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ko-io/json-ld/ko-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ko-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ko-io/vocabulary/ko-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ko-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ko-io/data-model/ko-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ko-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://ko.io/terms/#acceptable-use-policy
- group: design
  href: https://artifacts.apis.io/ko-io/errors/ko-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ko-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ko-io/conformance/ko-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ko-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ko-io/llms/ko-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ko-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ko-io/mcp/ko-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ko-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ko-io/well-known/ko-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ko-io-security.txt
- group: agent
  href: https://artifacts.apis.io/ko-io/well-known/ko-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ko-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ko-io/hosts/ko-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ko-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ko-io/vendors/ko-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ko-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ko-io/authentication/ko-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ko-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ko-io/security/ko-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ko-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ko-io/security/ko-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ko-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ko.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ko.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://ko.io/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://ko.io/docs/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://ko.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ko.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ko.io/privacy/
created: '2026-11-13'
description: ko.io provides a clean record platform aggregating SEC 13F, insider, and congressional trading data. It offers REST and MCP APIs for institutions, stocks, insider trades, government contracts, and crypto ETF holdings, enabling AI agents and analysts to query ownership filings, track portfolio changes, and integrate compliance data. Free tier includes 200 daily calls across REST and MCP, with paid plans for higher volume and advanced features.
json_schemas:
- name: ApiEnvelope
  property_count: 2
  slug: ko-io-api-envelope
- name: FinancialsHistoricalResponse
  property_count: 2
  slug: ko-io-financials-historical-response
- name: GovAction
  property_count: 16
  slug: ko-io-gov-action
- name: GovFeedAction
  property_count: 19
  slug: ko-io-gov-feed-action
- name: GovMeta
  property_count: 26
  slug: ko-io-gov-meta
- name: GovSummary
  property_count: 8
  slug: ko-io-gov-summary
jsonld:
- class_count: 28
  name: Ko Io Context
  property_count: 205
  slug: ko-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ko.io.
  name: ko.io MCP Server
  slug: ko-io-mcp-yml
modified: '2026-11-13'
name: ko.io
nav: Providers
network: true
overview: 'ko.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Bulk API, Congress API, and 15 more. Tagged areas include Data, Finance, SEC, Analytics, and Company.


  The ko.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ko.io''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 19 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: ko.io API Rules
  rule_count: 55
  severity_counts:
    error: 35
    hint: 0
    info: 6
    warn: 14
  slug: ko-io-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 20.6
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.26
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 39.5
    discoverability: 81.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 5.6
      total: 18
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ko-io/ko-io-2026-12-08T223157.png
security:
- kind: authentication
  name: ko.io Authentication
  slug: ko-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ko.io Domain Security
  slug: ko-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ko.io Vulnerability Disclosure
  slug: ko-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ko-io
tags:
- Data
- Finance
- SEC
- Analytics
- Company
website: https://ko.io/
---
