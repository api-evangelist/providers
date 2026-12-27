---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server over Streamable HTTP that lets an AI assistant quote job costs, list uploaded photos, convert a photo into pixel art, generate pixel sprites from a text prompt, ch
  name: Img to Pixel MCP Server
  slug: mcp-server
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/imgtopixel-com/authentication/imgtopixel-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imgtopixel-com-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/imgtopixel-com/plans/imgtopixel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgtopixel-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/imgtopixel-com/llms/imgtopixel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imgtopixel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/imgtopixel-com/mcp/imgtopixel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imgtopixel-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imgtopixel-com/well-known/imgtopixel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imgtopixel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/imgtopixel-com/hosts/imgtopixel-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/imgtopixel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/imgtopixel-com/vendors/imgtopixel-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/imgtopixel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgtopixel.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://imgtopixel.com/support
- group: start
  title: ''
  type: SignUp
  url: https://imgtopixel.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgtopixel.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://imgtopixel.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://imgtopixel.com/pricing
- group: auth
  href: https://artifacts.apis.io/imgtopixel-com/security/imgtopixel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgtopixel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imgtopixel.com
- group: docs
  title: ''
  type: Documentation
  url: https://imgtopixel.com/mcp-server
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://imgtopixel.com/mcp
  - status: 200
    url: https://imgtopixel.com
  reason: partner-login
  state: gated
created: '2026-12-13'
description: Img to Pixel provides a remote MCP server that lets AI assistants such as Claude, ChatGPT, Cursor, or VS Code turn user‑uploaded photos into pixel art and generate game‑ready sprite sheets. The service operates via a streamable HTTP endpoint (https://imgtopixel.com/mcp) and requires API keys from the Settings page. Pricing is credit‑based and free tier is available.
image: https://imgtopixel.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server (Streamable HTTP) that turns photos into pixel art and generates pixel sprites from text, acting on the user's Img to Pixel account. Users sign in through OAuth 2.1 (PKCE, consent sc
  name: Img to Pixel MCP server
  slug: img-to-pixel-mcp-server
modified: '2026-12-21'
name: Img to Pixel
nav: Providers
network: true
overview: 'Img to Pixel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pixel Art, Image Generation, Sprites, and MCP.


  Img to Pixel''s developer surface includes authentication, support, signup flow, engineering blog, pricing, documentation, and 10 more developer resources.'
plans:
- name: Img to Pixel Plans Pricing
  plan_count: 3
  slug: imgtopixel-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.1
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Img to Pixel Authentication
  slug: imgtopixel-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Img to Pixel Domain Security
  slug: imgtopixel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imgtopixel-com
tags:
- Company
- Pixel Art
- Image Generation
- Sprites
- MCP
- Artificial Intelligence
website: https://imgtopixel.com
---
