---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RBX Invest Agentic Access
  operation_count: 19
  slug: rbxinvest-com-agentic-access
  summary_line: 19 operations · 1 acting
api_count: 1
apis:
- baseURL: https://rbxinvest.com
  baseurl_source: declared
  description: Guides and market reports, as Markdown.
  name: RBX Invest Articles API
  slug: rbxinvest-com-articles-api
- baseURL: https://rbxinvest.com
  baseurl_source: declared
  description: Catalog rollups for a single Roblox creator.
  name: RBX Invest Creators API
  slug: rbxinvest-com-creators-api
- baseURL: https://rbxinvest.com
  baseurl_source: declared
  description: Documents an agent reads to find the rest.
  name: RBX Invest Discovery API
  slug: rbxinvest-com-discovery-api
- baseURL: https://rbxinvest.com
  baseurl_source: declared
  description: Per-item analytics for a single Roblox Limited.
  name: RBX Invest Items API
  slug: rbxinvest-com-items-api
- baseURL: https://rbxinvest.com
  baseurl_source: declared
  description: The Model Context Protocol endpoint, for agents that call tools rather than read documents.
  name: RBX Invest MCP API
  slug: rbxinvest-com-mcp-api
- baseURL: https://rbxinvest.com
  baseurl_source: declared
  description: Markdown twins of the fixed site pages.
  name: RBX Invest Pages API
  slug: rbxinvest-com-pages-api
- baseURL: https://rbxinvest.com
  baseurl_source: declared
  description: Public portfolio of a single Roblox player.
  name: RBX Invest Players API
  slug: rbxinvest-com-players-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/rbxinvest-com/capabilities/rbxinvest-com-capability-edges.yml
  title: RBX Invest Business Capability Map
  type: CapabilityMap
  url: capabilities/rbxinvest-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rbxinvest-com/agentic-access/rbxinvest-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rbxinvest-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rbxinvest-com/plans/rbxinvest-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rbxinvest-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rbxinvest-com/rules/rbxinvest-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rbxinvest-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rbxinvest-com/vocabulary/rbxinvest-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rbxinvest-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/rbxinvest-com/authentication/rbxinvest-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rbxinvest-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rbxinvest-com/errors/rbxinvest-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rbxinvest-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rbxinvest-com/conformance/rbxinvest-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rbxinvest-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rbxinvest-com/llms/rbxinvest-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rbxinvest-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rbxinvest-com/a2a/rbxinvest-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rbxinvest-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rbxinvest-com/mcp/rbxinvest-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rbxinvest-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rbxinvest-com/well-known/rbxinvest-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rbxinvest-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rbxinvest-com/hosts/rbxinvest-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rbxinvest-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rbxinvest-com/vendors/rbxinvest-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rbxinvest-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rbxinvest.com/terms
- group: operate
  title: ''
  type: Support
  url: https://rbxinvest.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rbxinvest.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://rbxinvest.com/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://rbxinvest.com/articles/topics/guides
- group: docs
  title: ''
  type: APIReference
  url: https://rbxinvest.com/api
- group: auth
  href: https://artifacts.apis.io/rbxinvest-com/security/rbxinvest-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rbxinvest-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rbxinvest.com/
created: '2026-11-22'
description: RBX Invest provides a portfolio terminal for Roblox Limited items, offering market data, tracking, alerts, and AI tools to help collectors and investors manage and trade their Roblox Limited collectibles. The platform aggregates live pricing, deals, and analytics, enabling users to monitor their holdings, receive Discord alerts, and access a suite of tools for market insight and automated pricing decisions.
image: https://rbxinvest.com/logo-optimized.webp?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at rbxinvest.com.
  name: RBX Invest MCP Server
  slug: rbxinvest-com-mcp-yml
modified: '2026-11-22'
name: RBX Invest
nav: Providers
network: true
overview: 'RBX Invest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Articles API, Creators API, Discovery API, and 4 more. Tagged areas include Roblox, Collectibles, Portfolio, Market Data, and Trading Tools.


  The RBX Invest catalog on APIs.io includes 1 Spectral governance ruleset.


  RBX Invest''s developer surface includes authentication, support, getting-started guide, documentation, API reference, and 17 more developer resources.'
plans:
- name: RBX Invest Plans Pricing
  plan_count: 5
  slug: rbxinvest-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: RBX Invest API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: rbxinvest-com-rules
score:
  band: developing
  composite: 41.0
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
    base: 41.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 54.9
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
security:
- kind: authentication
  name: RBX Invest Authentication
  slug: rbxinvest-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RBX Invest Domain Security
  slug: rbxinvest-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rbxinvest-com
tags:
- Roblox
- Collectibles
- Portfolio
- Market Data
- Trading Tools
website: https://rbxinvest.com/
---
