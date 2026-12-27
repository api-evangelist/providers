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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
api_count: 9
apis:
- baseURL: https://api.equibles.com
  baseurl_source: declared
  description: The Equibles API API from Equibles — 1 operation(s) for equibles api.
  name: Equibles Equibles API
  slug: equibles-equibles-api-api
- baseURL: https://api.equibles.com
  baseurl_source: declared
  description: The Etfs API from Equibles — 2 operation(s) for etfs.
  name: Equibles Etfs API
  slug: equibles-etfs-api
- baseURL: https://api.equibles.com
  baseurl_source: declared
  description: The Fda API from Equibles — 1 operation(s) for fda.
  name: Equibles Fda API
  slug: equibles-fda-api
- baseURL: https://api.equibles.com
  baseurl_source: declared
  description: The Funds API from Equibles — 1 operation(s) for funds.
  name: Equibles Funds API
  slug: equibles-funds-api
- baseURL: https://api.equibles.com
  baseurl_source: declared
  description: The Investment Advisers API from Equibles — 1 operation(s) for investment advisers.
  name: Equibles Investment Advisers API
  slug: equibles-investment-advisers-api
- baseURL: https://api.equibles.com
  baseurl_source: declared
  description: The Ipos API from Equibles — 1 operation(s) for ipos.
  name: Equibles Ipos API
  slug: equibles-ipos-api
- baseURL: https://api.equibles.com
  baseurl_source: declared
  description: The Short Interest API from Equibles — 1 operation(s) for short interest.
  name: Equibles Short Interest API
  slug: equibles-short-interest-api
- baseURL: https://api.equibles.com
  baseurl_source: declared
  description: The Short Volume API from Equibles — 1 operation(s) for short volume.
  name: Equibles Short Volume API
  slug: equibles-short-volume-api
- baseURL: https://api.equibles.com
  baseurl_source: declared
  description: The Stocks API from Equibles — 3 operation(s) for stocks.
  name: Equibles Stocks API
  slug: equibles-stocks-api
artifact_total: 23
common:
- group: operate
  href: https://artifacts.apis.io/equibles/rate-limits/equibles-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/equibles-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/equibles/plans/equibles-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/equibles-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/equibles/rules/equibles-rules.yml
  title: ''
  type: Spectral
  url: rules/equibles-rules.yml
- group: design
  href: https://artifacts.apis.io/equibles/json-ld/equibles-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/equibles-context.jsonld
- group: design
  href: https://artifacts.apis.io/equibles/vocabulary/equibles-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/equibles-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/equibles/data-model/equibles-data-model.yml
  title: ''
  type: DataModel
  url: data-model/equibles-data-model.yml
- group: operate
  href: https://artifacts.apis.io/equibles/changelog/equibles-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/equibles-changelog.yml
- group: design
  href: https://artifacts.apis.io/equibles/conventions/equibles-conventions.yml
  title: ''
  type: Conventions
  url: conventions/equibles-conventions.yml
- group: auth
  href: https://artifacts.apis.io/equibles/authentication/equibles-authentication.yml
  title: ''
  type: Authentication
  url: authentication/equibles-authentication.yml
- group: design
  href: https://artifacts.apis.io/equibles/conformance/equibles-conformance.yml
  title: ''
  type: Conformance
  url: conformance/equibles-conformance.yml
- group: agent
  href: https://artifacts.apis.io/equibles/llms/equibles-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/equibles-llms.txt
- group: agent
  href: https://artifacts.apis.io/equibles/mcp/equibles-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/equibles-mcp.yml
- group: agent
  href: https://artifacts.apis.io/equibles/well-known/equibles-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/equibles-well-known.yml
- group: other
  href: https://artifacts.apis.io/equibles/hosts/equibles-hosts.yml
  title: ''
  type: Hosts
  url: hosts/equibles-hosts.yml
- group: other
  href: https://artifacts.apis.io/equibles/vendors/equibles-vendors.yml
  title: ''
  type: Vendors
  url: vendors/equibles-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://equibles.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://equibles.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://equibles.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://equibles.com/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://equibles.com/docs/api
- group: auth
  href: https://artifacts.apis.io/equibles/security/equibles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equibles-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equibles.com
- group: docs
  title: ''
  type: Documentation
  url: https://equibles.com/docs
- group: company
  title: ''
  type: Blog
  url: https://equibles.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://equibles.com/pricing
- group: commercial
  href: https://artifacts.apis.io/equibles/terms/equibles-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/equibles-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/equibles/privacy/equibles-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/equibles-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/equibles/eligibility/equibles-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/equibles-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/equibles/ai-preferences/equibles-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/equibles-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/equibles/data-license/equibles-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/equibles-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://equibles.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-05'
description: Equibles provides a platform for researching US stocks, offering access to SEC filings, earnings call transcripts, 13F holdings, insider and congressional trades, and AI-driven analysis via ALVIS. Users can query financial data through a REST API and integrate with AI assistants like ChatGPT, Claude, or Cursor. The service includes free starter access and comprehensive documentation for developers.
finops:
- has_sources: true
  method: derived
  name: Equibles Finops
  primary_unit: subscription
  service_category: ''
  slug: equibles-finops
  template: false
image: https://equibles.com/images/og-default.png
json_schemas:
- name: GetV1EtfsSpyHoldingsResponse
  property_count: 2
  slug: equibles-get-v1-etfs-spy-holdings-response
- name: GetV1EtfsSpyResponse
  property_count: 1
  slug: equibles-get-v1-etfs-spy-response
- name: GetV1IposIpoidResponse
  property_count: 16
  slug: equibles-get-v1-ipos-ipoid-response
- name: GetV1StocksAaplPricesResponse
  property_count: 2
  slug: equibles-get-v1-stocks-aapl-prices-response
- name: GetV1V1IdResponse
  property_count: 1
  slug: equibles-get-v1-v1-id-response
jsonld:
- class_count: 5
  name: Equibles Context
  property_count: 22
  slug: equibles-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.equibles.com.
  name: Equibles MCP Server
  slug: equibles-mcp-yml
modified: '2026-10-05'
name: Equibles
nav: Providers
network: true
overview: 'Equibles is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Equibles API, Etfs API, Fda API, and 6 more. Tagged areas include Company, Finance, Data, and Stocks.


  The Equibles catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Equibles'' developer surface includes changelog, authentication, API reference, documentation, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: Equibles Plans Pricing
  plan_count: 2
  slug: equibles-plans-pricing
- name: Equibles Price Estimates
  plan_count: 0
  slug: equibles-price-estimates
random_paper: 18
rate_limits:
- limit_count: 1
  name: Equibles Rate Limits
  slug: equibles-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Equibles API Rules
  rule_count: 10
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 0
  slug: equibles-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 42.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.83
  coverage:
    artifact_dirs: 30
    catalog_earned: 79.0
    catalog_earned_first_party: 16.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 19.7
    contract_quality: 29.3
    developer_ergonomics: 30.2
    discoverability: 71.7
    operational_transparency: 33.3
  previous_composite: 42.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 10
      marker_coverage: 100.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/equibles/equibles-2026-11-03T131610.png
security:
- kind: authentication
  name: Equibles Authentication
  slug: equibles-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Equibles Domain Security
  slug: equibles-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: equibles
tags:
- Company
- Finance
- Data
- Stocks
website: https://equibles.com
---
