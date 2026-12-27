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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/dinogame-gg/llms/dinogame-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dinogame-gg-llms.txt
- group: agent
  href: https://artifacts.apis.io/dinogame-gg/mcp/dinogame-gg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dinogame-gg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dinogame-gg/well-known/dinogame-gg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dinogame-gg-well-known.yml
- group: other
  href: https://artifacts.apis.io/dinogame-gg/hosts/dinogame-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dinogame-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/dinogame-gg/vendors/dinogame-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dinogame-gg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dinogame-gg/security/dinogame-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dinogame-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dinogame.gg/
- group: company
  title: ''
  type: About
  url: https://dinogame.gg/about/
- group: operate
  title: ''
  type: Contact
  url: https://dinogame.gg/contact/
- group: commercial
  title: ''
  type: Privacy
  url: https://dinogame.gg/privacy/
- group: company
  title: ''
  type: Blog
  url: https://dinogame.gg/blog/
coverage:
  checked: '2026-11-05'
  detail: Only an MCP JSON endpoint is available, no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://api.dinogame.gg/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Dinogame.gg is a curated library of free browser games, offering over 80 titles across arcade, puzzle, strategy, card, word, casino, and memory categories. The site started as a tribute to Google Chrome’s offline T‑Rex Easter egg and now provides instant, no‑login, no‑tracking gameplay directly in the browser. It emphasizes privacy, no in‑app purchases, and a clean experience for players of all ages.
layout: provider
mcp_servers:
- description: Remote MCP server at dinogame.gg.
  name: dinogame-gg MCP Server
  slug: dinogame-gg-mcp-yml
modified: '2026-11-05'
name: dinogame-gg
nav: Providers
network: true
overview: 'dinogame-gg is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Free, Browser, and No-Tracking.


  dinogame-gg''s developer surface includes privacy policy, engineering blog, and 9 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: dinogame-gg Domain Security
  slug: dinogame-gg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dinogame-gg
tags:
- Company
- Games
- Free
- Browser
- No-Tracking
website: https://dinogame.gg/
---
