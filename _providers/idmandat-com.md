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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 12.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/idmandat-com/llms/idmandat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idmandat-com-llms.txt
- group: other
  href: https://artifacts.apis.io/idmandat-com/a2a/idmandat-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/idmandat-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/idmandat-com/mcp/idmandat-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/idmandat-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/idmandat-com/well-known/idmandat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idmandat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/idmandat-com/hosts/idmandat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idmandat-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://idmandat.com/en/register.php
- group: auth
  href: https://artifacts.apis.io/idmandat-com/security/idmandat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idmandat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://idmandat.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation pages return HTML shells with no machine‑readable spec.
  evidence:
  - status: 404
    url: https://idmandat.com/api
  - status: 404
    url: https://idmandat.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: ID MANDAT is an open registry for companies and AI agents, providing a verification seal that can be checked live. It offers a public API to validate identities, mandates, and signatures, supporting both German and English languages. The service is free to register and aims to increase trust in online interactions between businesses and autonomous agents.
image: https://idmandat.com/bilder/hero-ausweis.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at idmandat.com.
  name: ID MANDAT MCP Server
  slug: idmandat-com-mcp-yml
modified: '2026-11-12'
name: ID MANDAT
nav: Providers
network: true
overview: 'ID MANDAT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include KI‑Agent, Register, and Domain Check.


  ID MANDAT''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idmandat-com/idmandat-com-2026-12-08T215847.png
security:
- kind: domain-security
  name: ID MANDAT Domain Security
  slug: idmandat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: idmandat-com
tags:
- KI‑Agent
- Register
- Domain Check
website: https://idmandat.com/
---
