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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: GBlin Protocol Agentic Access
  operation_count: 11
  slug: gblin-digital-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- baseURL: https://gblin.digital
  baseurl_source: declared
  description: The X402 API from GBlin Protocol — 11 operation(s) for x402.
  name: GBlin Protocol X402 API
  slug: gblin-digital-x402-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/gblin-digital/capabilities/gblin-digital-capability-edges.yml
  title: GBlin Protocol Business Capability Map
  type: CapabilityMap
  url: capabilities/gblin-digital-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gblin-digital/agentic-access/gblin-digital-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gblin-digital-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gblin-digital/rules/gblin-digital-rules.yml
  title: ''
  type: Spectral
  url: rules/gblin-digital-rules.yml
- group: design
  href: https://artifacts.apis.io/gblin-digital/errors/gblin-digital-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gblin-digital-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gblin-digital/conformance/gblin-digital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gblin-digital-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gblin-digital/llms/gblin-digital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gblin-digital-llms.txt
- group: other
  href: https://artifacts.apis.io/gblin-digital/a2a/gblin-digital-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gblin-digital-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gblin-digital/mcp/gblin-digital-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gblin-digital-mcp.yml
- group: other
  href: https://artifacts.apis.io/gblin-digital/hosts/gblin-digital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gblin-digital-hosts.yml
- group: other
  href: https://artifacts.apis.io/gblin-digital/vendors/gblin-digital-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gblin-digital-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gblin.digital/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gblin.digital/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gblinproject
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/gblinproject/GBLIN-Protocol/blob/main/docs/governance.md
- group: auth
  href: https://artifacts.apis.io/gblin-digital/security/gblin-digital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gblin-digital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gblin.digital/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gblinproject/gblin-treasury-risk-regime
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gblinproject/GBLIN_WEBAPP
created: '2026-11-09'
description: GBLIN Protocol is a decentralized finance token on Base network, holding cbBTC, WETH and USDC. It offers minting at 0.10% and a 0.50% annual fee, targeting AI agents and treasuries. The protocol provides transparent on-chain asset management, built for developers and investors seeking diversified crypto exposure.
image: https://gblin.digital/og-gblin-v2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at gblin.digital.
  name: GBlin Protocol MCP Server
  slug: gblin-digital-mcp-yml
modified: '2026-11-09'
name: GBlin Protocol
nav: Providers
network: true
overview: 'GBlin Protocol publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: X402 API. Tagged areas include DeFi, Cryptocurrency, Tokens, Base-Network, and Finance.


  The GBlin Protocol catalog on APIs.io includes 1 Spectral governance ruleset.


  GBlin Protocol''s developer surface includes documentation and 17 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: GBlin Protocol API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: gblin-digital-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gblin-digital/gblin-digital-2026-12-08T211447.png
security:
- kind: domain-security
  name: GBlin Protocol Domain Security
  slug: gblin-digital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gblin-digital
tags:
- DeFi
- Cryptocurrency
- Tokens
- Base-Network
- Finance
website: https://gblin.digital/
---
