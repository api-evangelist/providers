---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API to list models and launch/track image and video generations. Endpoints: GET /api/models (unauthenticated catalog & pricing), POST /api/generate, GET /api/generate/status. Uses imk_ bearer-key'
  name: Imaginode REST API
  slug: imaginode-rest-api
- description: 'Hosted MCP server (Streamable HTTP transport) exposing four tools: list_models, generate_image, generate_video, get_generation_status. Authenticated via Authorization: Bearer imk_ header.'
  name: Imaginode MCP Server
  slug: imaginode-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://imaginode.ai
- group: auth
  href: https://artifacts.apis.io/imaginode/security/imaginode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imaginode-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/imaginode/llms/imaginode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imaginode-llms.txt
- group: agent
  href: https://artifacts.apis.io/imaginode/mcp/imaginode-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imaginode-mcp.yml
- group: auth
  href: https://artifacts.apis.io/imaginode/authentication/imaginode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imaginode-authentication.yml
- group: design
  href: https://artifacts.apis.io/imaginode/conventions/imaginode-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imaginode-conventions.yml
- group: design
  href: https://artifacts.apis.io/imaginode/errors/imaginode-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/imaginode-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/imaginode/plans/imaginode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imaginode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imaginode/rate-limits/imaginode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imaginode-rate-limits.yml
- group: docs
  title: ''
  type: Documentation
  url: https://imaginode.ai/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://imaginode.ai/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://imaginode.ai/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imaginode.ai/en/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imaginode.ai/en/legal/terms
- group: start
  title: ''
  type: Login
  url: https://imaginode.ai/en/login
- group: commercial
  href: https://artifacts.apis.io/imaginode/terms/imaginode-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imaginode-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imaginode/privacy/imaginode-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imaginode-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imaginode/eligibility/imaginode-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imaginode-eligibility.yml
created: '2026-09-03'
description: Browser-based AI creation studio with a node canvas for generating images, videos, voice-overs and LLM outputs. Provides a REST API, a hosted MCP server, and an llms.txt for programmatic and agent-based generation using a shared credit balance.
image: https://imaginode.ai/icons-512.png
layout: provider
mcp_servers:
- description: ''
  name: Imaginode MCP Server
  slug: mcp
modified: '2026-09-03'
name: Imaginode
nav: Providers
network: true
overview: 'Imaginode is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Text-to-Speech, and MCP.


  Imaginode''s developer surface includes authentication, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Imaginode Plans Pricing
  plan_count: 3
  slug: imaginode-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Imaginode Rate Limits
  slug: imaginode-rate-limits
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 30.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.73
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.3
    operational_transparency: 19.0
  previous_composite: 29.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imaginode/imaginode-2026-10-11T105645.png
security:
- kind: authentication
  name: Imaginode Authentication
  slug: imaginode-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Imaginode Domain Security
  slug: imaginode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imaginode
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Text-to-Speech
- MCP
- Generative AI
- LLM
- Creative Tools
website: https://imaginode.ai
---
