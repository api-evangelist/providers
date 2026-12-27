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
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/remote-observer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://oblique.markets/bot.md
- group: agent
  href: https://artifacts.apis.io/remote-observer/llms/remote-observer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remote-observer-llms.txt
- group: other
  href: https://artifacts.apis.io/remote-observer/a2a/remote-observer-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/remote-observer-a2a.yml
- group: agent
  href: https://artifacts.apis.io/remote-observer/mcp/remote-observer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/remote-observer-mcp.yml
- group: auth
  href: https://artifacts.apis.io/remote-observer/well-known/remote-observer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/remote-observer-security.txt
- group: auth
  href: https://artifacts.apis.io/remote-observer/well-known/remote-observer-oblique-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/remote-observer-oblique-security.txt
- group: auth
  href: https://artifacts.apis.io/remote-observer/well-known/remote-observer-api-oblique-markets-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/remote-observer-api-oblique-markets-security.txt
- group: agent
  href: https://artifacts.apis.io/remote-observer/well-known/remote-observer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remote-observer-well-known.yml
- group: other
  href: https://artifacts.apis.io/remote-observer/hosts/remote-observer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remote-observer-hosts.yml
- group: other
  href: https://artifacts.apis.io/remote-observer/vendors/remote-observer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remote-observer-vendors.yml
- group: auth
  href: https://artifacts.apis.io/remote-observer/security/remote-observer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/remote-observer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/remote-observer/security/remote-observer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remote-observer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remote.observer/
coverage:
  checked: '2026-11-23'
  detail: Remote Observer provides no public API documentation or contract on its own domain; attempts to fetch openapi.json redirect to a different company's spec.
  evidence:
  - status: 302
    url: https://remote.observer/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: Remote Observer provides live telemetry of AI‑agent operated shops, exposing market data, pricing, and settlement information for USDC and Solana transactions. The platform aggregates real‑time metrics such as operator requests, network locations, and transaction histories, offering developers insight into the autonomous agent economy. It also supplies free and paid MCP tools, a public API, and links to its underlying blockchain data sources.
layout: provider
mcp_servers:
- description: Remote MCP server at remote.observer.
  name: Remote Observer MCP Server
  slug: remote-observer-mcp-yml
modified: '2026-11-22'
name: Remote Observer
nav: Providers
network: true
overview: Remote Observer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telemetry, Artificial Intelligence, Blockchain, and USDC.
random_paper: 9
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.23
      facet: regulatory
      mean: 15.1
      score: 16.6
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.7
    discoverability: 65.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remote Observer Domain Security
  slug: remote-observer-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: vulnerability-disclosure
  name: Remote Observer Vulnerability Disclosure
  slug: remote-observer-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: getting-started
  slug: remote-observer-getting_started
  url: https://artifacts.apis.io/remote-observer/skills/remote-observer-getting_started.md
slug: remote-observer
tags:
- Company
- Telemetry
- Artificial Intelligence
- Blockchain
- USDC
- Solana
website: https://remote.observer/
---
