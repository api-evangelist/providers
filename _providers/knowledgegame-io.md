---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: API for The Game of Knowledge trivia platform
  name: Knowledge Game API
  slug: knowledge-game-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/knowledgegame-io/llms/knowledgegame-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowledgegame-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/knowledgegame-io/mcp/knowledgegame-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/knowledgegame-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/knowledgegame-io/hosts/knowledgegame-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/knowledgegame-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/knowledgegame-io/vendors/knowledgegame-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/knowledgegame-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.knowledgegame.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.knowledgegame.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.knowledgegame.io/press
- group: auth
  href: https://artifacts.apis.io/knowledgegame-io/security/knowledgegame-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowledgegame-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowledgegame.io/
created: '2026-12-25'
description: The Game of Knowledge (knowledgegame.io) is a free daily trivia and general knowledge game made in Canada. It offers a daily Motherlode mine, Daily Ten quizzes, and additional games like Double or Nothing, Timeline, and topic quizzes. No ads, no sign‑up, and it runs entirely in the browser, with optional home‑screen installation. Players can share scores, challenge friends, and enjoy a variety of quiz topics without registration.
image: https://www.knowledgegame.io/images/motherlode/og-2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.knowledgegame.io.
  name: The Game of Knowledge MCP Server
  slug: knowledgegame-io-mcp-yml
modified: '2026-12-25'
name: The Game of Knowledge
nav: Providers
network: true
overview: The Game of Knowledge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trivia, Daily Games, General Knowledge, Browser Game, and No Sign Up.
random_paper: 31
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Game of Knowledge Domain Security
  slug: knowledgegame-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: knowledgegame-io
tags:
- Trivia
- Daily Games
- General Knowledge
- Browser Game
- No Sign Up
- Canada
- Quizzes
website: https://knowledgegame.io/
---
