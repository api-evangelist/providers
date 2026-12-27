---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: routheus-xyz Agentic Access
  operation_count: 3
  slug: routheus-xyz-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://routheus.xyz
  baseurl_source: declared
  description: The Router API from routheus-xyz — 1 operation(s) for router.
  name: routheus-xyz Router API
  slug: routheus-xyz-router-api
- baseURL: https://routheus.xyz
  baseurl_source: declared
  description: The Tokens API from routheus-xyz — 2 operation(s) for tokens.
  name: routheus-xyz Tokens API
  slug: routheus-xyz-tokens-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/routheus-xyz/capabilities/routheus-xyz-capability-edges.yml
  title: routheus-xyz Business Capability Map
  type: CapabilityMap
  url: capabilities/routheus-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/routheus-xyz/agentic-access/routheus-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/routheus-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/routheus-xyz/rules/routheus-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/routheus-xyz-rules.yml
- group: agent
  href: https://artifacts.apis.io/routheus-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/routheus-xyz/errors/routheus-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/routheus-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/routheus-xyz/conformance/routheus-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/routheus-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/routheus-xyz/llms/routheus-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/routheus-xyz-llms.txt
- group: build
  href: https://artifacts.apis.io/routheus-xyz/mcp/routheus-xyz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/routheus-xyz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/routheus-xyz/mcp/routheus-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/routheus-xyz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/routheus-xyz/well-known/routheus-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/routheus-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/routheus-xyz/hosts/routheus-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/routheus-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/routheus-xyz/vendors/routheus-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/routheus-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/routheus-xyz/security/routheus-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routheus-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://routheus.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://routheus.xyz/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://routheus.xyz/openapi.json
- group: operate
  title: ''
  type: StatusPage
  url: https://routheus.xyz/health
created: '2026-10-31'
description: 'Live DEX token prices and best‑route swap quotes across 13 EVM chains (Base, Ethereum, Arbitrum, BSC, Optimism, Polygon and more). Sub‑millisecond answers from our own real‑time pool‑state engine, not a proxy. Executable swap calldata (Permit2), simulation‑verified quotes, chained‑state arb quoting, token metadata, token search, DEX pools. For AI agents: pay per call in USDC on Base, Polygon, Arbitrum, Avalanche or Solana via x402 — no API keys, no subscription. From $0.001 per call; failed answers are free.'
image: https://routheus.xyz/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at routheus.xyz.
  name: routheus-xyz MCP Server
  slug: routheus-xyz-mcp-yml
modified: '2026-10-31'
name: routheus-xyz
nav: Providers
network: true
overview: 'routheus-xyz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Router API and Tokens API. Tagged areas include Company, DeFi, Cryptocurrency, Decentralized Exchange, and Multi-Chain.


  The routheus-xyz catalog on APIs.io includes 1 Spectral governance ruleset.


  routheus-xyz''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: routheus-xyz API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: routheus-xyz-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.24
      facet: regulatory
      mean: 20.6
      score: 5.7
      weight: 0.15
    base: 26.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 48.7
    developer_ergonomics: 14.4
    discoverability: 85.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/routheus-xyz/routheus-xyz-2026-11-03T142431.png
security:
- kind: domain-security
  name: routheus-xyz Domain Security
  slug: routheus-xyz-domain-security
  summary_line: DNSSEC
slug: routheus-xyz
tags:
- Company
- DeFi
- Cryptocurrency
- Decentralized Exchange
- Multi-Chain
- Swap
website: https://routheus.xyz/
---
