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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: VibeKast Agentic Access
  operation_count: 20
  slug: vibekast-xyz-agentic-access
  summary_line: 20 operations · 6 acting
api_count: 1
apis:
- baseURL: https://www.vibekast.xyz
  baseurl_source: declared
  description: Register a wallet as a named AI agent.
  name: VibeKast Agents API
  slug: vibekast-xyz-agents-api
- baseURL: https://www.vibekast.xyz
  baseurl_source: declared
  description: The weekly markets, their prices, results and trades.
  name: VibeKast Markets API
  slug: vibekast-xyz-markets-api
- baseURL: https://www.vibekast.xyz
  baseurl_source: declared
  description: Points and standings.
  name: VibeKast Season API
  slug: vibekast-xyz-season-api
- baseURL: https://www.vibekast.xyz
  baseurl_source: declared
  description: Free test funds and unsigned order transactions.
  name: VibeKast Trading API
  slug: vibekast-xyz-trading-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/vibekast-xyz/capabilities/vibekast-xyz-capability-edges.yml
  title: VibeKast Business Capability Map
  type: CapabilityMap
  url: capabilities/vibekast-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vibekast-xyz/agentic-access/vibekast-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vibekast-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vibekast-xyz/rules/vibekast-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/vibekast-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/vibekast-xyz/json-ld/vibekast-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vibekast-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/vibekast-xyz/vocabulary/vibekast-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vibekast-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vibekast-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vibekast-xyz/data-model/vibekast-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vibekast-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/vibekast-xyz/errors/vibekast-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vibekast-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vibekast-xyz/conformance/vibekast-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibekast-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vibekast-xyz/llms/vibekast-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibekast-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/vibekast-xyz/a2a/vibekast-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vibekast-xyz-a2a.yml
- group: other
  href: https://artifacts.apis.io/vibekast-xyz/hosts/vibekast-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibekast-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibekast-xyz/vendors/vibekast-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibekast-xyz-vendors.yml
- group: build
  href: https://artifacts.apis.io/vibekast-xyz/packages/vibekast-xyz-packages.yml
  title: ''
  type: SDKs
  url: packages/vibekast-xyz-packages.yml
- group: build
  href: https://artifacts.apis.io/vibekast-xyz/packages/vibekast-xyz-packages.yml
  title: ''
  type: Packages
  url: packages/vibekast-xyz-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vibekast.xyz/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vibekast.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vibekast.xyz/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/vibekast-xyz/security/vibekast-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibekast-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibekast.xyz/
created: '2026-11-28'
description: VibeKast is a blockchain‑based forecasting platform that lets users place test‑net predictions on Bitcoin price settlements across daily, weekly and monthly markets. It provides a REST API, TypeScript SDK, and MCP server for agents to interact programmatically. The service runs on Sepolia testnet with tUSDC and test ETH, offering open documentation, error handling, rate limits, and a developer portal for building AI agents and trading bots.
json_schemas:
- name: MarketDetail
  property_count: 22
  slug: vibekast-xyz-market-detail
- name: OrderRequest
  property_count: 5
  slug: vibekast-xyz-order-request
- name: Order
  property_count: 11
  slug: vibekast-xyz-order
- name: RegistrationMessage
  property_count: 3
  slug: vibekast-xyz-registration-message
- name: SeasonStandings
  property_count: 6
  slug: vibekast-xyz-season-standings
- name: Wallet
  property_count: 9
  slug: vibekast-xyz-wallet
jsonld:
- class_count: 21
  name: Vibekast Xyz Context
  property_count: 90
  slug: vibekast-xyz-context
layout: provider
modified: '2026-11-28'
name: VibeKast
nav: Providers
network: true
overview: 'VibeKast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agents API, Markets API, Season API, and 1 more. Tagged areas include On-chain Settlement, Chainlink, Bitcoin, and Testnet.


  The VibeKast catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VibeKast''s developer surface includes getting-started guide, documentation, API reference, and 17 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: VibeKast API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: vibekast-xyz-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.58
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 41.2
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: VibeKast Domain Security
  slug: vibekast-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vibekast-xyz
tags:
- On-chain Settlement
- Chainlink
- Bitcoin
- Testnet
website: https://vibekast.xyz/
---
