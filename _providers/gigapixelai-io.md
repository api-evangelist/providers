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
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets an AI assistant upscale photos on the signed-in user''s GigapixelAI.io account: quote the credit price of an upscale, list photos upload'
  name: GigapixelAI.io MCP Server
  slug: gigapixelai-io-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/gigapixelai-io/rate-limits/gigapixelai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gigapixelai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gigapixelai-io/plans/gigapixelai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gigapixelai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gigapixelai-io/conventions/gigapixelai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gigapixelai-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gigapixelai-io/authentication/gigapixelai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gigapixelai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gigapixelai-io/scopes/gigapixelai-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gigapixelai-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/gigapixelai-io/lifecycle/gigapixelai-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gigapixelai-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gigapixelai-io/conformance/gigapixelai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gigapixelai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gigapixelai-io/llms/gigapixelai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gigapixelai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/gigapixelai-io/well-known/gigapixelai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gigapixelai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gigapixelai-io/hosts/gigapixelai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gigapixelai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gigapixelai-io/integrations/gigapixelai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gigapixelai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gigapixelai-io/vendors/gigapixelai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gigapixelai-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gigapixelai-io/security/gigapixelai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigapixelai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gigapixelai.io
- group: docs
  title: ''
  type: Documentation
  url: https://gigapixelai.io/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://gigapixelai.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://gigapixelai.io/sign-up
- group: operate
  title: ''
  type: Support
  url: https://gigapixelai.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gigapixelai.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gigapixelai.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gigapixelai.io/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://gigapixelai.io/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://gigapixelai.io/mcp
  - status: 200
    url: https://gigapixelai.io
  reason: partner-login
  state: gated
created: '2026-12-24'
description: GigapixelAI.io is an independent online AI photo upscaler that enlarges JPG, PNG or WebP photos to megapixel targets (24, 48, 96 or 168 MP, at 2x, 4x or 6x) using Topaz Labs' Standard V2 model through licensed API providers, showing the exact output size and credit price before each upscale and delivering watermark-free results. Beyond the browser studio it runs a remote Model Context Protocol server at https://gigapixelai.io/mcp, secured with OAuth 2.1 and PKCE, that lets assistants such as Claude, ChatGPT and Cursor quote prices, list the user's uploads, start single or batch upscales, poll jobs and check credit balances on the user's own account. It is not affiliated with Topaz Labs.
image: https://gigapixelai.io/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at gigapixelai.io over streamable HTTP requiring OAuth; 6 tools listed.
  name: GigapixelAI.io MCP Server
  slug: io-gigapixelai-mcp
modified: '2026-12-24'
name: GigapixelAI.io
nav: Providers
network: true
overview: 'GigapixelAI.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Image Processing, Image Upscaling, Artificial Intelligence, and MCP.


  GigapixelAI.io''s developer surface includes authentication, documentation, pricing, signup flow, support, and 17 more developer resources.'
plans:
- name: GigapixelAI.io Plans Pricing
  plan_count: 11
  slug: gigapixelai-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: GigapixelAI.io Rate Limits
  slug: gigapixelai-io-rate-limits
scopes:
- name: GigapixelAI.io Scopes
  scope_count: 4
  slug: gigapixelai-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    base: 29.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.28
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GigapixelAI.io Authentication
  slug: gigapixelai-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GigapixelAI.io Domain Security
  slug: gigapixelai-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gigapixelai-io
tags:
- Company
- Image Processing
- Image Upscaling
- Artificial Intelligence
- MCP
- Photography
- OAuth
website: https://gigapixelai.io
---
