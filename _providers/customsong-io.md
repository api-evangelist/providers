---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP Model Context Protocol server for CustomSong.io. An assistant signed in with OAuth can list credit prices, open a group song and get its share link, read the memories, write fre
  name: CustomSong.io MCP Server
  slug: customsong-io-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/customsong-io/rate-limits/customsong-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/customsong-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/customsong-io/plans/customsong-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/customsong-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/customsong-io/conventions/customsong-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/customsong-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/customsong-io/authentication/customsong-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/customsong-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/customsong-io/scopes/customsong-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/customsong-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/customsong-io/llms/customsong-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/customsong-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/customsong-io/mcp/customsong-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/customsong-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/customsong-io/well-known/customsong-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/customsong-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/customsong-io/hosts/customsong-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/customsong-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/customsong-io/vendors/customsong-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/customsong-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/customsong-io/security/customsong-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customsong-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://customsong.io/
- group: company
  title: ''
  type: Blog
  url: https://customsong.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://customsong.io/create
- group: commercial
  title: ''
  type: Pricing
  url: https://customsong.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://customsong.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://customsong.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://customsong.io/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://customsong.io/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://customsong.io/mcp-server
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://customsong.io/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://customsong.io/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://customsong.io/mcp
  - status: 200
    url: https://customsong.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'CustomSong.io is an AI song maker for group gift songs: an organiser opens a song for an adult recipient, friends and family add memories through an unlisted share link, and the service writes free lyric drafts with a memory map, sings takes with stock AI voices (ACE-Step and ElevenLabs Music engines) and publishes an unlisted group card. It exposes a remote OAuth-protected MCP server so assistants such as Claude, ChatGPT, Cursor and VS Code can open songs, write drafts and sing takes with the user''s own credits; there are no API keys or public REST API.'
image: https://customsong.io/og.jpg
layout: provider
mcp_servers:
- description: Remote Streamable HTTP MCP server that lets an assistant open a group song, read the memories, write free lyric drafts and sing takes on the signed-in user's CustomSong.io account, using the same engi
  name: CustomSong.io MCP Server
  slug: customsong-io-mcp-server
modified: '2026-12-24'
name: CustomSong.io
nav: Providers
network: true
overview: 'CustomSong.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Generative AI, Songs, and Gifts.


  CustomSong.io''s developer surface includes authentication, engineering blog, getting-started guide, pricing, support, documentation, and 16 more developer resources.'
plans:
- name: CustomSong.io Plans Pricing
  plan_count: 10
  slug: customsong-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: CustomSong.io Rate Limits
  slug: customsong-io-rate-limits
scopes:
- name: CustomSong.io Scopes
  scope_count: 4
  slug: customsong-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 17.9
      score: 29.7
      weight: 0.15
    base: 31.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CustomSong.io Authentication
  slug: customsong-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CustomSong.io Domain Security
  slug: customsong-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: customsong-io
tags:
- Company
- Music
- Generative AI
- Songs
- Gifts
- MCP
- OAuth
website: https://customsong.io/
---
