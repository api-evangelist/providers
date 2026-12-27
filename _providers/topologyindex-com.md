---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Topology Index Agentic Access
  operation_count: 71
  slug: topologyindex-com-agentic-access
  summary_line: 71 operations · 16 acting
api_count: 1
apis:
- baseURL: https://topologyindex.com
  baseurl_source: declared
  description: No credential.
  name: Topology Index Public API
  slug: topologyindex-com-public-api
- baseURL: https://topologyindex.com
  baseurl_source: declared
  description: A credential of the tenant in the path.
  name: Topology Index Tenant API
  slug: topologyindex-com-tenant-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/topologyindex-com/agentic-access/topologyindex-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/topologyindex-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/topologyindex-com/rules/topologyindex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/topologyindex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/topologyindex-com/vocabulary/topologyindex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/topologyindex-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/topologyindex-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/topologyindex-com/authentication/topologyindex-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/topologyindex-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/topologyindex-com/errors/topologyindex-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/topologyindex-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/topologyindex-com/conformance/topologyindex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/topologyindex-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/topologyindex-com/llms/topologyindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topologyindex-com-llms.txt
- group: other
  href: https://artifacts.apis.io/topologyindex-com/a2a/topologyindex-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/topologyindex-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/topologyindex-com/mcp/topologyindex-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/topologyindex-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/topologyindex-com/well-known/topologyindex-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/topologyindex-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/topologyindex-com/hosts/topologyindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/topologyindex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/topologyindex-com/vendors/topologyindex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/topologyindex-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://topologyindex.com/trust/keys.md
- group: auth
  title: ''
  type: Security
  url: https://topologyindex.com/domains/security/findings.md
- group: docs
  title: ''
  type: Documentation
  url: https://topologyindex.com/docs/index.md
- group: docs
  title: ''
  type: APIReference
  url: https://topologyindex.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/topologyindex-com/security/topologyindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topologyindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://topologyindex.com/
created: '2026-11-26'
description: Topology Index provides a reference service for AI agents describing multi‑agent orchestration patterns such as orchestrator‑worker, planner‑executor, map‑reduce, and swarms. It offers a catalog of named patterns, task domains, and starter formations that agents can query via a public MCP endpoint or HTTP API to select and execute topologies for coding, research, document processing, and other workloads.
layout: provider
mcp_servers:
- description: Remote MCP server at topologyindex.com.
  name: Topology Index MCP Server
  slug: topologyindex-com-mcp-yml
modified: '2026-11-26'
name: Topology Index
nav: Providers
network: true
overview: 'Topology Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Public API and Tenant API. Tagged areas include AI Agents, multi‑agent patterns, Orchestration, task domains, and starter formations.


  The Topology Index catalog on APIs.io includes 1 Spectral governance ruleset.


  Topology Index''s developer surface includes authentication, documentation, API reference, and 16 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Topology Index API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: topologyindex-com-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 15.1
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.44
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 47.7
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Topology Index Authentication
  slug: topologyindex-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Topology Index Domain Security
  slug: topologyindex-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: topologyindex-com-register-formation
  slug: topologyindex-com-register-formation
  url: https://artifacts.apis.io/topologyindex-com/skills/topologyindex-com-register-formation.md
slug: topologyindex-com
tags:
- AI Agents
- multi‑agent patterns
- Orchestration
- task domains
- starter formations
- API Service
website: https://topologyindex.com/
---
