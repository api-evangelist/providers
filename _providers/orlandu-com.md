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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/orlandu-com/llms/orlandu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orlandu-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/orlandu-com/mcp/orlandu-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orlandu-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/orlandu-com/hosts/orlandu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orlandu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/orlandu-com/vendors/orlandu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orlandu-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.orlandu.com/media/pvm-20l5-checklist.pdf
- group: auth
  href: https://artifacts.apis.io/orlandu-com/security/orlandu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orlandu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orlandu.com/
coverage:
  checked: '2026-11-20'
  detail: Orlandu's Arcade is a private arcade collection with no public API documentation or contracts.
  evidence:
  - status: 200
    url: https://www.orlandu.com/
  reason: not-a-software-company
  state: none
created: '2026-11-20'
description: Orlandu's Arcade is a private arcade and Sony professional monitor collection located in Orange County, California. It features arcade cabinets, pinball machines, RGB‑modded consoles, and a fleet of Trinitron monitors, offering a nostalgic gaming experience and showcasing a curated selection of retro hardware.
image: https://www.orlandu.com/media/og/og-home-v2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.orlandu.com.
  name: Orlandu's Arcade MCP Server
  slug: orlandu-com-mcp-yml
modified: '2026-11-20'
name: Orlandu's Arcade
nav: Providers
network: true
overview: Orlandu's Arcade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Arcade, Retro Gaming, Sony Monitors, Orange County, and Private Collection.
random_paper: 1
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orlandu's Arcade Domain Security
  slug: orlandu-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: orlandu-com
tags:
- Arcade
- Retro Gaming
- Sony Monitors
- Orange County
- Private Collection
website: https://orlandu.com/
---
