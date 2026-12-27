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
- group: other
  title: Google
  type: ParentCompany
  url: https://apis.io/providers/google/
- group: company
  title: ''
  type: Website
  url: https://photomath.com
- group: company
  title: ''
  type: About
  url: https://photomath.com/about/
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/photomath
- group: company
  title: ''
  type: Blog
  url: https://photomath.com/articles/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photomath.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photomath.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://photomath.com/install/
- group: auth
  href: https://artifacts.apis.io/photomath/security/photomath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photomath-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/photomath/terms/photomath-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/photomath-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/photomath/privacy/photomath-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/photomath-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/photomath/eligibility/photomath-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/photomath-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/photomath/ai-preferences/photomath-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/photomath-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/photomath/data-license/photomath-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/photomath-data-license.yml
created: '2026-07-17'
description: Photomath is a mobile math-learning application that lets students scan a printed or handwritten math problem with their phone camera and returns step-by-step explanations, custom visual aids, and animated solving methods across topics from elementary arithmetic through calculus. Originally built by Croatian computer-vision company Microblink and later spun out as an independent education company backed by Menlo Ventures and Goldman Sachs, Photomath was acquired by Google in 2023 and now operates within Google (support is handled through Google's Help Center). It is a consumer subscription product distributed via the Apple App Store and Google Play; it does not publish an official public developer API, SDK, or developer portal. The company previously stated it would not release a public Photomath SDK. This API Evangelist profile was surfaced as a Menlo Ventures portfolio company and enriched to capture the company's public web and domain-security surface; no first-party API
  surface exists to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/photomath.png
layout: provider
modified: '2026-07-20'
name: Photomath
nav: Providers
network: true
overview: 'Photomath is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Mathematics, and Learning.


  Photomath''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 18.4
      score: 11.0
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/photomath/photomath-2026-09-02T151154.png
security:
- kind: domain-security
  name: Photomath Domain Security
  slug: photomath-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: photomath
tags:
- Company
- Education
- EdTech
- Mathematics
- Learning
- Computer Vision
- Mobile App
- Consumer
- Google
website: https://photomath.com
---
