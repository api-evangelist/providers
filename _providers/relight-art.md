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
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets AI assistants relight photos with the user''s Relight account: list the available relight models and credit costs, list photos uploaded '
  name: Relight MCP Server
  slug: relight-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/relight-art/plans/relight-art-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relight-art-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/relight-art/conventions/relight-art-conventions.yml
  title: ''
  type: Conventions
  url: conventions/relight-art-conventions.yml
- group: auth
  href: https://artifacts.apis.io/relight-art/authentication/relight-art-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relight-art-authentication.yml
- group: auth
  href: https://artifacts.apis.io/relight-art/scopes/relight-art-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/relight-art-scopes.yml
- group: design
  href: https://artifacts.apis.io/relight-art/errors/relight-art-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/relight-art-error-codes.yml
- group: design
  href: https://artifacts.apis.io/relight-art/conformance/relight-art-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relight-art-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relight-art/llms/relight-art-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relight-art-llms.txt
- group: build
  href: https://artifacts.apis.io/relight-art/mcp/relight-art-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/relight-art-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/relight-art/mcp/relight-art-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/relight-art-mcp.yml
- group: agent
  href: https://artifacts.apis.io/relight-art/well-known/relight-art-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relight-art-well-known.yml
- group: other
  href: https://artifacts.apis.io/relight-art/hosts/relight-art-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/relight-art-hosts.yml
- group: build
  href: https://artifacts.apis.io/relight-art/integrations/relight-art-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/relight-art-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/relight-art/vendors/relight-art-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/relight-art-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://relight.art
- group: docs
  title: ''
  type: Documentation
  url: https://relight.art/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://relight.art/pricing
- group: company
  title: ''
  type: Blog
  url: https://relight.art/blog
- group: operate
  title: ''
  type: Support
  url: https://relight.art/support
- group: start
  title: ''
  type: SignUp
  url: https://relight.art/sign-up?callbackUrl=%2F%23editor
- group: start
  title: ''
  type: Login
  url: https://relight.art/sign-in?callbackUrl=%2F%23batch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relight.art/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relight.art/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://relight.art/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://relight.art/acceptable-use
- group: auth
  href: https://artifacts.apis.io/relight-art/security/relight-art-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relight-art-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://relight.art/mcp
  - status: 200
    url: https://relight.art
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Relight (relight.art) is a browser-based AI photo relighting service: users upload a JPG, PNG or WebP photo, pick a lighting preset such as golden hour, studio softbox, neon or candlelight, or place the light themselves, and an image model (Nano Banana 2.1 or GPT Image 2) redraws only the lighting while the subject, pose, framing and background stay. Relight publishes a remote MCP server at https://relight.art/mcp so assistants such as Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf can list uploads, relight photos and check tasks and credits, authenticated through OAuth 2.1 with PKCE or a plan-issued API key.'
image: https://relight.art/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at relight.art over streamable HTTP requiring OAuth; 6 tools listed.
  name: Relight MCP Server
  slug: art-relight-mcp
modified: '2026-12-24'
name: Relight
nav: Providers
network: true
overview: 'Relight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Editing, Photo Relighting, and Generative AI.


  Relight''s developer surface includes authentication, documentation, pricing, engineering blog, support, signup flow, and 19 more developer resources.'
plans:
- name: Relight Plans Pricing
  plan_count: 9
  slug: relight-art-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Relight Rate Limits
  slug: relight-art-rate-limits
scopes:
- name: Relight Scopes
  scope_count: 4
  slug: relight-art-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 17.9
      score: 35.0
      weight: 0.15
    base: 27.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.17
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
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Relight Authentication
  slug: relight-art-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Relight Domain Security
  slug: relight-art-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: relight-art
tags:
- Company
- Artificial Intelligence
- Image Editing
- Photo Relighting
- Generative AI
- MCP
- Photography
website: https://relight.art
---
