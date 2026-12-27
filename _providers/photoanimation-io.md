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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server for restoring and animating photos from an AI assistant: list models and credit costs, upload a consented photo, restore it, animate it with a motion, quality and '
  name: PhotoAnimation.io MCP Server
  slug: photoanimation-io-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/photoanimation-io/plans/photoanimation-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photoanimation-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/photoanimation-io/conventions/photoanimation-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/photoanimation-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/photoanimation-io/authentication/photoanimation-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photoanimation-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/photoanimation-io/scopes/photoanimation-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/photoanimation-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/photoanimation-io/errors/photoanimation-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/photoanimation-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/photoanimation-io/conformance/photoanimation-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/photoanimation-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/photoanimation-io/llms/photoanimation-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photoanimation-io-llms.txt
- group: build
  href: https://artifacts.apis.io/photoanimation-io/mcp/photoanimation-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/photoanimation-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/photoanimation-io/mcp/photoanimation-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/photoanimation-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/photoanimation-io/well-known/photoanimation-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/photoanimation-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/photoanimation-io/hosts/photoanimation-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/photoanimation-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/photoanimation-io/vendors/photoanimation-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/photoanimation-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/photoanimation-io/security/photoanimation-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photoanimation-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photoanimation.io
- group: docs
  title: ''
  type: Documentation
  url: https://photoanimation.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://photoanimation.io/pricing
- group: start
  title: ''
  type: Login
  url: https://photoanimation.io/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://photoanimation.io/sign-up
- group: operate
  title: ''
  type: Support
  url: https://photoanimation.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photoanimation.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photoanimation.io/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://photoanimation.io/acceptable-use
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://photoanimation.io/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://photoanimation.io/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://photoanimation.io/mcp
  - status: 200
    url: https://photoanimation.io
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'PhotoAnimation.io is a browser studio that restores old family photographs and animates them with AI: scratches and fading are removed, colour can be added, and a photo becomes a short silent clip with one gentle motion while every face is checked to stay the same person. It publishes a remote MCP server (Streamable HTTP, OAuth 2.1 or API-key bearer) that lets Claude, ChatGPT, Cursor and other assistants upload, restore and animate photos with the user''s own credits, plus llms.txt and Markdown twins of every page. Pricing is credit-based, with personal and team subscriptions and one-time credit packs.'
image: https://photoanimation.io/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at photoanimation.io over streamable HTTP requiring OAuth; 7 tools listed.
  name: PhotoAnimation.io MCP server
  slug: io-photoanimation-mcp
modified: '2026-12-24'
name: PhotoAnimation.io
nav: Providers
network: true
overview: 'PhotoAnimation.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photo Restoration, Image Animation, Artificial Intelligence, and Generative Video.


  PhotoAnimation.io''s developer surface includes authentication, documentation, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: PhotoAnimation.io Plans Pricing
  plan_count: 9
  slug: photoanimation-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: PhotoAnimation.io Rate Limits
  slug: photoanimation-io-rate-limits
scopes:
- name: PhotoAnimation.io Scopes
  scope_count: 4
  slug: photoanimation-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 15.1
      score: 34.0
      weight: 0.15
    base: 27.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.98
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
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
  name: PhotoAnimation.io Authentication
  slug: photoanimation-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PhotoAnimation.io Domain Security
  slug: photoanimation-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: photoanimation-io
tags:
- Company
- Photo Restoration
- Image Animation
- Artificial Intelligence
- Generative Video
- MCP
- Family History
website: https://photoanimation.io
---
