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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/air-doctor/security/air-doctor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/air-doctor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.air-dr.com/
- group: company
  title: ''
  type: About
  url: https://air-dr.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://air-dr.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://air-dr.com/user-faq/
- group: start
  title: ''
  type: SignUp
  url: https://www.air-dr.com/webapp/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://air-dr.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://air-dr.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/air-doctor/terms/air-doctor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/air-doctor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/air-doctor/privacy/air-doctor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/air-doctor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/air-doctor/eligibility/air-doctor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/air-doctor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/air-doctor/ai-preferences/air-doctor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/air-doctor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/air-doctor/data-license/air-doctor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/air-doctor-data-license.yml
created: '2026-07-17'
description: Air Doctor is a digital health platform that connects travelers and people living abroad with a global network of vetted private doctors and specialists, offering in-person clinic visits, home visits, and telemedicine appointments in multiple languages across more than 75 countries. Users search for and book local doctors through the Air Doctor mobile app and web app, and the company operates a large B2B business embedding its provider network into travel insurance, assistance, and health-plan partners (including brands such as Allianz Global Assistance, ERGO, World Nomads, and Charles Taylor). Air Doctor is backed by Lightspeed Venture Partners. This API Evangelist profile tracks the company's public developer, partner, and web surface; Air Doctor does not publish a public API or developer portal at this time, so this profile is maintained as an identity and web-property record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/air-doctor.png
layout: provider
modified: '2026-07-17'
name: Air Doctor
nav: Providers
network: true
overview: 'Air Doctor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Telehealth, Healthcare, and Travel.


  Air Doctor''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.82
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.8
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
screenshot: https://apis.io/screenshots/air-doctor/air-doctor-2026-07-25T195401.png
security:
- kind: domain-security
  name: Air Doctor Domain Security
  slug: air-doctor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: air-doctor
tags:
- Company
- Digital Health
- Telehealth
- Healthcare
- Travel
- Travel Insurance
- Medical Services
- Health Tech
website: https://www.air-dr.com/
---
