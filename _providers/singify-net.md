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
- description: Remote Streamable HTTP MCP server for Toplinery. An assistant signed in through OAuth (PKCE, CIMD or dynamic client registration) can list credit prices, sing the user's own lyrics as guide takes or a
  name: Toplinery MCP Server
  slug: toplinery-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/singify-net/rate-limits/singify-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/singify-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/singify-net/plans/singify-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/singify-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/singify-net/conventions/singify-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/singify-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/singify-net/authentication/singify-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/singify-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/singify-net/scopes/singify-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/singify-net-scopes.yml
- group: design
  href: https://artifacts.apis.io/singify-net/conformance/singify-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/singify-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/singify-net/llms/singify-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singify-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/singify-net/well-known/singify-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/singify-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/singify-net/hosts/singify-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/singify-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/singify-net/integrations/singify-net-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/singify-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/singify-net/vendors/singify-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/singify-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/singify-net/security/singify-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singify-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://singify.net
- group: docs
  title: ''
  type: Documentation
  url: https://singify.net/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://singify.net/create
- group: commercial
  title: ''
  type: Pricing
  url: https://singify.net/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://singify.net/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://singify.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://singify.net/support
- group: start
  title: ''
  type: Login
  url: https://singify.net/sign-in
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://singify.net/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://singify.net/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://singify.net/mcp
  - status: 200
    url: https://singify.net
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Toplinery (singify.net) is a vocal studio for singers and songwriters: a free in-browser vocal bench (auto-tune, pitch editor, harmonies, range and key, live tuner) and a credit-based AI singer that sings your own lyrics in stock synthetic voices as song-demo guide takes, Studio vocals on ElevenLabs Music, and a cappella/backing splits on Demucs. It publishes a remote OAuth-protected MCP server so Claude, ChatGPT, Cursor, VS Code, Codex and Windsurf can start takes and splits on the user''s own credits. Toplinery is independent and not affiliated with FineShare or its Singify app.'
image: https://singify.net/og.jpg
layout: provider
mcp_servers:
- description: Remote Streamable HTTP MCP server that lets an assistant start AI guide-vocal takes, Studio vocals and splits on the user's own Toplinery credits, and read back takes and balance.
  name: Toplinery MCP server
  slug: toplinery-mcp-server
modified: '2026-12-24'
name: Toplinery
nav: Providers
network: true
overview: 'Toplinery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Audio, Artificial Intelligence, and Voice.


  Toplinery''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 17 more developer resources.'
plans:
- name: Toplinery Plans Pricing
  plan_count: 10
  slug: singify-net-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Toplinery Rate Limits
  slug: singify-net-rate-limits
scopes:
- name: Toplinery Scopes
  scope_count: 4
  slug: singify-net-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 15.1
      score: 34.0
      weight: 0.15
    base: 31.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Toplinery Authentication
  slug: singify-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Toplinery Domain Security
  slug: singify-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: singify-net
tags:
- Company
- Music
- Audio
- Artificial Intelligence
- Voice
- MCP
- Songwriting
website: https://singify.net
---
