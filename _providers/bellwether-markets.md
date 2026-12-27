---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: bellwether-markets Agentic Access
  operation_count: 4
  slug: bellwether-markets-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Unified prediction-market data API aggregating Kalshi and Polymarket.
  name: Bellwether Markets API
  slug: bellwether-markets-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/bellwether-markets/agentic-access/bellwether-markets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bellwether-markets-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bellwether-markets/rules/bellwether-markets-rules.yml
  title: ''
  type: Spectral
  url: rules/bellwether-markets-rules.yml
- group: design
  href: https://artifacts.apis.io/bellwether-markets/json-ld/bellwether-markets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bellwether-markets-context.jsonld
- group: design
  href: https://artifacts.apis.io/bellwether-markets/vocabulary/bellwether-markets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bellwether-markets-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bellwether-markets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bellwether-markets/data-model/bellwether-markets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bellwether-markets-data-model.yml
- group: design
  href: https://artifacts.apis.io/bellwether-markets/errors/bellwether-markets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bellwether-markets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bellwether-markets/conformance/bellwether-markets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bellwether-markets-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bellwether-markets/mcp/bellwether-markets-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bellwether-markets-mcp.yml
- group: other
  href: https://artifacts.apis.io/bellwether-markets/hosts/bellwether-markets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bellwether-markets-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bellwether-markets/security/bellwether-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bellwether-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bellwether.markets/
- group: docs
  title: ''
  type: Documentation
  url: https://bellwether.markets/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.bellwether.markets/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://buy.stripe.com/eVq28s7MKbIg5J64mk3cc01
created: '2026-10-30'
description: Bellwether Markets provides a unified API that aggregates prediction market data from major platforms like Kalshi and Polymarket. By normalizing disparate schemas into a single, developer‑friendly REST and MCP interface, it enables easy access to market listings, detailed market data, and cross‑venue arbitrage opportunities. The service offers free tier access with generous rate limits, supporting both real‑time data retrieval and integration into AI agents for automated trading strategies. Backed by YC and built after Polymarket’s acquisition, Bellwether aims to simplify the fragmented prediction market landscape for developers and traders alike.
jsonld:
- class_count: 2
  name: Bellwether Markets Context
  property_count: 6
  slug: bellwether-markets-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.baseframelabs.com.
  name: bellwether-markets MCP Server
  slug: bellwether-markets-mcp-yml
modified: '2026-10-30'
name: bellwether-markets
nav: Providers
network: true
overview: 'bellwether-markets is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Prediction-Market, Fintech, and Data Aggregation.


  The bellwether-markets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  bellwether-markets'' developer surface includes documentation, API reference, pricing, and 12 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: bellwether-markets API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: bellwether-markets-rules
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 15.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 18.0
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bellwether-markets/bellwether-markets-2026-11-03T121646.png
security:
- kind: domain-security
  name: bellwether-markets Domain Security
  slug: bellwether-markets-domain-security
  summary_line: TLSv1.3
slug: bellwether-markets
tags:
- Company
- Prediction-Market
- Fintech
- Data Aggregation
website: https://bellwether.markets/
---
