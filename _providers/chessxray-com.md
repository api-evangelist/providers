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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Chess X-Ray provides AI‑powered analysis of chess games via its API. Documentation is available at the pricing page, but no machine‑readable contract was found.
  name: Chess X-Ray API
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
  url: https://chessxray.com/api/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chessxray.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://chessxray.com/support
coverage:
  checked: '2026-11-09'
  detail: Provider documentation exists but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.chessxray.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Chess X-Ray offers AI-powered analysis of chess games. Users can submit their Chess.com or Lichess games, which are evaluated move-by-move using Stockfish. The service returns detailed coaching videos that explain strengths, weaknesses, and strategic insights. It aims to help players improve by providing personalized, video-based feedback generated from advanced engine analysis.
image: https://chessxray.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at chessxray.com requiring OAuth.
  name: Chess X-Ray MCP Server
  slug: chessxray-com-mcp-yml
modified: '2026-11-09'
name: Chess X-Ray
nav: Providers
network: true
overview: 'Chess X-Ray is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Chess, Artificial Intelligence, Gaming, Analysis, and Video.


  Chess X-Ray''s developer surface includes pricing, engineering blog, documentation, support, and 10 more developer resources.'
plans:
- name: Chess X-Ray Plans Pricing
  plan_count: 3
  slug: chessxray-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 20.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.1
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.7
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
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
