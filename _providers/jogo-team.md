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
  href: https://artifacts.apis.io/jogo-team/llms/jogo-team-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jogo-team-llms.txt
- group: agent
  href: https://artifacts.apis.io/jogo-team/mcp/jogo-team-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jogo-team-mcp.yml
- group: other
  href: https://artifacts.apis.io/jogo-team/hosts/jogo-team-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jogo-team-hosts.yml
- group: other
  href: https://artifacts.apis.io/jogo-team/vendors/jogo-team-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jogo-team-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://jogo.team/login/magic/
- group: auth
  href: https://artifacts.apis.io/jogo-team/security/jogo-team-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jogo-team-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jogo.team/
- group: operate
  title: ''
  type: HelpCenter
  url: https://jogo.team/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jogo.team/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jogo.team/privacy/
coverage:
  checked: '2026-11-13'
  detail: No public API documentation or machine‑readable contract was found on the provider's domain.
  evidence:
  - status: no-response
    url: https://api.jogo.team/
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: JoGo.Team is a sports matchmaking platform that connects players and organizers for pickup games across multiple sports such as soccer, football, tennis, pickleball, basketball, and more. Users can browse local games in over 1,600 cities across 12 countries, join existing matches, or create their own events. The service provides scheduling, venue details, skill level matching, and payment handling, fostering community engagement and active lifestyles worldwide.
image: https://jogo.team/static/images/jogo-og-neutral-en.cf058af92127.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at jogo.team.
  name: JoGo.Team MCP Server
  slug: jogo-team-mcp-yml
modified: '2026-11-13'
name: JoGo.Team
nav: Providers
network: true
overview: JoGo.Team is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Matchmaking, Community, Mobile App, and Pickup Games.
random_paper: 19
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jogo-team/jogo-team-2026-12-08T221937.png
security:
- kind: domain-security
  name: JoGo.Team Domain Security
  slug: jogo-team-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jogo-team
tags:
- Sports
- Matchmaking
- Community
- Mobile App
- Pickup Games
- Platform
website: https://jogo.team/
---
