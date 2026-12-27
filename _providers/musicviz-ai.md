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
- description: Remote Model Context Protocol server (Streamable HTTP, OAuth 2.1 with PKCE) that lets an AI assistant order AI album covers, lettered covers and release sets, check task status, list recent artwork an
  name: MusicViz.ai MCP Server
  slug: mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/musicviz-ai/plans/musicviz-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/musicviz-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/musicviz-ai/conventions/musicviz-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/musicviz-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/musicviz-ai/authentication/musicviz-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/musicviz-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/musicviz-ai/scopes/musicviz-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/musicviz-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/musicviz-ai/conformance/musicviz-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/musicviz-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/musicviz-ai/llms/musicviz-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musicviz-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/musicviz-ai/mcp/musicviz-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/musicviz-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/musicviz-ai/well-known/musicviz-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/musicviz-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/musicviz-ai/hosts/musicviz-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/musicviz-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/musicviz-ai/vendors/musicviz-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/musicviz-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/musicviz-ai/security/musicviz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musicviz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://musicviz.ai
- group: docs
  title: ''
  type: Documentation
  url: https://musicviz.ai/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://musicviz.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://musicviz.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://musicviz.ai/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://musicviz.ai/sign-up
- group: operate
  title: ''
  type: Support
  url: https://musicviz.ai/support
- group: operate
  title: ''
  type: FAQ
  url: https://musicviz.ai/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://musicviz.ai/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://musicviz.ai/mcp
  - status: 200
    url: https://musicviz.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'MusicViz.ai is a free in-browser music visualizer: a track is decoded, analysed and rendered into one of 12 reactive templates and exported as a 1080p MP4 without the audio ever leaving the device. Paid credits buy AI album artwork (covers, lettered covers, release sets with matching 16:9 and 9:16 backdrops, 3000 px upscales), which can also be ordered from AI assistants through a remote OAuth-protected MCP server at https://musicviz.ai/mcp. No REST API or API keys are offered.'
image: https://musicviz.ai/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at musicviz.ai over streamable HTTP requiring OAuth; 4 tools listed.
  name: MusicViz.ai MCP server
  slug: musicviz-ai-mcp-server
modified: '2026-12-24'
name: MusicViz.ai
nav: Providers
network: true
overview: 'MusicViz.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Audio Visualization, Video, and Generative AI.


  MusicViz.ai''s developer surface includes authentication, documentation, pricing, signup flow, support, FAQ, and 14 more developer resources.'
plans:
- name: MusicViz.ai Plans Pricing
  plan_count: 10
  slug: musicviz-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: MusicViz.ai Rate Limits
  slug: musicviz-ai-rate-limits
scopes:
- name: MusicViz.ai Scopes
  scope_count: 4
  slug: musicviz-ai-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 17.9
      score: 30.5
      weight: 0.15
    base: 27.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.03
  coverage:
    artifact_dirs: 14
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MusicViz.ai Authentication
  slug: musicviz-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MusicViz.ai Domain Security
  slug: musicviz-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: musicviz-ai
tags:
- Company
- Music
- Audio Visualization
- Video
- Generative AI
- Image Generation
- Album Art
- MCP
website: https://musicviz.ai
---
