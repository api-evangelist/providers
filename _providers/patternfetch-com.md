---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Market-State Brief API providing stock, ETF, and crypto ticker summaries.
  name: Patternfetch API
  slug: patternfetch-api
- baseURL: https://patternfetch.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'Agent-first API + MCP: a stock, ETF, or crypto ticker + timeframe -> a token-compact market-state brief (compact candles, chart/candlestick patterns, support/resistance, regime, interpreted indicators'
  name: patternfetch Api API
  slug: patternfetch-api-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/patternfetch-com/rules/patternfetch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/patternfetch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/patternfetch-com/json-ld/patternfetch-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/patternfetch-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/patternfetch-com/vocabulary/patternfetch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/patternfetch-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/patternfetch-com/conformance/patternfetch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patternfetch-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/patternfetch-com/plans/patternfetch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patternfetch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/patternfetch-com/data-model/patternfetch-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/patternfetch-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/patternfetch-com/authentication/patternfetch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/patternfetch-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/patternfetch-com/errors/patternfetch-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/patternfetch-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/patternfetch-com/llms/patternfetch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patternfetch-com-llms.txt
- group: other
  href: https://artifacts.apis.io/patternfetch-com/a2a/patternfetch-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/patternfetch-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/patternfetch-com/mcp/patternfetch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/patternfetch-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/patternfetch-com/well-known/patternfetch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patternfetch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/patternfetch-com/hosts/patternfetch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patternfetch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/patternfetch-com/vendors/patternfetch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/patternfetch-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://patternfetch.com/media/digest.mp4
- group: auth
  href: https://artifacts.apis.io/patternfetch-com/security/patternfetch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patternfetch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patternfetch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://patternfetch.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://patternfetch.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patternfetch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patternfetch.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://patternfetch.com/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MarvinRey7879
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/workspace/patternfetch
- group: commercial
  href: https://artifacts.apis.io/patternfetch-com/terms/patternfetch-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/patternfetch-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/patternfetch-com/privacy/patternfetch-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/patternfetch-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/patternfetch-com/eligibility/patternfetch-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/patternfetch-com-eligibility.yml
created: '2026-10-30'
description: Patternfetch provides a Market-State Brief API and MCP for stocks, ETFs, and crypto. It delivers concise market state summaries, pattern frequencies, and indicator interpretations in a token-efficient format, enabling developers to integrate market insights without handling raw candle data. The service offers endpoints for ticker data across multiple timeframes, pricing details, and comprehensive documentation, targeting fintech applications, trading bots, and analytics platforms.
image: https://patternfetch.com/og.png
json_schemas:
- name: Brief
  property_count: 6
  slug: patternfetch-com-brief
- name: MultiQuery
  property_count: 4
  slug: patternfetch-com-multi-query
- name: MultiResponse
  property_count: 6
  slug: patternfetch-com-multi-response
- name: Query
  property_count: 4
  slug: patternfetch-com-query
- name: ScanRequest
  property_count: 7
  slug: patternfetch-com-scan-request
- name: WatchSubscription
  property_count: 13
  slug: patternfetch-com-watch-subscription
jsonld:
- class_count: 17
  name: Patternfetch Com Context
  property_count: 70
  slug: patternfetch-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at patternfetch.com.
  name: patternfetch-com MCP Server
  slug: patternfetch-com-mcp-yml
modified: '2026-10-30'
name: patternfetch-com
nav: Providers
network: true
overview: 'patternfetch-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including patternfetch Api API, and 1 more. Tagged areas include Fintech, Market Data, Stocks, and Cryptocurrency.


  The patternfetch-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  patternfetch-com''s developer surface includes authentication, documentation, pricing, support, and 23 more developer resources.'
plans:
- name: patternfetch-com Plans Pricing
  plan_count: 2
  slug: patternfetch-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: patternfetch-com API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 2
  slug: patternfetch-com-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.19
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/patternfetch-com/patternfetch-com-2026-11-03T141004.png
security:
- kind: authentication
  name: patternfetch-com Authentication
  slug: patternfetch-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: patternfetch-com Domain Security
  slug: patternfetch-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: patternfetch-com
tags:
- Fintech
- Market Data
- Stocks
- Cryptocurrency
website: https://patternfetch.com/
---
