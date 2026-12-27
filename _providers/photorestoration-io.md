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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets Claude, ChatGPT, Codex, Cursor, VS Code, Windsurf and other assistants restore photos on a user''s PhotoRestoration.io account: list upl'
  name: PhotoRestoration.io MCP Server
  slug: photorestoration-io-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/photorestoration-io/rate-limits/photorestoration-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/photorestoration-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/photorestoration-io/plans/photorestoration-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photorestoration-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/photorestoration-io/conventions/photorestoration-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/photorestoration-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/photorestoration-io/authentication/photorestoration-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photorestoration-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/photorestoration-io/scopes/photorestoration-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/photorestoration-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/photorestoration-io/errors/photorestoration-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/photorestoration-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/photorestoration-io/llms/photorestoration-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photorestoration-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/photorestoration-io/mcp/photorestoration-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/photorestoration-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/photorestoration-io/well-known/photorestoration-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/photorestoration-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/photorestoration-io/hosts/photorestoration-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/photorestoration-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/photorestoration-io/vendors/photorestoration-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/photorestoration-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/photorestoration-io/security/photorestoration-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photorestoration-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photorestoration.io/
- group: docs
  title: ''
  type: Documentation
  url: https://photorestoration.io/restore
- group: commercial
  title: ''
  type: Pricing
  url: https://photorestoration.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photorestoration.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photorestoration.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://photorestoration.io/support
- group: start
  title: ''
  type: SignUp
  url: https://photorestoration.io/sign-up?callbackUrl=%2F%23editor
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://photorestoration.io/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://photorestoration.io/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://photorestoration.io/mcp
  - status: 200
    url: https://photorestoration.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'PhotoRestoration.io is an AI photo-restoration service for old prints and scans: a free damage map marks scratches, tears, stains and fading, then the user picks Gentle, Standard or Most faithful repair, Classic color or an upscale for print, with every restored face checked against the original by a same-person check. It runs on prepaid credits and subscriptions, and exposes its restorer to AI assistants through a remote, OAuth-protected MCP server (API keys are available on higher plans for scripts).'
image: https://photorestoration.io/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at photorestoration.io over streamable HTTP requiring OAuth; 8 tools listed.
  name: PhotoRestoration.io MCP Server
  slug: photorestoration-io
modified: '2026-12-25'
name: PhotoRestoration.io
nav: Providers
network: true
overview: 'PhotoRestoration.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photo Restoration, Image Processing, Artificial Intelligence, and MCP.


  PhotoRestoration.io''s developer surface includes authentication, documentation, pricing, support, signup flow, and 16 more developer resources.'
plans:
- name: PhotoRestoration.io Plans Pricing
  plan_count: 7
  slug: photorestoration-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: PhotoRestoration.io Rate Limits
  slug: photorestoration-io-rate-limits
scopes:
- name: PhotoRestoration.io Scopes
  scope_count: 4
  slug: photorestoration-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 28.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PhotoRestoration.io Authentication
  slug: photorestoration-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PhotoRestoration.io Domain Security
  slug: photorestoration-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: photorestoration-io
tags:
- Company
- Photo Restoration
- Image Processing
- Artificial Intelligence
- MCP
- Colorization
- Consumer
website: https://photorestoration.io/
---
