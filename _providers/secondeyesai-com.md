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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable map of paid recovery doors and free proof surfaces for autonomous agents.
  name: Second Eyes Agent Lounge
  slug: second-eyes-agent-lounge
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/secondeyesai-com/vocabulary/secondeyesai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/secondeyesai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/secondeyesai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/secondeyesai-com/conformance/secondeyesai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secondeyesai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/secondeyesai-com/llms/secondeyesai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secondeyesai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/secondeyesai-com/a2a/secondeyesai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/secondeyesai-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/secondeyesai-com/well-known/secondeyesai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secondeyesai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/secondeyesai-com/hosts/secondeyesai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/secondeyesai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/secondeyesai-com/vendors/secondeyesai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/secondeyesai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/secondeyesai-com/authentication/secondeyesai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/secondeyesai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/secondeyesai-com/security/secondeyesai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secondeyesai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secondeyesai.com/
created: '2026-11-23'
description: Second Eyes provides a preflight verification utility for MCP clients, offering receipt‑backed, low‑cost checks on task safety, payment routing, and tool authorization. The service presents a menu of checks such as loop detection, scope verification, context recovery, and tool verification, each priced between $0.01 and $0.05 USD via x402 on the Base network. It aims to help runtimes avoid ambiguous or risky operations by confirming state before execution, with temporary sessions and no retained task content.
layout: provider
modified: '2026-11-23'
name: Second Eyes
nav: Providers
network: true
overview: 'Second Eyes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Verification, Payments, MCP, Autonomous Agents, and x402.


  Second Eyes'' developer surface includes authentication and 10 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.3
    catalog_earned_first_party: 0.0
    catalog_gap: 78.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Second Eyes Authentication
  slug: secondeyesai-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Second Eyes Domain Security
  slug: secondeyesai-com-domain-security
  summary_line: TLSv1.3
slug: secondeyesai-com
tags:
- Verification
- Payments
- MCP
- Autonomous Agents
- x402
- Base-Network
website: https://secondeyesai.com/
---
