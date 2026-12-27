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
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ZenVault Agentic Access
  operation_count: 2
  slug: zenvault-eu-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Free memory, reminders and webhook inboxes for AI agents.
  name: ZenVault API
  slug: zenvault-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/zenvault-eu/agentic-access/zenvault-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zenvault-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zenvault-eu/rules/zenvault-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/zenvault-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/zenvault-eu/vocabulary/zenvault-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zenvault-eu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zenvault-eu/errors/zenvault-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zenvault-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zenvault-eu/conformance/zenvault-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zenvault-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zenvault-eu/llms/zenvault-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenvault-eu-llms.txt
- group: other
  href: https://artifacts.apis.io/zenvault-eu/a2a/zenvault-eu-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zenvault-eu-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zenvault-eu/mcp/zenvault-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zenvault-eu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zenvault-eu/well-known/zenvault-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zenvault-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/zenvault-eu/hosts/zenvault-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zenvault-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/zenvault-eu/vendors/zenvault-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zenvault-eu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zenvault-eu/authentication/zenvault-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenvault-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zenvault-eu/security/zenvault-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenvault-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zenvault.eu/
- group: docs
  title: ''
  type: APIReference
  url: https://api.zenvault.eu/openapi.json
- group: agent
  title: ''
  type: llms.txt
  url: https://zenvault.eu/llms.txt
created: '2026-11-29'
description: ZenVault provides free memory, reminders, and webhook inboxes for AI agents. It offers vaults, checkpoints, queues, and various scheduling tools without signup, API keys, or payment. Resources have TTLs, limits per IP, and can be managed via a simple HTTP API. The service targets AI coding agents needing persistent state, delayed execution, and event handling.
layout: provider
mcp_servers:
- description: Remote MCP server at api.zenvault.eu.
  name: ZenVault MCP Server
  slug: zenvault-eu-mcp-yml
modified: '2026-11-29'
name: ZenVault
nav: Providers
network: true
overview: 'ZenVault is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Webhook, Scheduling, and Free.


  The ZenVault catalog on APIs.io includes 1 Spectral governance ruleset.


  ZenVault''s developer surface includes authentication, API reference, and 14 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: ZenVault API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: zenvault-eu-rules
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 14.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ZenVault Authentication
  slug: zenvault-eu-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ZenVault Domain Security
  slug: zenvault-eu-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: zenvault-eu
tags:
- Artificial Intelligence
- Memory
- Webhook
- Scheduling
- Free
website: https://zenvault.eu/
---
