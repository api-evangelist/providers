---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Spiral Stake Agentic Access
  operation_count: 24
  slug: spiralstake-xyz-agentic-access
  summary_line: 24 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: The App API from Spiral Stake — 1 operation(s) for app.
  name: Spiral Stake App API
  slug: spiralstake-xyz-app-api
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: The Collateral API from Spiral Stake — 2 operation(s) for collateral.
  name: Spiral Stake Collateral API
  slug: spiralstake-xyz-collateral-api
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: The Health API from Spiral Stake — 1 operation(s) for health.
  name: Spiral Stake Health API
  slug: spiralstake-xyz-health-api
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: The Markets API from Spiral Stake — 3 operation(s) for markets.
  name: Spiral Stake Markets API
  slug: spiralstake-xyz-markets-api
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: 'Internal monitoring API — Authorization: Bearer <key> on the `ops` tier.'
  name: Spiral Stake Ops API
  slug: spiralstake-xyz-ops-api
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: 'Keyed integration API — Authorization: Bearer <key>.'
  name: Spiral Stake Partner API
  slug: spiralstake-xyz-partner-api
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: The Prices API from Spiral Stake — 2 operation(s) for prices.
  name: Spiral Stake Prices API
  slug: spiralstake-xyz-prices-api
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: Open read endpoints — no key required.
  name: Spiral Stake Public API
  slug: spiralstake-xyz-public-api
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: The Ready API from Spiral Stake — 1 operation(s) for ready.
  name: Spiral Stake Ready API
  slug: spiralstake-xyz-ready-api
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: The Stable Apy API from Spiral Stake — 1 operation(s) for stable apy.
  name: Spiral Stake Stable Apy API
  slug: spiralstake-xyz-stable-apy-api
- baseURL: https://api.spiralstake.xyz
  baseurl_source: declared
  description: The Strategies API from Spiral Stake — 1 operation(s) for strategies.
  name: Spiral Stake Strategies API
  slug: spiralstake-xyz-strategies-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/spiralstake-xyz/capabilities/spiralstake-xyz-capability-edges.yml
  title: Spiral Stake Business Capability Map
  type: CapabilityMap
  url: capabilities/spiralstake-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spiralstake-xyz/agentic-access/spiralstake-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spiralstake-xyz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/spiralstake-xyz/rate-limits/spiralstake-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spiralstake-xyz-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/spiralstake-xyz/rules/spiralstake-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/spiralstake-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/spiralstake-xyz/json-ld/spiralstake-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spiralstake-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/spiralstake-xyz/vocabulary/spiralstake-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spiralstake-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spiralstake-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spiralstake-xyz/data-model/spiralstake-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spiralstake-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/spiralstake-xyz/errors/spiralstake-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spiralstake-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spiralstake-xyz/conformance/spiralstake-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spiralstake-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spiralstake-xyz/llms/spiralstake-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spiralstake-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/spiralstake-xyz/a2a/spiralstake-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/spiralstake-xyz-a2a.yml
- group: agent
  href: https://artifacts.apis.io/spiralstake-xyz/mcp/spiralstake-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spiralstake-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/spiralstake-xyz/hosts/spiralstake-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spiralstake-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/spiralstake-xyz/vendors/spiralstake-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spiralstake-xyz-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spiralstake.xyz/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/spiralstake-xyz/authentication/spiralstake-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spiralstake-xyz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spiralstake-xyz/security/spiralstake-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spiralstake-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spiralstake.xyz/
- group: company
  title: ''
  type: Blog
  url: https://spiralstake.xyz/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spiralstake.xyz
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spiralstake.xyz/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spiral-stake
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spiralstake.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spiralstake.xyz/terms
created: '2026-11-25'
description: Spiral Stake is a non‑custodial decentralized protocol that provides a leverage execution layer for digital assets. It builds on‑chain leverage using Morpho markets, enabling any asset with a Morpho market to be live on Spiral Stake within a day. The platform offers yield strategies, token listings, and integrates with major DeFi services, targeting developers and investors in the blockchain ecosystem.
image: https://spiralstake.xyz/opengraph-image?395f099abdcb42ed
jsonld:
- class_count: 3
  name: Spiralstake Xyz Context
  property_count: 35
  slug: spiralstake-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.spiralstake.xyz.
  name: Spiral Stake MCP Server
  slug: spiralstake-xyz-mcp-yml
modified: '2026-11-25'
name: Spiral Stake
nav: Providers
network: true
overview: 'Spiral Stake publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including App API, Collateral API, Health API, and 8 more. Tagged areas include Blockchain, DeFi, Leverage, Protocol, and Open Source.


  The Spiral Stake catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spiral Stake''s developer surface includes API reference, authentication, engineering blog, documentation, getting-started guide, and 20 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 2
  name: Spiral Stake Rate Limits
  slug: spiralstake-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Spiral Stake API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: spiralstake-xyz-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.36
  coverage:
    artifact_dirs: 24
    catalog_earned: 58.8
    catalog_earned_first_party: 8.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 53.1
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spiral Stake Authentication
  slug: spiralstake-xyz-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spiral Stake Domain Security
  slug: spiralstake-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: spiralstake-xyz
tags:
- Blockchain
- DeFi
- Leverage
- Protocol
- Open Source
website: https://spiralstake.xyz/
---
