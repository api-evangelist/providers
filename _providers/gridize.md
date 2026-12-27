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
- description: MCP (Machine Control Protocol) tools for pixel art generation and animation
  name: Gridize MCP
  slug: gridize-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/gridize/plans/gridize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gridize-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gridize/llms/gridize-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridize-llms.txt
- group: agent
  href: https://artifacts.apis.io/gridize/mcp/gridize-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gridize-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gridize/well-known/gridize-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gridize-well-known.yml
- group: other
  href: https://artifacts.apis.io/gridize/hosts/gridize-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridize-hosts.yml
- group: other
  href: https://artifacts.apis.io/gridize/vendors/gridize-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gridize-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://gridize.dev/auth/register
- group: operate
  title: ''
  type: ChangeLog
  url: https://gridize.dev/changelog
- group: auth
  href: https://artifacts.apis.io/gridize/security/gridize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gridize.dev
- group: docs
  title: ''
  type: Documentation
  url: https://gridize.dev/mcp.md
- group: commercial
  title: ''
  type: Pricing
  url: https://gridize.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://gridize.dev/blog
- group: operate
  title: ''
  type: Contact
  url: https://gridize.dev/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gridize.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gridize.dev/terms
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://gridize.dev/api/mcp
  - status: 200
    url: https://gridize.dev
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Gridize provides AI-powered pixel art generation and animation tools for game developers. Its web studio lets users describe characters to create sprite sheets, GIFs, WebP, and PNG frames, while the desktop app processes local images. The platform emphasizes true pixel grids and controlled palettes, offering free tools like converters, Minecraft generators, and sheet packers. Users receive 30 free credits after email verification, with transparent credit costs displayed before generation. Gridize aims to simplify 2D game asset creation through browser-based AI and downloadable desktop solutions.
image: https://gridize.dev/images/og/home-en.png
layout: provider
mcp_servers:
- description: Remote MCP server at gridize.dev.
  name: Gridize MCP Server
  slug: gridize-mcp-yml
modified: '2026-11-25'
name: Gridize
nav: Providers
network: true
overview: 'Gridize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Pixel Art, Sprite Generation, Animation, and Tools.


  Gridize''s developer surface includes signup flow, changelog, documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Gridize Plans Pricing
  plan_count: 6
  slug: gridize-plans-pricing
- name: Gridize Plans
  plan_count: 0
  slug: gridize-plans
random_paper: 30
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.87
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridize/gridize-2026-12-08T213317.png
security:
- kind: domain-security
  name: Gridize Domain Security
  slug: gridize-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gridize
tags:
- Artificial Intelligence
- Pixel Art
- Sprite Generation
- Animation
- Tools
website: https://gridize.dev
---
