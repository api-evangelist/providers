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
  href: https://artifacts.apis.io/prenuvo/security/prenuvo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prenuvo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prenuvo.com
- group: company
  title: ''
  type: Blog
  url: https://prenuvo.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://prenuvo.com/what-we-offer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prenuvo.com/terms-and-privacy?section=terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prenuvo.com/terms-and-privacy?section=privacy-notice
- group: start
  title: ''
  type: Login
  url: https://prenuvo.com/login
- group: start
  title: ''
  type: SignUp
  url: https://prenuvo.com/book
- group: operate
  title: ''
  type: Support
  url: https://prenuvo.com/contact
- group: commercial
  href: https://artifacts.apis.io/prenuvo/terms/prenuvo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prenuvo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prenuvo/eligibility/prenuvo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prenuvo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prenuvo/ai-preferences/prenuvo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prenuvo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prenuvo/data-license/prenuvo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prenuvo-data-license.yml
created: '2026-07-17'
description: Prenuvo operates a preventive healthcare screening service built around whole-body MRI imaging paired with blood biomarker panels and personalized results reviews. A single scan captures on the order of a billion data points while screening for hundreds of conditions across major organ systems, without radiation or contrast agents, and completes in under an hour. Blood panels measure 80+ biomarkers tied to inflammation, hormone levels, and metabolic health, with optional advanced imaging for brain, heart, and body composition. Prenuvo runs clinics across the US, Canada, Australia, and the UK, and works with research institutions including Mount Sinai, UCLA, Johns Hopkins, Stanford, and Penn. Prenuvo does not currently publish a public developer API, developer portal, or SDKs; this profile captures its public identity and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prenuvo.png
layout: provider
modified: '2026-07-20'
name: Prenuvo
nav: Providers
network: true
overview: 'Prenuvo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Medical Imaging, and MRI.


  Prenuvo''s developer surface includes engineering blog, pricing, signup flow, support, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prenuvo/prenuvo-2026-09-02T151936.png
security:
- kind: domain-security
  name: Prenuvo Domain Security
  slug: prenuvo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prenuvo
tags:
- Company
- Health
- Healthcare
- Medical Imaging
- MRI
- Preventive Health
- Diagnostics
- Biomarkers
- Wellness
website: https://prenuvo.com
---
