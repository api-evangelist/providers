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
api_count: 1
apis:
- description: SnackTurn provides an MCP (Machine Client Protocol) for AI client integration, documented at https://snackturn.com/developers/mcp/.
  name: SnackTurn MCP
  slug: snackturn-mcp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/snackturn-com/security/snackturn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snackturn-com-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/snackturn-com/llms/snackturn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snackturn-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/snackturn-com/mcp/snackturn-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/snackturn-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/snackturn-com/hosts/snackturn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snackturn-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/snackturn-com/vendors/snackturn-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snackturn-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snackturn.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://snackturn.com/guides/lagos-life-game/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://snackturn.com/developers/mcp/
- group: company
  title: ''
  type: Website
  url: https://snackturn.com/
coverage:
  checked: '2026-11-25'
  detail: MCP endpoint requires POST authentication, blocking public GET access.
  evidence:
  - status: 405
    url: https://snackturn.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-24'
description: SnackTurn offers free browser-based games that require no downloads. It provides a variety of casual games such as puzzle, arcade, card and multiplayer titles, allowing users to play alone or with friends directly in their web browser. The platform emphasizes quick, accessible play sessions and includes features like leaderboards and optional Google sign‑in for saving progress.
image: https://snackturn.com/assets/v-d3617c3872a275cbc6d8/social/snackturn-en.png
layout: provider
mcp_servers:
- description: Remote MCP server at snackturn.com.
  name: SnackTurn MCP Server
  slug: snackturn-com-mcp-yml
modified: '2026-11-24'
name: SnackTurn
nav: Providers
network: true
overview: 'SnackTurn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Browser Games, Puzzle Games, Card Games, Arcade, and Multiplayer.


  SnackTurn''s developer surface includes documentation and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SnackTurn Domain Security
  slug: snackturn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snackturn-com
tags:
- Browser Games
- Puzzle Games
- Card Games
- Arcade
- Multiplayer
- Free Games
website: https://snackturn.com/
---
