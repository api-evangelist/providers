---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: false
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/abyssfallgame-com/llms/abyssfallgame-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abyssfallgame-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/abyssfallgame-com/mcp/abyssfallgame-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/abyssfallgame-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/abyssfallgame-com/hosts/abyssfallgame-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abyssfallgame-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/abyssfallgame-com/vendors/abyssfallgame-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abyssfallgame-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/abyssfallgame-com/security/abyssfallgame-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abyssfallgame-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abyssfallgame.com/
coverage:
  checked: '2026-10-31'
  detail: The site provides no developer program or public API documentation.
  evidence:
  - status: 200
    url: https://www.abyssfallgame.com/
  reason: no-developer-program
  state: none
created: '2026-10-31'
description: 'Shark Byte Media is an independent game development studio that creates immersive, story‑driven experiences. It is the creator and publisher of Abyssfall: Operation Sunken Crown, a 2D action‑adventure co‑op platformer that invites players to dive into a conspiracy, save the world, and play together. The studio focuses on delivering high‑quality gameplay across PC and console platforms, with plans for releases on Steam, Windows, PlayStation, Xbox, Nintendo Switch, and macOS.'
image: https://www.abyssfallgame.com/android-chrome-512x512.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.abyssfallgame.com.
  name: Shark Byte Media MCP Server
  slug: abyssfallgame-com-mcp-yml
modified: '2026-10-31'
name: Shark Byte Media
nav: Providers
network: true
overview: Shark Byte Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Game, Indie, Video Game, Co-op, and Action-adventure.
plans:
- name: Shark Byte Media Plans Pricing
  plan_count: 0
  slug: abyssfallgame-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Shark Byte Media Rate Limits
  slug: abyssfallgame-com-rate-limits
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 21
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
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abyssfallgame-com/abyssfallgame-com-2026-12-08T090837.png
security:
- kind: authentication
  name: Shark Byte Media Authentication
  slug: abyssfallgame-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Shark Byte Media Domain Security
  slug: abyssfallgame-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abyssfallgame-com
tags:
- Game
- Indie
- Video Game
- Co-op
- Action-adventure
website: https://abyssfallgame.com/
---
