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
- description: Free chess analysis API providing best-move, opening lookup, Elo calculation, daily puzzle and other tools via GET endpoints.
  name: ChessVox API
  slug: chessvox-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/chessvox-com/plans/chessvox-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chessvox-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/chessvox-com/security/chessvox-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/chessvox-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/chessvox-com/llms/chessvox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chessvox-com-llms.txt
- group: build
  href: https://artifacts.apis.io/chessvox-com/mcp/chessvox-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chessvox-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chessvox-com/mcp/chessvox-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chessvox-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/chessvox-com/well-known/chessvox-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chessvox-com-security.txt
- group: agent
  href: https://artifacts.apis.io/chessvox-com/well-known/chessvox-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chessvox-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/chessvox-com/hosts/chessvox-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chessvox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/chessvox-com/vendors/chessvox-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chessvox-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/chessvox-com/packages/chessvox-com-packages.yml
  title: ''
  type: SDKs
  url: packages/chessvox-com-packages.yml
- group: build
  href: https://artifacts.apis.io/chessvox-com/packages/chessvox-com-packages.yml
  title: ''
  type: Packages
  url: packages/chessvox-com-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://chessvox.com/press
- group: start
  title: ''
  type: Login
  url: https://chessvox.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://chessvox.com/tools/setup-sprint
- group: auth
  href: https://artifacts.apis.io/chessvox-com/security/chessvox-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chessvox-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chessvox-com/security/chessvox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chessvox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chessvox.com
- group: docs
  title: ''
  type: Documentation
  url: https://chessvox.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://chessvox.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chessvox.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chessvox.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://chessvox.com/blog
- group: operate
  title: ''
  type: Support
  url: https://chessvox.com/help
coverage:
  checked: '2026-12-20'
  detail: Developer docs provide endpoint list but no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://chessvox.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: ChessVox provides a free chess analysis and game review service that lets users submit games from Chess.com or Lichess and receive move‑by‑move AI feedback. The platform offers tools such as best‑move suggestions, opening exploration, Elo estimation, daily puzzles, and a suite of training utilities. It operates a keyless JSON API with four public GET endpoints at /api/v1 and an MCP streamable‑http endpoint at /api/mcp. Rate limits are 20 requests per minute for engine calls and 120 per minute for other endpoints per IP.
image: https://chessvox.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at chessvox.com.
  name: ChessVox Chess API MCP Server
  slug: chessvox-com-mcp-yml
modified: '2026-12-19'
name: ChessVox Chess API
nav: Providers
network: true
overview: 'ChessVox Chess API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Chess, Artificial Intelligence, Analysis, Gaming, and Free.


  ChessVox Chess API''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, and 18 more developer resources.'
plans:
- name: ChessVox Chess API Plans Pricing
  plan_count: 4
  slug: chessvox-com-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 29.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ChessVox Chess API Domain Security
  slug: chessvox-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ChessVox Chess API Vulnerability Disclosure
  slug: chessvox-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: chessvox-com
tags:
- Chess
- Artificial Intelligence
- Analysis
- Gaming
- Free
website: https://chessvox.com
---
