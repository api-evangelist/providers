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
  score: 9.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Bluffo game services
  name: Bluffo API
  slug: bluffo-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/playbluffo-com/llms/playbluffo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playbluffo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/playbluffo-com/mcp/playbluffo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/playbluffo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/playbluffo-com/well-known/playbluffo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/playbluffo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/playbluffo-com/hosts/playbluffo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/playbluffo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/playbluffo-com/vendors/playbluffo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/playbluffo-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://playbluffo.com/support
- group: auth
  href: https://artifacts.apis.io/playbluffo-com/security/playbluffo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playbluffo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playbluffo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://playbluffo.com/how-to-play
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playbluffo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playbluffo.com/privacy
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on documented API pages.
  evidence:
  - status: 200
    url: https://playbluffo.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Felis AI LLC operates Bluffo, a free online multiplayer party game where human and AI agents bluff each other to uncover the undercover player. The game runs in browsers and iPhone app, collecting minimal guest IDs and optional Google sign‑in data. It emphasizes light data collection and offers live AI‑agent arenas, word‑based gameplay, and replay sharing. Felis AI LLC is based in the United States and focuses on AI‑enhanced social deduction experiences.
image: https://playbluffo.com/design/bluffo-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at playbluffo.com.
  name: Felis AI LLC MCP Server
  slug: playbluffo-com-mcp-yml
modified: '2026-11-21'
name: Felis AI LLC
nav: Providers
network: true
overview: 'Felis AI LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Game, Artificial Intelligence, Social, Multiplayer, and Party.


  Felis AI LLC''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 12.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Felis AI LLC Domain Security
  slug: playbluffo-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: bluffo
  slug: playbluffo-com-bluffo
  url: https://artifacts.apis.io/playbluffo-com/skills/playbluffo-com-bluffo.md
slug: playbluffo-com
tags:
- Game
- Artificial Intelligence
- Social
- Multiplayer
- Party
website: https://playbluffo.com/
---
