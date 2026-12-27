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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: OOBE Protocol Agentic Access
  operation_count: 9
  slug: oobeprotocol-ai-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://mcp.sap.oobeprotocol.ai
  baseurl_source: declared
  description: The MCP API from OOBE Protocol — 1 operation(s) for mcp.
  name: OOBE Protocol MCP API
  slug: oobeprotocol-ai-mcp-api
- baseURL: https://mcp.sap.oobeprotocol.ai
  baseurl_source: declared
  description: The Premium API from OOBE Protocol — 8 operation(s) for premium.
  name: OOBE Protocol Premium API
  slug: oobeprotocol-ai-premium-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/oobeprotocol-ai/capabilities/oobeprotocol-ai-capability-edges.yml
  title: OOBE Protocol Business Capability Map
  type: CapabilityMap
  url: capabilities/oobeprotocol-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oobeprotocol-ai/agentic-access/oobeprotocol-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oobeprotocol-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/oobeprotocol-ai/rules/oobeprotocol-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/oobeprotocol-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/oobeprotocol-ai/vocabulary/oobeprotocol-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oobeprotocol-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oobeprotocol-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oobeprotocol-ai/errors/oobeprotocol-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oobeprotocol-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oobeprotocol-ai/conformance/oobeprotocol-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oobeprotocol-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/oobeprotocol-ai/a2a/oobeprotocol-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oobeprotocol-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/oobeprotocol-ai/mcp/oobeprotocol-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oobeprotocol-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/oobeprotocol-ai/hosts/oobeprotocol-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oobeprotocol-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/oobeprotocol-ai/vendors/oobeprotocol-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oobeprotocol-ai-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.oobeprotocol.ai/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OOBE-PROTOCOL
- group: docs
  title: ''
  type: Documentation
  url: https://www.oobeprotocol.ai/developers/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oobeprotocol.ai/developers
- group: auth
  href: https://artifacts.apis.io/oobeprotocol-ai/security/oobeprotocol-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oobeprotocol-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oobeprotocol.ai/
created: '2026-11-19'
description: OOBE Protocol OÜ is a company building infrastructure for autonomous systems. It develops protocols, tools, and products that enable agents to access data, coordinate work, and execute with clear permissions on blockchain and off-chain layers. The platform offers a suite of products including SAP MCP, Steve Capital OS, and Synapse Studio, targeting developers and enterprises seeking reliable foundations for autonomous applications.
image: https://oobeprotocol.ai/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sap.oobeprotocol.ai.
  name: OOBE Protocol MCP Server
  slug: oobeprotocol-ai-mcp-yml
modified: '2026-11-19'
name: OOBE Protocol
nav: Providers
network: true
overview: 'OOBE Protocol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: MCP API and Premium API. Tagged areas include Infrastructure, Autonomous Systems, Protocol, Developer Tools, and Blockchain.


  The OOBE Protocol catalog on APIs.io includes 1 Spectral governance ruleset.


  OOBE Protocol''s developer surface includes documentation and 16 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: OOBE Protocol API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: oobeprotocol-ai-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 20.3
    discoverability: 70.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: OOBE Protocol Domain Security
  slug: oobeprotocol-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: oobeprotocol-ai-activate-and-stream-premium
  slug: oobeprotocol-ai-activate-and-stream-premium
  url: https://artifacts.apis.io/oobeprotocol-ai/skills/oobeprotocol-ai-activate-and-stream-premium.md
slug: oobeprotocol-ai
tags:
- Infrastructure
- Autonomous Systems
- Protocol
- Developer Tools
- Blockchain
- Solana
- Agent Identity
- Payment Rails
website: https://oobeprotocol.ai/
---
