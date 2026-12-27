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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP API providing liquidation radar, native depth and swap tools for AI agents.
  name: HyperNatt Terminal API
  slug: hypernatt-terminal-api
- description: 'HYPERNATT API Gateway API: 69 operations.'
  name: HYPERNATT API Gateway API
  slug: hypernatt-api-gateway-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/hypernatt-com/rules/hypernatt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hypernatt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hypernatt-com/json-ld/hypernatt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hypernatt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hypernatt-com/vocabulary/hypernatt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hypernatt-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hypernatt-com/data-model/hypernatt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hypernatt-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/DIALLOUBE-RESEARCH/hypernatt-terminal/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/hypernatt-com/errors/hypernatt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hypernatt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hypernatt-com/conformance/hypernatt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypernatt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hypernatt-com/llms/hypernatt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypernatt-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hypernatt-com/a2a/hypernatt-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hypernatt-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hypernatt-com/mcp/hypernatt-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hypernatt-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hypernatt-com/well-known/hypernatt-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypernatt-com-security.txt
- group: agent
  href: https://artifacts.apis.io/hypernatt-com/well-known/hypernatt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hypernatt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hypernatt-com/hosts/hypernatt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypernatt-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hypernatt.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hypernatt.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DIALLOUBE-RESEARCH
- group: docs
  title: ''
  type: Documentation
  url: https://hypernatt.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hypernatt.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/hypernatt-com/security/hypernatt-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hypernatt-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hypernatt-com/security/hypernatt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypernatt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypernatt.com/
created: '2026-11-11'
description: HyperNatt provides AI‑agent tools for crypto markets, offering a liquidation radar, recorded BTC/ETH liquidity data, wall history, aggressor flow analytics, and cross‑chain swaps via LI.FI. The platform delivers free daily tool trials and paid data calls at 0.001 USDC per request, targeting developers building trading agents on Hyperliquid.
image: https://hypernatt.com/favicon.png?v=hn20260926
jsonld:
- class_count: 2
  name: Hypernatt Com Context
  property_count: 4
  slug: hypernatt-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at hypernatt.com.
  name: HyperNatt MCP Server
  slug: hypernatt-com-mcp-yml
modified: '2026-11-11'
name: HyperNatt
nav: Providers
network: true
overview: 'HyperNatt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API Gateway API, and 1 more. Tagged areas include Artificial Intelligence, Cryptocurrency, Trading, Data, and Agent Tools.


  The HyperNatt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HyperNatt''s developer surface includes documentation, API reference, and 19 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: HyperNatt API Rules
  rule_count: 31
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 3
  slug: hypernatt-com-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 20.6
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.33
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 39.7
    developer_ergonomics: 16.3
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hypernatt-com/hypernatt-com-2026-12-08T215634.png
security:
- kind: domain-security
  name: HyperNatt Domain Security
  slug: hypernatt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HyperNatt Vulnerability Disclosure
  slug: hypernatt-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hypernatt-com
tags:
- Artificial Intelligence
- Cryptocurrency
- Trading
- Data
- Agent Tools
- Company
website: https://hypernatt.com/
---
