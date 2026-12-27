---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Troquel AI's MCP server offering image, video, voice generation tools.
  name: Troquel AI API
  slug: troquel-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/troquel-ai/plans/troquel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/troquel-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/troquel-ai/llms/troquel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/troquel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/troquel-ai/well-known/troquel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/troquel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/troquel-ai/hosts/troquel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/troquel-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/troquel-ai/vendors/troquel-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/troquel-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://troquel.ai/press
- group: start
  title: ''
  type: Login
  url: https://troquel.ai/login
- group: auth
  href: https://artifacts.apis.io/troquel-ai/security/troquel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/troquel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://troquel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://troquel.ai/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://troquel.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://troquel.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://troquel.ai/precios
- group: commercial
  title: ''
  type: TermsOfService
  url: https://troquel.ai/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://troquel.ai/privacidad
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://troquel.ai/api/mcp
  - status: 200
    url: https://troquel.ai/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Troquel AI is an AI creative platform for ecommerce based in Córdoba, Argentina. It offers a unified suite of 118 image, video, voice, dubbing, 4K upscaling and lip‑sync models, accessible via an MCP server with OAuth 2.1 PKCE or API‑key authentication. Users can generate product images, video ads, audio, and social media content through tools like K‑Chin Studio, Ads Studio, and Meta Ad Library research, with transparent pricing per credit.
image: https://troquel.ai/og/en/pages/home
layout: provider
modified: '2026-11-27'
name: Troquel AI
nav: Providers
network: true
overview: 'Troquel AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, E-Commerce, Creative Platform, Image Generation, and Video Generation.


  Troquel AI''s developer surface includes documentation, API reference, getting-started guide, pricing, and 11 more developer resources.'
plans:
- name: Troquel AI Plans Pricing
  plan_count: 4
  slug: troquel-ai-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 24.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 24.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Troquel AI Domain Security
  slug: troquel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: troquel-ai
tags:
- Artificial Intelligence
- E-Commerce
- Creative Platform
- Image Generation
- Video Generation
website: https://troquel.ai/
---
