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
  href: https://artifacts.apis.io/pb-health/security/pb-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pb-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pbhealth.com/
- group: company
  title: ''
  type: About
  url: https://www.pbhealth.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.pbhealth.com/blogs
- group: start
  title: ''
  type: Login
  url: https://www.pbhealth.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.pbhealth.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pbhealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pbhealth.com/terms
- group: commercial
  href: https://artifacts.apis.io/pb-health/terms/pb-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pb-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pb-health/privacy/pb-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pb-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pb-health/eligibility/pb-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pb-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pb-health/ai-preferences/pb-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pb-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pb-health/data-license/pb-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pb-health-data-license.yml
created: '2026-07-17'
description: PB Health (PB Healthcare Service Pvt Ltd) is an India-based consumer healthcare network offering end-to-end care through a single app - online doctor consultations, hospital visits and admissions, lab tests and radiology scans, medicine ordering, diabetes and obesity management, preventive health packages, and structured home care and recovery. The platform spans top specialities including cardiology, gastroenterology, orthopaedics, pulmonology, internal medicine, gynaecology, ENT, paediatrics, and minimal-access and bariatric surgery, and helps families coordinate their complete health and insurance journey. PB Health is a consumer mobile application (iOS and Android) and website; it does not publish a public developer API, developer portal, or API documentation.
image: https://www.pbhealth.com/icon.png
layout: provider
modified: '2026-07-20'
name: PB Health
nav: Providers
network: true
overview: 'PB Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health, Telehealth, and Home Care.


  PB Health''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pb-health/pb-health-2026-08-07T191712.png
security:
- kind: domain-security
  name: PB Health Domain Security
  slug: pb-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pb-health
tags:
- Company
- Healthcare
- Health
- Telehealth
- Home Care
- Diagnostics
- Hospitals
- Consumer Health
- Insurance
- India
website: https://www.pbhealth.com/
---
