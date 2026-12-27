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
    consent_identity: signal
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
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 2
  name: Moddable.Games Agentic Access
  operation_count: 91
  slug: moddable-games-agentic-access
  summary_line: 91 operations · 65 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://tools.moddable.games
  baseurl_source: declared
  description: The Call API from Moddable.Games — 1 operation(s) for call.
  name: Moddable.Games Call API
  slug: moddable-games-call-api
- baseURL: https://tools.moddable.games
  baseurl_source: declared
  description: The Tools API from Moddable.Games — 90 operation(s) for tools.
  name: Moddable.Games Tools API
  slug: moddable-games-tools-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/moddable-games/capabilities/moddable-games-capability-edges.yml
  title: Moddable.Games Business Capability Map
  type: CapabilityMap
  url: capabilities/moddable-games-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/moddable-games/agentic-access/moddable-games-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moddable-games-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/moddable-games/rules/moddable-games-rules.yml
  title: ''
  type: Spectral
  url: rules/moddable-games-rules.yml
- group: agent
  href: https://artifacts.apis.io/moddable-games/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moddable-games/conformance/moddable-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moddable-games-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moddable-games/llms/moddable-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moddable-games-llms.txt
- group: build
  href: https://artifacts.apis.io/moddable-games/mcp/moddable-games-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/moddable-games-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/moddable-games/mcp/moddable-games-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moddable-games-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moddable-games/well-known/moddable-games-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moddable-games-well-known.yml
- group: other
  href: https://artifacts.apis.io/moddable-games/hosts/moddable-games-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moddable-games-hosts.yml
- group: other
  href: https://artifacts.apis.io/moddable-games/vendors/moddable-games-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moddable-games-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://moddable.games/about/roadmap/
- group: company
  title: ''
  type: Newsroom
  url: https://moddable.games/news/
- group: other
  title: ''
  type: Leadership
  url: https://moddable.games/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Moddable-Games
- group: docs
  title: ''
  type: Documentation
  url: https://engine.moddable.games/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://moddable.games/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://moddable.games/llms.txt
- group: auth
  href: https://artifacts.apis.io/moddable-games/security/moddable-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moddable-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moddable.games/
created: '2026-11-18'
description: Moddable.Games is the first board game company built entirely in the open. We publish CC‑licensed rulebooks, forkable engines, and original games designed to be taken apart. Founded in Kuala Lumpur and incorporated in the UK, we aim to reshape tabletop publishing with open licences and community‑driven development.
image: https://moddable.games/img/og/default.png?v=2.1.4
layout: provider
mcp_servers:
- description: Remote MCP server at tools.moddable.games.
  name: Moddable.Games MCP Server
  slug: moddable-games-mcp-yml
modified: '2026-11-18'
name: Moddable.Games
nav: Providers
network: true
overview: 'Moddable.Games publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Call API and Tools API. Tagged areas include Board Game, Open Source, Community, CC0, and Modding.


  The Moddable.Games catalog on APIs.io includes 1 Spectral governance ruleset.


  Moddable.Games'' developer surface includes documentation, API reference, and 18 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Moddable.Games API Rules
  rule_count: 25
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 3
  slug: moddable-games-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.59
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 27.3
    discoverability: 88.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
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
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Moddable.Games Domain Security
  slug: moddable-games-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 1
skills:
- name: moddable-games-chess-puzzle-flow
  slug: moddable-games-chess-puzzle-flow
  url: https://artifacts.apis.io/moddable-games/skills/moddable-games-chess-puzzle-flow.md
slug: moddable-games
tags:
- Board Game
- Open Source
- Community
- CC0
- Modding
website: https://moddable.games/
---
