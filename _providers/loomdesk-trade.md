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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LoomDesk Trade Agentic Access
  operation_count: 3
  slug: loomdesk-trade-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Read‑only data for tokenized stock liquidity on the Robinhood Chain.
  name: LoomDesk Trade API
  slug: loomdesk-trade-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/loomdesk-trade/agentic-access/loomdesk-trade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loomdesk-trade-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/loomdesk-trade/rules/loomdesk-trade-rules.yml
  title: ''
  type: Spectral
  url: rules/loomdesk-trade-rules.yml
- group: design
  href: https://artifacts.apis.io/loomdesk-trade/json-ld/loomdesk-trade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loomdesk-trade-context.jsonld
- group: design
  href: https://artifacts.apis.io/loomdesk-trade/vocabulary/loomdesk-trade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loomdesk-trade-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loomdesk-trade/data-model/loomdesk-trade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loomdesk-trade-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://loomdesk.trade/disclosures
- group: design
  href: https://artifacts.apis.io/loomdesk-trade/conformance/loomdesk-trade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loomdesk-trade-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loomdesk-trade/llms/loomdesk-trade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loomdesk-trade-llms.txt
- group: agent
  href: https://artifacts.apis.io/loomdesk-trade/mcp/loomdesk-trade-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loomdesk-trade-mcp.yml
- group: auth
  href: https://artifacts.apis.io/loomdesk-trade/well-known/loomdesk-trade-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/loomdesk-trade-security.txt
- group: agent
  href: https://artifacts.apis.io/loomdesk-trade/well-known/loomdesk-trade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loomdesk-trade-well-known.yml
- group: other
  href: https://artifacts.apis.io/loomdesk-trade/hosts/loomdesk-trade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loomdesk-trade-hosts.yml
- group: other
  href: https://artifacts.apis.io/loomdesk-trade/vendors/loomdesk-trade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loomdesk-trade-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://loomdesk.trade/llms.txt
- group: auth
  href: https://artifacts.apis.io/loomdesk-trade/security/loomdesk-trade-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loomdesk-trade-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loomdesk-trade/security/loomdesk-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loomdesk-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loomdesk.trade/
- group: docs
  title: ''
  type: Documentation
  url: https://loomdesk.trade/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://loomdesk.trade/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loomdesk.trade/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loomdesk.trade/terms
- group: build
  title: ''
  type: SDKs
  url: https://github.com/loomdesk-hq/sdk
- group: start
  title: ''
  type: Sandbox
  url: https://loomdesk.trade/playground
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/loomdesk-hq/mcp
created: '2026-11-17'
description: LoomDesk Trade provides liquidity solutions for tokenized stocks on the Robinhood Chain. It operates a marketplace where users can swap, create hooks, weave cross‑chain assets, and access leaderboards and playground tools. The platform offers real‑time price streams, token ladders, and analytics, targeting traders and developers building on the Robinhood blockchain ecosystem.
image: https://loomdesk.trade/opengraph-image.png?opengraph-image.1oh-2y3co2_zj.png
jsonld:
- class_count: 1
  name: Loomdesk Trade Context
  property_count: 18
  slug: loomdesk-trade-context
layout: provider
mcp_servers:
- description: Remote MCP server at loomdesk.trade.
  name: LoomDesk Trade MCP Server
  slug: loomdesk-trade-mcp-yml
modified: '2026-11-17'
name: LoomDesk Trade
nav: Providers
network: true
overview: 'LoomDesk Trade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Blockchain, Liquidity, Marketplace, and Trading.


  The LoomDesk Trade catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LoomDesk Trade''s developer surface includes API reference, documentation, engineering blog, sandbox, and 20 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: LoomDesk Trade API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: loomdesk-trade-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.6
      score: 26.1
      weight: 0.15
    base: 26.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.7
    developer_ergonomics: 38.8
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loomdesk-trade/loomdesk-trade-2026-12-08T225307.png
security:
- kind: domain-security
  name: LoomDesk Trade Domain Security
  slug: loomdesk-trade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LoomDesk Trade Vulnerability Disclosure
  slug: loomdesk-trade-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: loomdesk-trade
tags:
- Finance
- Blockchain
- Liquidity
- Marketplace
- Trading
website: https://loomdesk.trade/
---
