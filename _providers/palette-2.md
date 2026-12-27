---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://palettetechnology.com/'', ''status'': 301, ''note'': ''declared website redirects to https://palettelabs.com/ — a different registrable domain (palettetechnology.com -> palettelabs.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated REST API for Palette's multimodal generation platform, accessed with API keys managed in the Studio profile. The base path /api/v1 is auth-gated (returns HTTP 401 without credentials). N
  name: Palette API
  slug: palette-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://palettetechnology.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://studio.palettetechnology.com/
- group: start
  title: ''
  type: SignUp
  url: https://studio.palettetechnology.com/
- group: auth
  title: ''
  type: Security
  url: https://palettetechnology.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://palettetechnology.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://palettetechnology.com/terms
- group: other
  title: ''
  type: ResponsibleAI
  url: https://palettetechnology.com/responsible-ai
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://palettetechnology.com/dpa
- group: other
  title: ''
  type: Subprocessors
  url: https://palettetechnology.com/subprocessors
- group: agent
  href: https://artifacts.apis.io/palette-2/llms/palette-2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palette-2-llms.txt
- group: auth
  href: https://artifacts.apis.io/palette-2/authentication/palette-2-authentication.yml
  title: ''
  type: Authentication
  url: authentication/palette-2-authentication.yml
- group: auth
  href: https://artifacts.apis.io/palette-2/security/palette-2-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/palette-2-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/palette-2/security/palette-2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palette-2-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/palette-2/terms/palette-2-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/palette-2-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/palette-2/privacy/palette-2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/palette-2-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/palette-2/eligibility/palette-2-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/palette-2-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/palette-2/ai-preferences/palette-2-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/palette-2-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/palette-2/data-license/palette-2-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/palette-2-data-license.yml
created: '2026-07-17'
description: Palette is AI-native media infrastructure and a multimodal creative platform from Y Combinator's Summer 2026 batch. It turns a single source of truth — a manual, brief, or document — into localized checklists, precise diagrams, images, music, and cinematic video tailored to every audience. Palette routes requests across leading generative models (ByteDance Seedance, Google Veo, Kling) inside a unified storyboard-to-final creative workflow, and exposes an authenticated developer API at studio.palettetechnology.com for programmatic generation and editing of multimedia content at scale.
image: https://palettetechnology.com/media/hero-ink-poster.jpg
layout: provider
modified: '2026-07-20'
name: Palette 2
nav: Providers
network: true
overview: 'Palette 2 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Video Generation, and Media.


  Palette 2''s developer surface includes signup flow, authentication, and 16 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 17.9
      score: 27.9
      weight: 0.15
    base: 21.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/palette-2/palette-2-2026-08-07T191320.png
security:
- kind: authentication
  name: Palette 2 Authentication
  slug: palette-2-authentication
  summary_line: apiKey/openIdConnect · 2 schemes
- kind: domain-security
  name: Palette 2 Domain Security
  slug: palette-2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Palette 2 Vulnerability Disclosure
  slug: palette-2-vulnerability-disclosure
  summary_line: contact published
slug: palette-2
tags:
- Company
- Artificial Intelligence
- Generative AI
- Video Generation
- Media
- Content Generation
- Multi-Modal
- Creative Tools
website: https://palettetechnology.com/
---
