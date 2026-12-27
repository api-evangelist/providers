---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/easel/security/easel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easelapps.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easelapps.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easelapps.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@easelapps.ai
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/easel-ai/id6448734086
- group: company
  title: ''
  type: Twitter
  url: https://x.com/easelai_app
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/easelai_app/
- group: agent
  href: https://artifacts.apis.io/easel/well-known/easel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easel-well-known.yml
- group: agent
  href: https://artifacts.apis.io/easel/llms/easel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easel-llms.txt
- group: commercial
  href: https://artifacts.apis.io/easel/terms/easel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/easel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/easel/privacy/easel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/easel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/easel/eligibility/easel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/easel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/easel/ai-preferences/easel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/easel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/easel/data-license/easel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/easel-data-license.yml
created: '2026-07-17'
description: Easel AI is a Los Angeles based generative AI company building a consumer app and a partner-facing image generation platform. Its models turn a single selfie into photorealistic single and multiplayer avatars without any per-user AI training, and the same technology is packaged for commercial use as Fashion Photoshoot (AI models of any race or body type wearing any outfit), Fashion Try-On (shoppers upload a picture and see themselves in an outfit instantly), Ad Creator (personalized ad creative from one selfie plus a context image), and Product Photoshoot (products placed in any scenario). Easel ships a consumer iOS app and markets a Try-On API and ad-generation API to fashion brands, ad platforms, messaging apps, dating and social apps, and talent agencies monetizing digital IP. As of this pass the API surface is partner-gated and contact-sales only - there is no public developer portal, documentation, API reference, machine-readable specification, or self-serve signup published
  on the website. Easel appears on the a16z investment list.
image: https://easelapps.ai/easel.svg
layout: provider
modified: '2026-07-20'
name: Easel AI
nav: Providers
network: true
overview: 'Easel AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Avatars.


  Easel AI''s developer surface includes support and 14 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 17.9
      score: 2.1
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/easel/easel-2026-07-25T212706.png
security:
- kind: domain-security
  name: Easel AI Domain Security
  slug: easel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: easel
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Avatars
- Fashion
- Virtual Try-On
- Advertising
- Computer Vision
- Consumer Applications
website: https://easelapps.ai/
---
