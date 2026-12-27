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
  score: 34.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Streamable HTTP MCP server that lets Claude, ChatGPT, Codex, Cursor and other MCP clients list a user's uploaded photos, quote credit costs, remove the clutter the user picks with Clean, Deep o
  name: photocleanup.co MCP Server
  slug: photocleanup-co-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/photocleanup-co/rate-limits/photocleanup-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/photocleanup-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/photocleanup-co/plans/photocleanup-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photocleanup-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/photocleanup-co/conventions/photocleanup-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/photocleanup-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/photocleanup-co/authentication/photocleanup-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photocleanup-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/photocleanup-co/scopes/photocleanup-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/photocleanup-co-scopes.yml
- group: design
  href: https://artifacts.apis.io/photocleanup-co/errors/photocleanup-co-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/photocleanup-co-error-codes.yml
- group: design
  href: https://artifacts.apis.io/photocleanup-co/conformance/photocleanup-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/photocleanup-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/photocleanup-co/llms/photocleanup-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photocleanup-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/photocleanup-co/mcp/photocleanup-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/photocleanup-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/photocleanup-co/well-known/photocleanup-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/photocleanup-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/photocleanup-co/hosts/photocleanup-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/photocleanup-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/photocleanup-co/vendors/photocleanup-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/photocleanup-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/photocleanup-co/security/photocleanup-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photocleanup-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photocleanup.co
- group: docs
  title: ''
  type: Documentation
  url: https://photocleanup.co/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://photocleanup.co/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://photocleanup.co/pricing
- group: operate
  title: ''
  type: Support
  url: https://photocleanup.co/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photocleanup.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photocleanup.co/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://photocleanup.co/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://photocleanup.co/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://photocleanup.co/acceptable-use
- group: other
  title: ''
  type: AITransparency
  url: https://photocleanup.co/faq
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://photocleanup.co/mcp
  - status: 200
    url: https://photocleanup.co
  reason: partner-login
  state: gated
created: '2026-12-24'
description: photocleanup.co is a browser-based AI photo clean-up service for photos people are about to post or list, such as real-estate and rental listings. A Clutter scan (Gemini 3 Flash) lists the loose items in a photo as a checklist, the user ticks what goes, and only those areas are removed with Clean (LaMa), Deep or Deep Best, leaving walls, fixtures and defects untouched and producing a clean-up log of what was removed. Watermarks, logos and signatures are always refused. Developers and AI assistants reach it through a hosted Streamable HTTP MCP server secured with OAuth 2.1 or plan-included API keys, billed in credits.
image: https://photocleanup.co/og.jpg
layout: provider
mcp_servers:
- description: Hosted Streamable HTTP MCP server that lets an assistant quote, run and track photo clutter removals on the signed-in user's photocleanup.co account.
  name: photocleanup.co MCP server
  slug: photocleanup-co-mcp-server
modified: '2026-12-24'
name: photocleanup.co
nav: Providers
network: true
overview: 'photocleanup.co is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photo Editing, Image Processing, Artificial Intelligence, and Real Estate.


  photocleanup.co''s developer surface includes authentication, documentation, pricing, support, FAQ, and 19 more developer resources.'
plans:
- name: photocleanup.co Plans Pricing
  plan_count: 7
  slug: photocleanup-co-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: photocleanup.co Rate Limits
  slug: photocleanup-co-rate-limits
scopes:
- name: photocleanup.co Scopes
  scope_count: 4
  slug: photocleanup-co-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    base: 28.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: photocleanup.co Authentication
  slug: photocleanup-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: photocleanup.co Domain Security
  slug: photocleanup-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: photocleanup-co
tags:
- Company
- Photo Editing
- Image Processing
- Artificial Intelligence
- Real Estate
- MCP
- Object Removal
website: https://photocleanup.co
---
