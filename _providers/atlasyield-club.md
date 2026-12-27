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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: AtlasYield Agentic Access
  operation_count: 8
  slug: atlasyield-club-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.atlasyield.club/v1
  baseurl_source: declared
  description: The Basket API from AtlasYield — 1 operation(s) for basket.
  name: AtlasYield Basket API
  slug: atlasyield-club-basket-api
- baseURL: https://api.atlasyield.club/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Catalog API from AtlasYield — 1 operation(s) for catalog.
  name: AtlasYield Catalog API
  slug: atlasyield-club-catalog-api
- baseURL: https://api.atlasyield.club/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Gas API from AtlasYield — 1 operation(s) for gas.
  name: AtlasYield Gas API
  slug: atlasyield-club-gas-api
- baseURL: https://api.atlasyield.club/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Portfolio API from AtlasYield — 1 operation(s) for portfolio.
  name: AtlasYield Portfolio API
  slug: atlasyield-club-portfolio-api
- baseURL: https://api.atlasyield.club/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Scores API from AtlasYield — 1 operation(s) for scores.
  name: AtlasYield Scores API
  slug: atlasyield-club-scores-api
- baseURL: https://api.atlasyield.club/v1
  baseurl_source: declared
  description: The Vaults API from AtlasYield — 3 operation(s) for vaults.
  name: AtlasYield Vaults API
  slug: atlasyield-club-vaults-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/atlasyield-club/capabilities/atlasyield-club-capability-edges.yml
  title: AtlasYield Business Capability Map
  type: CapabilityMap
  url: capabilities/atlasyield-club-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/atlasyield-club/agentic-access/atlasyield-club-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atlasyield-club-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/atlasyield-club/rate-limits/atlasyield-club-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atlasyield-club-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/atlasyield-club/rules/atlasyield-club-rules.yml
  title: ''
  type: Spectral
  url: rules/atlasyield-club-rules.yml
- group: design
  href: https://artifacts.apis.io/atlasyield-club/json-ld/atlasyield-club-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atlasyield-club-context.jsonld
- group: design
  href: https://artifacts.apis.io/atlasyield-club/vocabulary/atlasyield-club-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atlasyield-club-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/atlasyield-club/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/atlasyield-club/data-model/atlasyield-club-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atlasyield-club-data-model.yml
- group: auth
  href: https://artifacts.apis.io/atlasyield-club/authentication/atlasyield-club-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atlasyield-club-authentication.yml
- group: design
  href: https://artifacts.apis.io/atlasyield-club/errors/atlasyield-club-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atlasyield-club-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atlasyield-club/conformance/atlasyield-club-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atlasyield-club-conformance.yml
- group: agent
  href: https://artifacts.apis.io/atlasyield-club/llms/atlasyield-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlasyield-club-llms.txt
- group: other
  href: https://artifacts.apis.io/atlasyield-club/a2a/atlasyield-club-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/atlasyield-club-a2a.yml
- group: build
  href: https://artifacts.apis.io/atlasyield-club/mcp/atlasyield-club-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/atlasyield-club-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/atlasyield-club/mcp/atlasyield-club-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atlasyield-club-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atlasyield-club/well-known/atlasyield-club-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlasyield-club-well-known.yml
- group: other
  href: https://artifacts.apis.io/atlasyield-club/hosts/atlasyield-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlasyield-club-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlasyield-club/vendors/atlasyield-club-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlasyield-club-vendors.yml
- group: build
  href: https://artifacts.apis.io/atlasyield-club/packages/atlasyield-club-packages.yml
  title: ''
  type: SDKs
  url: packages/atlasyield-club-packages.yml
- group: build
  href: https://artifacts.apis.io/atlasyield-club/packages/atlasyield-club-packages.yml
  title: ''
  type: Packages
  url: packages/atlasyield-club-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://atlasyield.club/trust
- group: start
  title: ''
  type: Login
  url: https://atlasyield.club/login
- group: auth
  href: https://artifacts.apis.io/atlasyield-club/security/atlasyield-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlasyield-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlasyield.club/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atlasyield.club/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.atlasyield.club/api-reference/introduction
- group: operate
  title: ''
  type: Support
  url: https://docs.atlasyield.club/partner-access
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.atlasyield.club/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.atlasyield.club/.well-known/skills/index.json
created: '2026-11-01'
description: AtlasYield rates DeFi vaults on 16 factors, shows who controls each one, and tests every day whether money can actually come back out. Free and public for people, apps and AI agents, with every score published before the outcome is known. Execution for agents is next.
image: https://atlasyield.club/opengraph-image.png?opengraph-image=0dkmbx.sprjvg.png
json_schemas:
- name: CatalogEntry
  property_count: 8
  slug: atlasyield-club-catalog-entry
- name: CompactScore
  property_count: 14
  slug: atlasyield-club-compact-score
- name: GasRegime
  property_count: 5
  slug: atlasyield-club-gas-regime
- name: PortfolioSlice
  property_count: 13
  slug: atlasyield-club-portfolio-slice
- name: Score
  property_count: 16
  slug: atlasyield-club-score
- name: VaultFactors
  property_count: 10
  slug: atlasyield-club-vault-factors
- name: VaultMetrics
  property_count: 7
  slug: atlasyield-club-vault-metrics
- name: VaultRoute
  property_count: 15
  slug: atlasyield-club-vault-route
jsonld:
- class_count: 10
  name: Atlasyield Club Context
  property_count: 61
  slug: atlasyield-club-context
layout: provider
mcp_servers:
- description: Remote MCP server at atlasyield.club.
  name: AtlasYield MCP Server
  slug: atlasyield-club-mcp-yml
modified: '2026-11-01'
name: AtlasYield
nav: Providers
network: true
overview: 'AtlasYield publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Basket API, Catalog API, Gas API, and 3 more. Tagged areas include DeFi, Yield, Risk Management, Analytics, and Onchain.


  The AtlasYield catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AtlasYield''s developer surface includes authentication, documentation, API reference, support, and 25 more developer resources.'
random_paper: 15
rate_limits:
- limit_count: 2
  name: AtlasYield Rate Limits
  slug: atlasyield-club-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: AtlasYield API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 1
  slug: atlasyield-club-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.52
  coverage:
    artifact_dirs: 30
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 45.8
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atlasyield-club/atlasyield-club-2026-12-08T193157.png
security:
- kind: authentication
  name: AtlasYield Authentication
  slug: atlasyield-club-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AtlasYield Domain Security
  slug: atlasyield-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-scores
  slug: atlasyield-club-get-scores
  url: https://artifacts.apis.io/atlasyield-club/skills/atlasyield-club-get-scores.md
slug: atlasyield-club
tags:
- DeFi
- Yield
- Risk Management
- Analytics
- Onchain
website: https://atlasyield.club/
---
