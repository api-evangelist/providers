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
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets AI assistants edit photos on a photoeditai.io account: change, remove or rewrite text inside boxes, apply a Look, cut out the subject, '
  name: photoeditai.io MCP Server
  slug: photoeditai-io-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/photoeditai-io/rate-limits/photoeditai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/photoeditai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/photoeditai-io/plans/photoeditai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photoeditai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/photoeditai-io/conventions/photoeditai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/photoeditai-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/photoeditai-io/authentication/photoeditai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photoeditai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/photoeditai-io/scopes/photoeditai-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/photoeditai-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/photoeditai-io/lifecycle/photoeditai-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/photoeditai-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/photoeditai-io/errors/photoeditai-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/photoeditai-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/photoeditai-io/conformance/photoeditai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/photoeditai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/photoeditai-io/llms/photoeditai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photoeditai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/photoeditai-io/mcp/photoeditai-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/photoeditai-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/photoeditai-io/well-known/photoeditai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/photoeditai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/photoeditai-io/hosts/photoeditai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/photoeditai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/photoeditai-io/integrations/photoeditai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/photoeditai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/photoeditai-io/vendors/photoeditai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/photoeditai-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/photoeditai-io/security/photoeditai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photoeditai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photoeditai.io
- group: docs
  title: ''
  type: Documentation
  url: https://photoeditai.io/guides
- group: company
  title: ''
  type: Blog
  url: https://photoeditai.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://photoeditai.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://photoeditai.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photoeditai.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photoeditai.io/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://photoeditai.io/acceptable-use
- group: other
  title: ''
  type: RefundPolicy
  url: https://photoeditai.io/refund-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://photoeditai.io/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://photoeditai.io/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://photoeditai.io/mcp
  - status: 200
    url: https://photoeditai.io
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'photoeditai.io is an AI photo editor that works in layers: a user uploads a JPG, PNG or WebP photo, paints or lassoes an area and describes the change, and each AI edit (area edit, removal, text rewrite, Look colour grade, expand, cut-out, upscale) lands on its own layer that can be hidden, faded, reordered or redone, with flattened exports and no watermark. Edits are paid with credits from subscription plans or one-time packs. For agents it runs a remote MCP server at https://photoeditai.io/mcp (Streamable HTTP, OAuth 2.1 with PKCE or an API key as bearer token) that exposes the same editing tools to Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf.'
image: https://photoeditai.io/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at photoeditai.io over streamable HTTP requiring OAuth; 12 tools listed.
  name: photoeditai.io MCP server
  slug: io-photoeditai-mcp
modified: '2026-12-24'
name: photoeditai.io
nav: Providers
network: true
overview: 'photoeditai.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Editing, Photo Editing, and Generative AI.


  photoeditai.io''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 21 more developer resources.'
plans:
- name: photoeditai.io Plans Pricing
  plan_count: 7
  slug: photoeditai-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: photoeditai.io Rate Limits
  slug: photoeditai-io-rate-limits
scopes:
- name: photoeditai.io Scopes
  scope_count: 4
  slug: photoeditai-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    base: 29.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.62
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: photoeditai.io Authentication
  slug: photoeditai-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: photoeditai.io Domain Security
  slug: photoeditai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: photoeditai-io
tags:
- Company
- Artificial Intelligence
- Image Editing
- Photo Editing
- Generative AI
- MCP
website: https://photoeditai.io
---
