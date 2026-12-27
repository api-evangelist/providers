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
  href: https://artifacts.apis.io/mozartai/security/mozartai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mozartai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://mozartai.com/blog/
- group: company
  title: ''
  type: Website
  url: https://mozartai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://mozartai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mozartai.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://mozartai.app/
- group: commercial
  href: https://artifacts.apis.io/mozartai/terms/mozartai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mozartai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mozartai/eligibility/mozartai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mozartai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mozartai/ai-preferences/mozartai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mozartai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mozartai/data-license/mozartai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mozartai-data-license.yml
created: '2026-07-17'
description: Mozart AI is a generative audio workstation and AI music-creation platform (mozartai.com) that lets musicians compose, produce, and distribute songs using AI-assisted and agentic tools. Rather than generating finished tracks from a single prompt, it operates as a full digital audio workstation built around context-aware stem generation, real-time MIDI suggestions, synth and effects generation, and automated production tasks such as quantization and time-stretching, letting users work at the level of stems, instruments, or individual notes. Founded in 2025 and based in London, the company raised a $6M seed round led by Balderton Capital in February 2026 and reports more than 100,000 artists and over 1 million songs created. The product is delivered as a consumer web and mobile app (built on the ElevenLabs Eleven Music API) and does not currently publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mozartai.png
layout: provider
modified: '2026-10-06'
name: Mozart AI
nav: Providers
network: true
overview: 'Mozart AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Artificial Intelligence, Generative Audio, and Music Production.


  Mozart AI''s developer surface includes engineering blog, pricing, signup flow, and 7 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mozartai/mozartai-2026-08-07T184419.png
security:
- kind: domain-security
  name: Mozart AI Domain Security
  slug: mozartai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mozartai
tags:
- Company
- Music
- Artificial Intelligence
- Generative Audio
- Music Production
- Digital Audio Workstation
- Consumer App
- Media and Entertainment
website: https://mozartai.com/
---
