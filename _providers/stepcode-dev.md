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
  score: 8.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: stepcode-dev Agentic Access
  operation_count: 3
  slug: stepcode-dev-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Public how-to content API providing read‑only access to stepcode.dev analysis pages.
  name: stepcode.dev API
  slug: stepcodedev-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/stepcode-dev/agentic-access/stepcode-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stepcode-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stepcode-dev/rules/stepcode-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/stepcode-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/stepcode-dev/vocabulary/stepcode-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stepcode-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stepcode-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stepcode-dev/errors/stepcode-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stepcode-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stepcode-dev/conformance/stepcode-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stepcode-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stepcode-dev/llms/stepcode-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stepcode-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/stepcode-dev/mcp/stepcode-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stepcode-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/stepcode-dev/hosts/stepcode-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stepcode-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/stepcode-dev/vendors/stepcode-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stepcode-dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stepcode.dev/privacy
- group: auth
  href: https://artifacts.apis.io/stepcode-dev/security/stepcode-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stepcode-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stepcode.dev/
created: '2026-11-26'
description: 'stepcode-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at stepcode.dev.
  name: stepcode-dev MCP Server
  slug: stepcode-dev-mcp-yml
modified: '2026-11-26'
name: stepcode-dev
nav: Providers
network: true
overview: 'stepcode-dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The stepcode-dev catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: stepcode-dev API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: stepcode-dev-rules
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 15.1
      score: 8.7
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: stepcode-dev Domain Security
  slug: stepcode-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: stepcode-dev
tags:
- Company
website: https://stepcode.dev/
---
