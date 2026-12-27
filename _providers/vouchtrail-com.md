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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: VouchTrail Agentic Access
  operation_count: 4
  slug: vouchtrail-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: Trust verdict API for agents
  name: VouchTrail API
  slug: vouchtrail-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/vouchtrail-com/agentic-access/vouchtrail-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vouchtrail-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vouchtrail-com/rules/vouchtrail-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vouchtrail-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vouchtrail-com/errors/vouchtrail-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vouchtrail-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vouchtrail-com/conformance/vouchtrail-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vouchtrail-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vouchtrail-com/llms/vouchtrail-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vouchtrail-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vouchtrail-com/a2a/vouchtrail-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vouchtrail-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vouchtrail-com/mcp/vouchtrail-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vouchtrail-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/vouchtrail-com/hosts/vouchtrail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vouchtrail-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vouchtrail-com/vendors/vouchtrail-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vouchtrail-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vouchtrail-com/authentication/vouchtrail-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vouchtrail-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vouchtrail-com/security/vouchtrail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vouchtrail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vouchtrail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vouchtrail.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vouchtrail.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://vouchtrail.com/openapi.json
created: '2026-11-28'
description: VouchTrail provides a trust layer for agent services, offering proof‑not‑opinion reviews with receipt‑backed evidence. It enables developers to query trust verdicts for MCP endpoints, A2A agents, and paid APIs via a simple JSON API, authenticating through Colony tokens. The platform emphasizes independence‑weighted scores and transparent verification without traditional API keys.
image: https://vouchtrail.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at vouchtrail.com.
  name: VouchTrail MCP Server
  slug: vouchtrail-com-mcp-yml
modified: '2026-11-28'
name: VouchTrail
nav: Providers
network: true
overview: 'VouchTrail publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trust, Agents, and Reviews.


  The VouchTrail catalog on APIs.io includes 1 Spectral governance ruleset.


  VouchTrail''s developer surface includes authentication, documentation, API reference, and 12 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: VouchTrail API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: vouchtrail-com-rules
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 16.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VouchTrail Authentication
  slug: vouchtrail-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VouchTrail Domain Security
  slug: vouchtrail-com-domain-security
  summary_line: TLSv1.3
slug: vouchtrail-com
tags:
- Company
- Trust
- Agents
- Reviews
website: https://vouchtrail.com/
---
