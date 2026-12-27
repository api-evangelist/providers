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
- description: Hosted remote MCP server (Streamable HTTP) that lets an AI assistant write gazetteers, draw world, region, city and battle maps from a brief, re-render saved maps as 4K posters, make location or creat
  name: AIImagine MCP Server
  slug: aiimagine-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aiimagine-ai/plans/aiimagine-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiimagine-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiimagine-ai/conventions/aiimagine-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aiimagine-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aiimagine-ai/authentication/aiimagine-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiimagine-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aiimagine-ai/scopes/aiimagine-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aiimagine-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/aiimagine-ai/errors/aiimagine-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiimagine-ai-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/aiimagine-ai/llms/aiimagine-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiimagine-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiimagine-ai/well-known/aiimagine-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiimagine-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiimagine-ai/hosts/aiimagine-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiimagine-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/aiimagine-ai/integrations/aiimagine-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aiimagine-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aiimagine-ai/vendors/aiimagine-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aiimagine-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aiimagine-ai/security/aiimagine-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiimagine-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiimagine.ai
- group: docs
  title: ''
  type: Documentation
  url: https://aiimagine.ai/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://aiimagine.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://aiimagine.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://aiimagine.ai/support
- group: operate
  title: ''
  type: FAQ
  url: https://aiimagine.ai/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiimagine.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiimagine.ai/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aiimagine.ai/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aiimagine.ai/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aiimagine.ai/mcp
  - status: 200
    url: https://aiimagine.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: AIImagine (aiimagine.ai) is a fantasy map generator for game masters, writers and worldbuilders. It turns a one-sentence brief or an uploaded sketch into an illustrated world, region, city or DnD battle map in one of five styles, drawn without lettering so names, compass, scale bar and a measured grid are added on an editable label layer in the browser. It also renders 4K posters, location and creature cards and gazetteers of place names, priced in credits through monthly, yearly, per-seat and one-time plans. AI assistants reach it through a hosted MCP server at https://aiimagine.ai/mcp authorized with OAuth 2.1, or with personal API keys on paid plans.
image: https://aiimagine.ai/og.jpg
layout: provider
mcp_servers:
- description: Official hosted MCP server for AIImagine, the fantasy map generator. It lets an AI assistant write a gazetteer, draw world, region, city and battle maps from a brief, re-render a saved map as a 4K pos
  name: AIImagine MCP server
  slug: ai-aiimagine-mcp
modified: '2026-12-24'
name: AIImagine
nav: Providers
network: true
overview: 'AIImagine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fantasy Maps, Image Generation, Generative AI, and Tabletop Gaming.


  AIImagine''s developer surface includes authentication, documentation, pricing, engineering blog, support, FAQ, and 15 more developer resources.'
plans:
- name: AIImagine Plans Pricing
  plan_count: 14
  slug: aiimagine-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: AIImagine Rate Limits
  slug: aiimagine-ai-rate-limits
scopes:
- name: AIImagine Scopes
  scope_count: 4
  slug: aiimagine-ai-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 17.9
      score: 29.7
      weight: 0.15
    base: 23.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.07
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AIImagine Authentication
  slug: aiimagine-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AIImagine Domain Security
  slug: aiimagine-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiimagine-ai
tags:
- Company
- Fantasy Maps
- Image Generation
- Generative AI
- Tabletop Gaming
- Worldbuilding
- MCP
website: https://aiimagine.ai
---
