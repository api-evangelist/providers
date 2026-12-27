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
- group: company
  title: ''
  type: Blog
  url: https://trymira.com/blog/
- group: auth
  href: https://artifacts.apis.io/mira/security/mira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mira-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trymira.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://trymira.com/pages/store
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trymira.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trymira.com/pages/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/f6M4ySYRgW
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/miraglasses
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mira-glasses
- group: commercial
  href: https://artifacts.apis.io/mira/terms/mira-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mira-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mira/privacy/mira-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mira-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mira/eligibility/mira-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mira-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mira/ai-preferences/mira-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mira-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mira/data-license/mira-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mira-data-license.yml
created: '2026-07-17'
description: Mira is a San Francisco-based consumer hardware startup building AI-powered smart glasses positioned as an always-on "second brain." Founded in 2024 by Harvard builders AnhPhu Nguyen and Caine Ardayfio (rebranded from Halo), the camera-free glasses pair a dual-waveguide display, microphone, and iOS companion app to deliver live transcription, real-time translation across 60+ languages, hands-free AI assistance, and searchable memory of everyday conversations. Mira raised a $6.6M seed round led by General Catalyst and began shipping its first devices in January 2026. It is a privacy-first consumer wearable with an iOS companion app and does not currently expose a public developer API, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mira.png
layout: provider
modified: '2026-10-06'
name: Mira
nav: Providers
network: true
overview: 'Mira is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Glasses, Wearables, Artificial Intelligence, and Consumer Hardware.


  Mira''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mira/mira-2026-08-07T183707.png
security:
- kind: domain-security
  name: Mira Domain Security
  slug: mira-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mira
tags:
- Company
- Smart Glasses
- Wearables
- Artificial Intelligence
- Consumer Hardware
- Augmented Reality
- Transcription
- Translation
- Voice Assistant
website: https://trymira.com/
---
