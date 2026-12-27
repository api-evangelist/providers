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
- description: Hosted remote MCP server (Streamable HTTP) for the aiedit.pictures picture editor. Tools list models and credit prices, list studio uploads, suggest areas to remove, remove objects (Balanced or Best),
  name: aiedit.pictures MCP Server
  slug: mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/aiedit-pictures/rate-limits/aiedit-pictures-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiedit-pictures-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aiedit-pictures/plans/aiedit-pictures-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiedit-pictures-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiedit-pictures/conventions/aiedit-pictures-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aiedit-pictures-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aiedit-pictures/authentication/aiedit-pictures-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiedit-pictures-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aiedit-pictures/scopes/aiedit-pictures-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aiedit-pictures-scopes.yml
- group: design
  href: https://artifacts.apis.io/aiedit-pictures/lifecycle/aiedit-pictures-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aiedit-pictures-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aiedit-pictures/errors/aiedit-pictures-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiedit-pictures-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/aiedit-pictures/llms/aiedit-pictures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiedit-pictures-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiedit-pictures/mcp/aiedit-pictures-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiedit-pictures-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aiedit-pictures/well-known/aiedit-pictures-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiedit-pictures-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiedit-pictures/hosts/aiedit-pictures-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiedit-pictures-hosts.yml
- group: build
  href: https://artifacts.apis.io/aiedit-pictures/integrations/aiedit-pictures-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aiedit-pictures-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aiedit-pictures/vendors/aiedit-pictures-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aiedit-pictures-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aiedit-pictures/security/aiedit-pictures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiedit-pictures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiedit.pictures
- group: docs
  title: ''
  type: Documentation
  url: https://aiedit.pictures/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://aiedit.pictures/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://aiedit.pictures/pricing
- group: company
  title: ''
  type: Blog
  url: https://aiedit.pictures/blog
- group: start
  title: ''
  type: Login
  url: https://aiedit.pictures/sign-in
- group: operate
  title: ''
  type: Support
  url: https://aiedit.pictures/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiedit.pictures/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiedit.pictures/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aiedit.pictures/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aiedit.pictures/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aiedit.pictures/mcp
  - status: 200
    url: https://aiedit.pictures
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'aiedit.pictures is an AI picture editor that removes people, objects and clutter from photos: brush over what should go or tap a suggestion, remove it, hold to compare and download at full size. Removals run Ideogram v3, one-tap fixes (declutter, reflections, red eye, brighter) run Flux Kontext Pro and suggestions use Gemini, all paid for with credits. The company runs a hosted remote MCP server (Streamable HTTP, OAuth 2.1 or API-key bearer) so assistants such as Claude, ChatGPT, Codex and Cursor can suggest, remove and fix pictures on a user account.'
image: https://aiedit.pictures/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at aiedit.pictures over streamable HTTP requiring OAuth; 9 tools listed.
  name: aiedit.pictures MCP server
  slug: pictures-aiedit-mcp
modified: '2026-12-24'
name: aiedit.pictures
nav: Providers
network: true
overview: 'aiedit.pictures is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Editing, Photo Editing, and Object Removal.


  aiedit.pictures'' developer surface includes authentication, documentation, pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: aiedit.pictures Plans Pricing
  plan_count: 9
  slug: aiedit-pictures-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: aiedit.pictures Rate Limits
  slug: aiedit-pictures-rate-limits
scopes:
- name: aiedit.pictures Scopes
  scope_count: 4
  slug: aiedit-pictures-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 17.9
      score: 30.7
      weight: 0.15
    base: 29.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: aiedit.pictures Authentication
  slug: aiedit-pictures-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: aiedit.pictures Domain Security
  slug: aiedit-pictures-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiedit-pictures
tags:
- Company
- Artificial Intelligence
- Image Editing
- Photo Editing
- Object Removal
- MCP
- Generative AI
website: https://aiedit.pictures
---
