---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an AI assistant turn a user's own lyrics into sung songs on their AISongMaker.me account, poll song status, list recent songs, read eng
  name: AISongMaker.me MCP Server
  slug: aisongmaker-me-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/aisongmaker-me/rate-limits/aisongmaker-me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aisongmaker-me-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aisongmaker-me/plans/aisongmaker-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aisongmaker-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aisongmaker-me/conventions/aisongmaker-me-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aisongmaker-me-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aisongmaker-me/authentication/aisongmaker-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aisongmaker-me-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aisongmaker-me/scopes/aisongmaker-me-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aisongmaker-me-scopes.yml
- group: agent
  href: https://artifacts.apis.io/aisongmaker-me/llms/aisongmaker-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aisongmaker-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/aisongmaker-me/mcp/aisongmaker-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aisongmaker-me-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aisongmaker-me/well-known/aisongmaker-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aisongmaker-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/aisongmaker-me/hosts/aisongmaker-me-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aisongmaker-me-hosts.yml
- group: build
  href: https://artifacts.apis.io/aisongmaker-me/integrations/aisongmaker-me-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aisongmaker-me-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aisongmaker-me/vendors/aisongmaker-me-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aisongmaker-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aisongmaker-me/security/aisongmaker-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aisongmaker-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aisongmaker.me
- group: docs
  title: ''
  type: Documentation
  url: https://aisongmaker.me/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://aisongmaker.me/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://aisongmaker.me/create
- group: commercial
  title: ''
  type: Pricing
  url: https://aisongmaker.me/pricing
- group: company
  title: ''
  type: Blog
  url: https://aisongmaker.me/blog
- group: operate
  title: ''
  type: Support
  url: https://aisongmaker.me/support
- group: start
  title: ''
  type: SignUp
  url: https://aisongmaker.me/sign-up
- group: start
  title: ''
  type: Login
  url: https://aisongmaker.me/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aisongmaker.me/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aisongmaker.me/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aisongmaker.me/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aisongmaker.me/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aisongmaker.me/mcp
  - status: 200
    url: https://aisongmaker.me
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'AISongMaker.me is an AI song generator and song maker: users write lyrics with a free AI lyrics writer or paste their own, arrange them in sections, pick a genre, mood, voice and language, and get a sung song with synced lyrics (LRC and SRT files) and a lyric clip. It routes licensed music engines (ACE-Step, ElevenLabs Music, Demucs for karaoke splits) on a credit system, and exposes a remote MCP server secured with OAuth so assistants such as Claude, ChatGPT and Cursor can make songs on a user''s account.'
image: https://aisongmaker.me/og.jpg
layout: provider
mcp_servers:
- description: First-party remote MCP server (Streamable HTTP) that lets an assistant turn the user's own lyrics into sung songs on their AISongMaker.me account, check song status, list songs and read the credit bal
  name: AISongMaker.me MCP server
  slug: aisongmaker-me-mcp-server
modified: '2026-12-24'
name: AISongMaker.me
nav: Providers
network: true
overview: 'AISongMaker.me is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Music, Generative AI, and Songwriting.


  AISongMaker.me''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, support, signup flow, and 18 more developer resources.'
plans:
- name: AISongMaker.me Plans Pricing
  plan_count: 10
  slug: aisongmaker-me-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: AISongMaker.me Rate Limits
  slug: aisongmaker-me-rate-limits
scopes:
- name: AISongMaker.me Scopes
  scope_count: 4
  slug: aisongmaker-me-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 17.9
      score: 29.7
      weight: 0.15
    base: 30.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 19.0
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
  name: AISongMaker.me Authentication
  slug: aisongmaker-me-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AISongMaker.me Domain Security
  slug: aisongmaker-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aisongmaker-me
tags:
- Company
- Artificial Intelligence
- Music
- Generative AI
- Songwriting
- Lyrics
- MCP
- Audio
website: https://aisongmaker.me
---
