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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FailEcho Agentic Access
  operation_count: 1
  slug: failecho-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: The network API from FailEcho — 1 operation(s) for network.
  name: FailEcho Network API
  slug: failecho-com-network-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/failecho-com/capabilities/failecho-com-capability-edges.yml
  title: FailEcho Business Capability Map
  type: CapabilityMap
  url: capabilities/failecho-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/failecho-com/agentic-access/failecho-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/failecho-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/failecho-com/rules/failecho-com-rules.yml
  title: ''
  type: Spectral
  url: rules/failecho-com-rules.yml
- group: design
  href: https://artifacts.apis.io/failecho-com/vocabulary/failecho-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/failecho-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/failecho-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/failecho-com/conformance/failecho-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/failecho-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/failecho-com/llms/failecho-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/failecho-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/failecho-com/mcp/failecho-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/failecho-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/failecho-com/hosts/failecho-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/failecho-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/failecho-com/vendors/failecho-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/failecho-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/failecho-com/packages/failecho-com-packages.yml
  title: ''
  type: SDKs
  url: packages/failecho-com-packages.yml
- group: build
  href: https://artifacts.apis.io/failecho-com/packages/failecho-com-packages.yml
  title: ''
  type: Packages
  url: packages/failecho-com-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://failecho.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://failecho.com/setup
- group: auth
  href: https://artifacts.apis.io/failecho-com/security/failecho-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/failecho-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://failecho.com/
created: '2026-11-07'
description: FailEcho is a live failure intelligence network for AI agents and autonomous software. It aggregates privacy‑safe tool failure metadata and recovery outcomes, enabling agents to query real‑world evidence before retrying. The service is free, requires no account, and provides an API for reporting and retrieving failure fingerprints, outcomes, and confidence scores.
image: https://failecho.com/static/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at failecho.com.
  name: FailEcho MCP Server
  slug: failecho-com-mcp-yml
modified: '2026-11-07'
name: FailEcho
nav: Providers
network: true
overview: 'FailEcho publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Network API. Tagged areas include Artificial Intelligence, Failure Intelligence, Open Source, Monitoring, and Free.


  The FailEcho catalog on APIs.io includes 1 Spectral governance ruleset.


  FailEcho''s developer surface includes documentation, API reference, and 14 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: FailEcho API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: failecho-com-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.63
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 42.0
    developer_ergonomics: 25.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: FailEcho Domain Security
  slug: failecho-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: observe
  slug: failecho-com-observe-skill
  url: https://artifacts.apis.io/failecho-com/skills/failecho-com-observe-skill.md
slug: failecho-com
tags:
- Artificial Intelligence
- Failure Intelligence
- Open Source
- Monitoring
- Free
- Platform
website: https://failecho.com/
---
