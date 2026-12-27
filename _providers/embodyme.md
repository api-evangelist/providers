---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST + WebSocket API for driving real-time photorealistic AI avatars. Create meeting bots that join Google Meet or LiveKit rooms and stream a talking avatar rendered from an avatar_id, wiring audio in
  name: DigiSelf Realtime API
  slug: digiself-realtime-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/embodyme/plans/embodyme-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/embodyme-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://company.embodyme.com/press/
- group: company
  title: ''
  type: Website
  url: https://company.embodyme.com/
- group: start
  title: ''
  type: Portal
  url: https://digiself.tech/en/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/embodyme/digiself-realtime-api-sample
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/embodyme/digiself-realtime-api-sample/tree/main/quick-start-livekit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/embodyme
- group: start
  title: ''
  type: SignUp
  url: https://app.digiself.tech/subscribe-now
- group: start
  title: ''
  type: Login
  url: https://app.digiself.tech/login
- group: commercial
  title: ''
  type: Pricing
  url: https://digiself.tech/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://embodyme.com/privacy/
- group: auth
  href: https://artifacts.apis.io/embodyme/authentication/embodyme-authentication.yml
  title: ''
  type: Authentication
  url: authentication/embodyme-authentication.yml
- group: design
  href: https://artifacts.apis.io/embodyme/conventions/embodyme-conventions.yml
  title: ''
  type: Conventions
  url: conventions/embodyme-conventions.yml
- group: design
  href: https://artifacts.apis.io/embodyme/data-model/embodyme-data-model.yml
  title: ''
  type: DataModel
  url: data-model/embodyme-data-model.yml
- group: agent
  href: https://artifacts.apis.io/embodyme/mcp/embodyme-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/embodyme-mcp.yml
- group: agent
  href: https://artifacts.apis.io/embodyme/llms/embodyme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/embodyme-llms.txt
- group: agent
  href: https://artifacts.apis.io/embodyme/well-known/embodyme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/embodyme-well-known.yml
- group: auth
  href: https://artifacts.apis.io/embodyme/security/embodyme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embodyme-domain-security.yml
- group: other
  href: https://artifacts.apis.io/embodyme/privacy/embodyme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/embodyme-privacy-policy.yml
created: '2026-07-17'
description: EmbodyMe, Inc. is a Tokyo-based AI company building real-time neural rendering and 3D dense face-tracking technology for photorealistic digital humans. Its flagship developer product, DigiSelf, turns a single photo into a lifelike AI avatar that speaks from text or audio in dozens of languages, in both pre-recorded video and sub-second real-time interactive modes. The DigiSelf Realtime API (api.digiself.tech) and Stream API (WebSocket) let developers drive avatars into LiveKit rooms, Google Meet meeting bots, chatbots, live streaming, gaming, and advertising via an x-api-key protected REST + WebSocket surface. EmbodyMe also ships the xpression camera, xpression chat, and xpression avatar consumer apps and a cross-platform Real-time AI Video Generation SDK for iOS, Android, Windows, and Mac. Backed by Techstars, with recognition from NVIDIA, Microsoft, Product Hunt, and SIGGRAPH ASIA.
image: https://digiself.tech/assets/images/logo/logo_text.png
layout: provider
modified: '2026-10-06'
name: EmbodyMe
nav: Providers
network: true
overview: 'EmbodyMe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Avatars, Digital Humans, and Neural Rendering.


  EmbodyMe''s developer surface includes engineering blog, developer portal, documentation, getting-started guide, signup flow, pricing, authentication, and 12 more developer resources.'
plans:
- name: EmbodyMe Plans Pricing
  plan_count: 3
  slug: embodyme-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.39
      facet: regulatory
      mean: 17.9
      score: 8.6
      weight: 0.15
    base: 26.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.75
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 24.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/embodyme/embodyme-2026-07-25T213233.png
security:
- kind: authentication
  name: EmbodyMe Authentication
  slug: embodyme-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: EmbodyMe Domain Security
  slug: embodyme-domain-security
  summary_line: TLSv1.3 · DMARC
slug: embodyme
tags:
- Company
- Artificial Intelligence
- Avatars
- Digital Humans
- Neural Rendering
- Face Tracking
- Generative AI
- Video Generation
- Real-Time
- Streaming
- SDK
website: https://company.embodyme.com/
---
