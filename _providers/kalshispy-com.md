---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KalshiSpy Agentic Access
  operation_count: 11
  slug: kalshispy-com-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://kalshispy.com
  baseurl_source: declared
  description: 'Bearer API key (`Authorization: Bearer ks_live_…`). One request = one unit of the daily quota; `X-RateLimit-*` headers report it, and `X-PayG-Month-*` the month of a pay-as-you-go account’s extra requ'
  name: KalshiSpy Live (API key) API
  slug: kalshispy-com-live-api-key-api
- baseURL: https://kalshispy.com
  baseurl_source: declared
  description: 'Works without a key and is never CDN-cached, because the answer depends on the key: settled wins only without one; an Elite or Lifetime key adds open markets and uses 1 quota unit. Key problems are re'
  name: KalshiSpy Market search (key optional) API
  slug: kalshispy-com-market-search-key-optional-api
- baseURL: https://kalshispy.com
  baseurl_source: declared
  description: No authentication. CDN-cached, per-IP rate limited (60/min), with a daily amount of answers per address; an Elite or Lifetime key lifts it.
  name: KalshiSpy Public API
  slug: kalshispy-com-public-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/kalshispy-com/capabilities/kalshispy-com-capability-edges.yml
  title: KalshiSpy Business Capability Map
  type: CapabilityMap
  url: capabilities/kalshispy-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kalshispy-com/agentic-access/kalshispy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kalshispy-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kalshispy-com/plans/kalshispy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kalshispy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kalshispy-com/rules/kalshispy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kalshispy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kalshispy-com/json-ld/kalshispy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kalshispy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kalshispy-com/vocabulary/kalshispy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kalshispy-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kalshispy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kalshispy-com/data-model/kalshispy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kalshispy-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kalshispy-com/authentication/kalshispy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kalshispy-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/kalshispy-com/errors/kalshispy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kalshispy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kalshispy-com/conformance/kalshispy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kalshispy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kalshispy-com/llms/kalshispy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kalshispy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kalshispy-com/mcp/kalshispy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kalshispy-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/kalshispy-com/hosts/kalshispy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kalshispy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kalshispy-com/vendors/kalshispy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kalshispy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kalshispy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kalshispy.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://kalshispy.com/developers
- group: auth
  href: https://artifacts.apis.io/kalshispy-com/security/kalshispy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kalshispy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kalshispy.com/
created: '2026-11-13'
description: KalshiSpy provides trader analytics and market‑consensus data for Kalshi prediction markets, offering a public REST API and MCP server for AI agents. It surfaces verified top traders’ positions, includes documentation for developers, terms of service, privacy policy, and pricing plans. The service aims to bring transparent market insights to users and AI applications.
image: https://kalshispy.com/og-2.png
json_schemas:
- name: HotMarkets
  property_count: 3
  slug: kalshispy-com-hot-markets
- name: LiveMarket
  property_count: 22
  slug: kalshispy-com-live-market
- name: MarketSearch
  property_count: 5
  slug: kalshispy-com-market-search
- name: Stats
  property_count: 10
  slug: kalshispy-com-stats
- name: TradeSearch
  property_count: 3
  slug: kalshispy-com-trade-search
- name: Watchlist
  property_count: 3
  slug: kalshispy-com-watchlist
jsonld:
- class_count: 23
  name: Kalshispy Com Context
  property_count: 125
  slug: kalshispy-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at kalshispy.com.
  name: KalshiSpy MCP Server
  slug: kalshispy-com-mcp-yml
modified: '2026-11-13'
name: KalshiSpy
nav: Providers
network: true
overview: 'KalshiSpy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Live (API key) API, Market search (key optional) API, and Public API. Tagged areas include Company, Analytics, Finance, Prediction-Market, and Artificial Intelligence.


  The KalshiSpy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KalshiSpy''s developer surface includes authentication, API reference, and 18 more developer resources.'
plans:
- name: KalshiSpy Plans Pricing
  plan_count: 3
  slug: kalshispy-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: KalshiSpy API Rules
  rule_count: 70
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 1
  slug: kalshispy-com-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 42.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.83
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 24.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kalshispy-com/kalshispy-com-2026-12-08T222352.png
security:
- kind: authentication
  name: KalshiSpy Authentication
  slug: kalshispy-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: KalshiSpy Domain Security
  slug: kalshispy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kalshispy-com
tags:
- Company
- Analytics
- Finance
- Prediction-Market
- Artificial Intelligence
website: https://kalshispy.com/
---
