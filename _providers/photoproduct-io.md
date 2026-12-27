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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Photoproduct.io Agentic Access
  operation_count: 9
  slug: photoproduct-io-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- description: 'Remote Model Context Protocol server over streamable HTTP, the primary Photoproduct surface: tools to list models and prices, read the prompt guide, run generations and poll jobs, upload inputs, check'
  name: Photoproduct MCP Server
  slug: photoproduct-mcp-server
- baseURL: https://photoproduct.io
  baseurl_source: declared
  description: The Job API from Photoproduct.io, for job.
  name: Photoproduct.io Job API
  slug: photoproduct-io-job-api
- baseURL: https://photoproduct.io
  baseurl_source: declared
  description: The Mcp API from Photoproduct.io, for mcp.
  name: Photoproduct.io MCP API
  slug: photoproduct-io-mcp-api
- baseURL: https://photoproduct.io
  baseurl_source: declared
  description: The Register API from Photoproduct.io, for register.
  name: Photoproduct.io Register API
  slug: photoproduct-io-register-api
- baseURL: https://photoproduct.io
  baseurl_source: declared
  description: The Run API from Photoproduct.io, for run.
  name: Photoproduct.io Run API
  slug: photoproduct-io-run-api
- baseURL: https://photoproduct.io
  baseurl_source: declared
  description: The X402 API from Photoproduct.io, for x402.
  name: Photoproduct.io X402 API
  slug: photoproduct-io-x402-api
- baseURL: https://photoproduct.io
  baseurl_source: declared
  description: The Top Up API from Photoproduct.io, for top up.
  name: Photoproduct.io Top Up API
  slug: photoproduct-io-top-up-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/photoproduct-io/agentic-access/photoproduct-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/photoproduct-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/photoproduct-io/rate-limits/photoproduct-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/photoproduct-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/photoproduct-io/plans/photoproduct-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photoproduct-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/photoproduct-io/rules/photoproduct-io-rules.yml
  title: ''
  type: Spectral
  url: rules/photoproduct-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/photoproduct-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/photoproduct-io/conventions/photoproduct-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/photoproduct-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/photoproduct-io/conventions/photoproduct-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/photoproduct-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/photoproduct-io/scopes/photoproduct-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/photoproduct-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/photoproduct-io/errors/photoproduct-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/photoproduct-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/photoproduct-io/conformance/photoproduct-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/photoproduct-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/photoproduct-io/llms/photoproduct-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photoproduct-io-llms.txt
- group: other
  href: https://artifacts.apis.io/photoproduct-io/a2a/photoproduct-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/photoproduct-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/photoproduct-io/mcp/photoproduct-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/photoproduct-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/photoproduct-io/well-known/photoproduct-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/photoproduct-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/photoproduct-io/hosts/photoproduct-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/photoproduct-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/photoproduct-io/integrations/photoproduct-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/photoproduct-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/photoproduct-io/authentication/photoproduct-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photoproduct-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/photoproduct-io/security/photoproduct-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photoproduct-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photoproduct.io/
- group: docs
  title: ''
  type: Documentation
  url: https://photoproduct.io/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://photoproduct.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://photoproduct.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://photoproduct.io/blog/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://photoproduct.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photoproduct.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photoproduct.io/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://photoproduct.io/agents
- group: other
  title: ''
  type: DataResidency
  url: https://photoproduct.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://photoproduct.io/privacy
created: '2026-12-25'
description: Photoproduct.io is an AI image, video, speech and music generation service built to be driven by agents as well as people. It puts a large catalogue of third-party generation models (Veo, Kling, Seedance, FLUX, Nano Banana, ElevenLabs and others) behind a single run call, exposed primarily as a remote MCP server at photoproduct.io/mcp with OAuth sign-in, plus a REST twin described in OpenAPI. Runs are priced per call and billed in prepaid credits, with machine payments over MPP (Stripe, Tempo) and x402 (USDC on Base, DCR) so an agent can pay without an account, and the company publishes agent skills, an llms.txt and an A2A agent card.
image: https://photoproduct.io/og-image.jpg
layout: provider
mcp_servers:
- description: ''
  name: Photoproduct.io MCP Server
  slug: mcp
modified: '2026-12-25'
name: Photoproduct.io
nav: Providers
network: true
overview: 'Photoproduct.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Job API, MCP API, Register API, and 4 more. Tagged areas include Company, Artificial Intelligence, Image Generation, Video Generation, and Audio.


  The Photoproduct.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Photoproduct.io''s developer surface includes authentication, documentation, pricing, engineering blog, support, getting-started guide, and 23 more developer resources.'
plans:
- name: Photoproduct.io Plans Pricing
  plan_count: 3
  slug: photoproduct-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Photoproduct.io Rate Limits
  slug: photoproduct-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Photoproduct.io API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: photoproduct-io-rules
scopes:
- name: Photoproduct.io Scopes
  scope_count: 1
  slug: photoproduct-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 19.5
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.71
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 58.1
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Photoproduct.io Authentication
  slug: photoproduct-io-authentication
  summary_line: http/oauth2/payment · 3 schemes
- kind: domain-security
  name: Photoproduct.io Domain Security
  slug: photoproduct-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: photoproduct-io-buy-credits-and-top-up
  slug: photoproduct-io-buy-credits-and-top-up
  url: https://artifacts.apis.io/photoproduct-io/skills/photoproduct-io-buy-credits-and-top-up.md
- name: photoproduct-io-pay-per-call-x402
  slug: photoproduct-io-pay-per-call-x402
  url: https://artifacts.apis.io/photoproduct-io/skills/photoproduct-io-pay-per-call-x402.md
- name: photoproduct-io-run-generation-and-poll
  slug: photoproduct-io-run-generation-and-poll
  url: https://artifacts.apis.io/photoproduct-io/skills/photoproduct-io-run-generation-and-poll.md
slug: photoproduct-io
tags:
- Company
- Artificial Intelligence
- Image Generation
- Video Generation
- Audio
- Text-to-Speech
- MCP
- x402
- Agentic Payments
- Generative AI
website: https://photoproduct.io/
---
