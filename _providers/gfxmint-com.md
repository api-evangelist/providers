---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gfxmint-com/plans/gfxmint-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gfxmint-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gfxmint-com/llms/gfxmint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gfxmint-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gfxmint-com/mcp/gfxmint-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gfxmint-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/gfxmint-com/hosts/gfxmint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gfxmint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gfxmint-com/vendors/gfxmint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gfxmint-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gfxmint.com/terms
- group: operate
  title: ''
  type: Support
  url: https://gfxmint.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gfxmint.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gfxmint.com/pricing
- group: start
  title: ''
  type: Login
  url: https://gfxmint.com/sign-in
- group: auth
  href: https://artifacts.apis.io/gfxmint-com/security/gfxmint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gfxmint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gfxmint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gfxmint.com/mcp
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://gfxmint.com/api/mcp
  - status: 200
    url: https://gfxmint.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-12'
description: GFXMint provides a pure CC0 1.0 visual game‑asset library for Unity, Godot, Unreal, Blender and Roblox developers. It offers icons, 2D props, surface decals, 1K PBR textures, backgrounds, 9‑slice UI kits and VFX masks, all downloadable via a Remote MCP API. The library is free to use without attribution and includes pricing plans for bulk downloads and AI‑generated assets.
image: https://gfxmint.com/og/46cc8cfb82f43bc8.png
layout: provider
mcp_servers:
- description: Remote MCP server at gfxmint.com.
  name: GFXMint MCP Server
  slug: gfxmint-com-mcp-yml
modified: '2026-12-12'
name: GFXMint
nav: Providers
network: true
overview: 'GFXMint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CC0, Game Assets, Unity, and Godot.


  GFXMint''s developer surface includes support, pricing, documentation, and 10 more developer resources.'
plans:
- name: GFXMint Plans Pricing
  plan_count: 3
  slug: gfxmint-com-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 20.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GFXMint Domain Security
  slug: gfxmint-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gfxmint-com
tags:
- Company
- CC0
- Game Assets
- Unity
- Godot
- Unreal
- Blender
- Roblox
website: https://gfxmint.com/
---
