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
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE) that lets AI assistants list the AI steps and their credit prices, make photo backgrounds transparent with Cutout or Fine Matte, poll jobs, lis
  name: Transparent-Background.com MCP Server
  slug: transparent-background-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/transparent-background-com/rate-limits/transparent-background-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transparent-background-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transparent-background-com/plans/transparent-background-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transparent-background-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/transparent-background-com/authentication/transparent-background-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transparent-background-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/transparent-background-com/scopes/transparent-background-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/transparent-background-com-scopes.yml
- group: agent
  href: https://artifacts.apis.io/transparent-background-com/llms/transparent-background-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transparent-background-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/transparent-background-com/mcp/transparent-background-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/transparent-background-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/transparent-background-com/well-known/transparent-background-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transparent-background-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/transparent-background-com/hosts/transparent-background-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transparent-background-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/transparent-background-com/integrations/transparent-background-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/transparent-background-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/transparent-background-com/vendors/transparent-background-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transparent-background-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/transparent-background-com/security/transparent-background-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transparent-background-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transparent-background.com
- group: docs
  title: ''
  type: Documentation
  url: https://transparent-background.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://transparent-background.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://transparent-background.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transparent-background.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transparent-background.com/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://transparent-background.com/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://transparent-background.com/mcp-server
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://transparent-background.com/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://transparent-background.com/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://transparent-background.com/mcp
  - status: 200
    url: https://transparent-background.com
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Transparent-Background.com is a transparent background maker: free in-browser tools (Ink to Alpha, colour key, transparency checker, editor and PNG/WebP/AVIF export) that make image backgrounds transparent without uploading, plus paid server-side AI cutout steps (Cutout on Recraft Remove Background, Fine Matte on BiRefNet matting) billed in credits. Its programmatic surface is a remote Model Context Protocol server over Streamable HTTP, secured with OAuth 2.1, that lets AI assistants run the AI cutout steps, check jobs and read credit balances on the user''s account.'
image: https://transparent-background.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at transparent-background.com over streamable HTTP requiring OAuth; 5 tools listed.
  name: Transparent-Background.com MCP Server
  slug: com-transparent-background-mcp
modified: '2026-12-24'
name: Transparent-Background.com
nav: Providers
network: true
overview: 'Transparent-Background.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Image Processing, Background Removal, Transparency, MCP, and Artificial Intelligence.


  Transparent-Background.com''s developer surface includes authentication, documentation, pricing, support, FAQ, getting-started guide, and 15 more developer resources.'
plans:
- name: Transparent-Background.com Plans Pricing
  plan_count: 10
  slug: transparent-background-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Transparent-Background.com Rate Limits
  slug: transparent-background-com-rate-limits
scopes:
- name: Transparent-Background.com Scopes
  scope_count: 4
  slug: transparent-background-com-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 27.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 12
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 19.0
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
  name: Transparent-Background.com Authentication
  slug: transparent-background-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Transparent-Background.com Domain Security
  slug: transparent-background-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transparent-background-com
tags:
- Image Processing
- Background Removal
- Transparency
- MCP
- Artificial Intelligence
- Image Editing
- OAuth 2.1
website: https://transparent-background.com
---
