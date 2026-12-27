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
  band: agent-aware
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Streamable HTTP Model Context Protocol server that lets AI assistants (Claude, ChatGPT, Codex, Cursor, VS Code) import and upload videos, find and render clips, add captions, translate and dub,
  name: Nitro Clips MCP Server
  slug: nitroclips-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/nitroclips-io/rate-limits/nitroclips-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nitroclips-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nitroclips-io/plans/nitroclips-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nitroclips-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nitroclips-io/conventions/nitroclips-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nitroclips-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nitroclips-io/authentication/nitroclips-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nitroclips-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nitroclips-io/scopes/nitroclips-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nitroclips-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/nitroclips-io/conformance/nitroclips-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nitroclips-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nitroclips-io/llms/nitroclips-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nitroclips-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nitroclips-io/mcp/nitroclips-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nitroclips-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nitroclips-io/mcp/nitroclips-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nitroclips-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nitroclips-io/well-known/nitroclips-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nitroclips-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nitroclips-io/hosts/nitroclips-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nitroclips-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nitroclips-io/integrations/nitroclips-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nitroclips-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nitroclips-io/vendors/nitroclips-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nitroclips-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nitroclips-io/security/nitroclips-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nitroclips-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nitroclips.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nitroclips.io/mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://nitroclips.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.nitroclips.io/sign-in
- group: start
  title: ''
  type: Login
  url: https://app.nitroclips.io/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nitroclips
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nitroclips.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nitroclips.io/privacy/
- group: other
  title: ''
  type: X
  url: https://x.com/NitroClipsAi
- group: company
  title: ''
  type: About
  url: https://nitroclips.io/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nitroclips.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://nitroclips.io/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://nitroclips.io/mcp
  - status: 401
    url: https://dev.nitroclips.io/api/mcp
  - status: 200
    url: https://nitroclips.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Nitro Clips is an independent AI video clipping and generation platform for creators. It turns long recordings (podcasts, livestreams, gameplay, vlogs) into captioned vertical shorts, and adds AI video, image, voice and music generation, dubbing, silence and caption removal and background removal. It exposes its product to AI assistants through a hosted, OAuth-protected remote MCP server at mcp.nitroclips.io, available on every plan. It is unrelated to Discord Nitro or Nitro PDF.
image: https://nitroclips.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nitroclips.io over streamable HTTP requiring OAuth; 44 tools listed.
  name: Nitro Clips MCP Server
  slug: io-nitroclips-nitroclips
modified: '2026-12-25'
name: Nitro Clips
nav: Providers
network: true
overview: 'Nitro Clips is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, AI Video Generation, Video Editing, and Captions.


  Nitro Clips'' developer surface includes authentication, documentation, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Nitro Clips Plans Pricing
  plan_count: 4
  slug: nitroclips-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Nitro Clips Rate Limits
  slug: nitroclips-io-rate-limits
scopes:
- name: Nitro Clips Scopes
  scope_count: 3
  slug: nitroclips-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    base: 29.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.71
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
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 23.8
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
  name: Nitro Clips Authentication
  slug: nitroclips-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nitro Clips Domain Security
  slug: nitroclips-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nitroclips-io
tags:
- Company
- Video
- AI Video Generation
- Video Editing
- Captions
- Dubbing
- MCP
- Creators
- Generative AI
website: https://nitroclips.io/
---
