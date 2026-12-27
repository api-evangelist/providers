---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol connector for ChatGPT and Claude. A signed-in player asks a question about their own chess.com or Lichess games; the ask_video tool starts a Stockfish-checked video answe
  name: Chess X-Ray MCP Server
  slug: chess-x-ray-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/chessxray-com/mcp/chessxray-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chessxray-com-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/chessxray-com/plans/chessxray-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chessxray-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/chessxray-com/llms/chessxray-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chessxray-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/chessxray-com/well-known/chessxray-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chessxray-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/chessxray-com/hosts/chessxray-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chessxray-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/chessxray-com/vendors/chessxray-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chessxray-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chessxray.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://chessxray.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://chessxray.com/blog
- group: auth
  href: https://artifacts.apis.io/chessxray-com/security/chessxray-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chessxray-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chessxray.com
- group: docs
  title: ''
  type: Documentation
  url: https://chessxray.com/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chessxray.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://chessxray.com/support
- group: start
  title: ''
  type: Login
  url: https://chessxray.com/login?lang=en
- group: operate
  title: ''
  type: FAQ
  url: https://chessxray.com/faq
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://chessxray.com/api/mcp
  - status: 200
    url: https://chessxray.com
  reason: partner-login
  state: gated
created: '2026-11-09'
description: Chess X-Ray offers AI-powered analysis of chess games. Users can submit their Chess.com or Lichess games, which are evaluated move-by-move using Stockfish. The service returns detailed coaching videos that explain strengths, weaknesses, and strategic insights. It aims to help players improve by providing personalized, video-based feedback generated from advanced engine analysis.
image: https://chessxray.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at chessxray.com requiring OAuth; 2 tools listed.
  name: Chess X-Ray MCP Server
  slug: chessxray-com-mcp-yml
modified: '2026-12-02'
name: Chess X-Ray
nav: Providers
network: true
overview: 'Chess X-Ray is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Chess, Artificial Intelligence, Gaming, Analysis, and Video.


  Chess X-Ray''s developer surface includes pricing, engineering blog, documentation, support, FAQ, and 11 more developer resources.'
plans:
- name: Chess X-Ray Plans Pricing
  plan_count: 3
  slug: chessxray-com-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chessxray-com/chessxray-com-2026-12-08T195918.png
security:
- kind: domain-security
  name: Chess X-Ray Domain Security
  slug: chessxray-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chessxray-com
tags:
- Chess
- Artificial Intelligence
- Gaming
- Analysis
- Video
website: https://chessxray.com
---
