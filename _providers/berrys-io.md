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
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for the Berrys Canvas Playground. Agents list and read projects and canvas nodes, discover models and built-in skills, prepare and quote briefs, generate images, vide
  name: Berrys AI MCP Server
  slug: berrys-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/berrys-io/rate-limits/berrys-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/berrys-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/berrys-io/plans/berrys-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/berrys-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/berrys-io/conventions/berrys-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/berrys-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/berrys-io/conventions/berrys-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/berrys-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/berrys-io/authentication/berrys-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/berrys-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/berrys-io/scopes/berrys-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/berrys-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/berrys-io/llms/berrys-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/berrys-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/berrys-io/well-known/berrys-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/berrys-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/berrys-io/hosts/berrys-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/berrys-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/berrys-io/integrations/berrys-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/berrys-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/berrys-io/vendors/berrys-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/berrys-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/berrys-io/security/berrys-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/berrys-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://berrys.io/
- group: docs
  title: ''
  type: Documentation
  url: https://app.notion.com/p/Berrys-User-Guide-40876ddf16248102b16ef3ecf2a8f018
- group: company
  title: ''
  type: Blog
  url: https://berrys.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://berrys.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.berrys.io/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://app.berrys.io/auth/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://berrys.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://berrys.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/berrys-io/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/berrys.ai/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@berrys.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://berrys.io/privacy-policy
created: '2026-12-24'
description: 'Berrys AI (Berrys AI Labs Pte Ltd, Singapore) is a workflow-native creative platform for brands and e-commerce sellers: an editable node canvas (the Playground) that encodes brand rules as Brand Memory and generates on-brand product images, campaign visuals, UGC-style ads, short videos and audio, plus scheduling and analytics for TikTok, TikTok Shop, Instagram and Shopee. Developers and AI agents reach it through a remote Model Context Protocol server secured with OAuth 2.0.'
image: https://berrys.io/media/433094454b0ed9668148.png
layout: provider
mcp_servers:
- description: Create product images, campaign visuals and short videos on your Berrys Playground canvas.
  name: Berrys AI MCP Server (Berrys Canvas Playground MCP)
  slug: berrys-playground-canvas
modified: '2026-12-24'
name: Berrys AI
nav: Providers
network: true
overview: 'Berrys AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Generative AI, Image Generation, Video Generation, and E-Commerce.


  Berrys AI''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Berrys AI Plans Pricing
  plan_count: 5
  slug: berrys-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: Berrys AI Rate Limits
  slug: berrys-io-rate-limits
scopes:
- name: Berrys AI Scopes
  scope_count: 4
  slug: berrys-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 17.9
      score: 26.2
      weight: 0.15
    base: 31.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.78
  coverage:
    artifact_dirs: 13
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Berrys AI Authentication
  slug: berrys-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Berrys AI Domain Security
  slug: berrys-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: berrys-io
tags:
- Artificial Intelligence
- Generative AI
- Image Generation
- Video Generation
- E-Commerce
- Marketing
- Creative Automation
- MCP
- Brand Management
website: https://berrys.io/
---
