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
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets AI assistants put a photo uploaded in the ChangeBackground.org studio into a library or described scene, list scenes, engines, uploads '
  name: ChangeBackground.org MCP Server
  slug: changebackground-org-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/changebackground-org/rate-limits/changebackground-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/changebackground-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/changebackground-org/plans/changebackground-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/changebackground-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/changebackground-org/conventions/changebackground-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/changebackground-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/changebackground-org/authentication/changebackground-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/changebackground-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/changebackground-org/scopes/changebackground-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/changebackground-org-scopes.yml
- group: design
  href: https://artifacts.apis.io/changebackground-org/errors/changebackground-org-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/changebackground-org-error-codes.yml
- group: design
  href: https://artifacts.apis.io/changebackground-org/conformance/changebackground-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/changebackground-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/changebackground-org/llms/changebackground-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/changebackground-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/changebackground-org/mcp/changebackground-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/changebackground-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/changebackground-org/well-known/changebackground-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/changebackground-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/changebackground-org/hosts/changebackground-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/changebackground-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/changebackground-org/vendors/changebackground-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/changebackground-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/changebackground-org/security/changebackground-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/changebackground-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://changebackground.org
- group: docs
  title: ''
  type: Documentation
  url: https://changebackground.org/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://changebackground.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://changebackground.org/sign-up?callbackUrl=%2F%23editor
- group: start
  title: ''
  type: Login
  url: https://changebackground.org/sign-in?callbackUrl=%2F%23editor
- group: operate
  title: ''
  type: Support
  url: https://changebackground.org/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://changebackground.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://changebackground.org/privacy-policy
- group: other
  title: ''
  type: AITransparency
  url: https://changebackground.org/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://changebackground.org/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://changebackground.org/support
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://changebackground.org/mcp
  - status: 200
    url: https://changebackground.org
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'ChangeBackground.org is an AI background changer for photos you own: it puts the subject of an uploaded photo (a product, pet, person, car or dish) into a new AI-generated scene from a scene library or a one-line description, light-matched, with a Locked mode that composites the original subject pixels back. Beyond the web studio it runs a remote MCP server over Streamable HTTP so Claude, ChatGPT, Codex, Cursor and similar assistants can list scenes and uploads, start background changes and fetch results, authenticated by OAuth 2.0 with PKCE or a bearer API key, billed in the same credits as the website.'
image: https://changebackground.org/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at changebackground.org over streamable HTTP requiring OAuth; 7 tools listed.
  name: ChangeBackground.org MCP Server
  slug: changebackground-org-mcp-server
modified: '2026-12-24'
name: ChangeBackground.org
nav: Providers
network: true
overview: 'ChangeBackground.org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Editing, Background Removal, Photo Editing, and Generative AI.


  ChangeBackground.org''s developer surface includes authentication, documentation, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: ChangeBackground.org Plans Pricing
  plan_count: 7
  slug: changebackground-org-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: ChangeBackground.org Rate Limits
  slug: changebackground-org-rate-limits
scopes:
- name: ChangeBackground.org Scopes
  scope_count: 4
  slug: changebackground-org-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    base: 29.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ChangeBackground.org Authentication
  slug: changebackground-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ChangeBackground.org Domain Security
  slug: changebackground-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: changebackground-org
tags:
- Artificial Intelligence
- Image Editing
- Background Removal
- Photo Editing
- Generative AI
- MCP
- Product Photography
website: https://changebackground.org
---
