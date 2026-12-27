---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Quantustik Agentic Access
  operation_count: 18
  slug: quantustik-com-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://quantustik.com/api/v1
  baseurl_source: declared
  description: The public-v1 API from Quantustik — 18 operation(s) for public-v1.
  name: Quantustik Public V1 API
  slug: quantustik-com-public-v1-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/quantustik-com/capabilities/quantustik-com-capability-edges.yml
  title: Quantustik Business Capability Map
  type: CapabilityMap
  url: capabilities/quantustik-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quantustik-com/agentic-access/quantustik-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quantustik-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/quantustik-com/plans/quantustik-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantustik-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quantustik-com/rules/quantustik-com-rules.yml
  title: ''
  type: Spectral
  url: rules/quantustik-com-rules.yml
- group: design
  href: https://artifacts.apis.io/quantustik-com/json-ld/quantustik-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quantustik-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/quantustik-com/vocabulary/quantustik-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quantustik-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quantustik-com/data-model/quantustik-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quantustik-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/quantustik-com/errors/quantustik-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quantustik-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quantustik-com/conformance/quantustik-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quantustik-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quantustik-com/llms/quantustik-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantustik-com-llms.txt
- group: other
  href: https://artifacts.apis.io/quantustik-com/a2a/quantustik-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/quantustik-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/quantustik-com/mcp/quantustik-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quantustik-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quantustik-com/well-known/quantustik-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quantustik-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/quantustik-com/hosts/quantustik-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quantustik-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/quantustik-com/vendors/quantustik-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quantustik-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quantustik-com/security/quantustik-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantustik-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantustik.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://quantustik.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://quantustik.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://quantustik.com/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://quantustik.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quantustik.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quantustik.com/privacy
created: '2026-11-22'
description: Quantustik provides S&P 500 market data via a REST API and an MCP server for AI agents, notebooks, and apps. It delivers real‑time prices, historical price series, fundamentals, dividends, analyst coverage, SEC filings, insider and congressional trades, macro‑economic series, market indicators such as VIX and credit spreads, and explanatory context with timestamps. Paid plans add higher API capacity and extended history. The service emphasizes transparent sourcing and plain‑English explanations for investors and developers.
image: https://quantustik.com/og-image.png
json_schemas:
- name: CorrelationMatrixResponse
  property_count: 8
  slug: quantustik-com-correlation-matrix-response
- name: DividendHistory
  property_count: 8
  slug: quantustik-com-dividend-history
- name: EarningsResponse
  property_count: 6
  slug: quantustik-com-earnings-response
- name: FearGreedResponse
  property_count: 3
  slug: quantustik-com-fear-greed-response
- name: FinancialStatements
  property_count: 13
  slug: quantustik-com-financial-statements
- name: MarketConditionsResponse
  property_count: 2
  slug: quantustik-com-market-conditions-response
jsonld:
- class_count: 18
  name: Quantustik Com Context
  property_count: 79
  slug: quantustik-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at quantustik.com.
  name: Quantustik MCP Server
  slug: quantustik-com-mcp-yml
modified: '2026-11-22'
name: Quantustik
nav: Providers
network: true
overview: 'Quantustik publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public V1 API. Tagged areas include Company, Market Data, S And P 500, and Finance.


  The Quantustik catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quantustik''s developer surface includes documentation, API reference, pricing, and 20 more developer resources.'
plans:
- name: Quantustik Plans Pricing
  plan_count: 3
  slug: quantustik-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Quantustik API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: quantustik-com-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 20.6
      score: 19.8
      weight: 0.15
    base: 41.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Quantustik Domain Security
  slug: quantustik-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: quantustik-com
tags:
- Company
- Market Data
- S And P 500
- Finance
website: https://quantustik.com/
---
