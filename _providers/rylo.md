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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/rylo/security/rylo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rylo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rylo.com
- group: operate
  title: ''
  type: Support
  url: https://help.rylo.com/en/
- group: company
  title: ''
  type: Blog
  url: https://rylo.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rylo.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rylo.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://rylostatus.com/
- group: commercial
  href: https://artifacts.apis.io/rylo/terms/rylo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rylo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rylo/privacy/rylo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rylo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rylo/eligibility/rylo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rylo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rylo/ai-preferences/rylo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rylo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rylo/data-license/rylo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rylo-data-license.yml
created: '2026-07-17'
description: Rylo (Nagish Inc. d/b/a Rylo) is a New York-based accessibility technology company building free communication tools for people who are Deaf, hard of hearing, or have a speech disability. Its consumer mobile app provides FCC-certified real-time phone-call captioning, in-person Live Transcribe, and Sign features, with automatic language detection across 50+ languages. Rylo raised $85M and is backed by Accel and General Catalyst. The company operates a consumer application only and does not currently publish a public developer API, SDK, or webhook surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rylo.png
layout: provider
modified: '2026-07-21'
name: Rylo
nav: Providers
network: true
overview: 'Rylo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Accessibility, Captioning, and Transcription.


  Rylo''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rylo/rylo-2026-09-02T154224.png
security:
- kind: domain-security
  name: Rylo Domain Security
  slug: rylo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rylo
tags:
- Company
- Consumer
- Accessibility
- Captioning
- Transcription
- Communications
- Deaf and Hard of Hearing
- Mobile App
website: https://www.rylo.com
---
