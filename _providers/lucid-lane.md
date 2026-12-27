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
  href: https://artifacts.apis.io/lucid-lane/security/lucid-lane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucid-lane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skylerhealth.com/
- group: start
  title: ''
  type: SignUp
  url: https://member.skylerhealth.com/
- group: operate
  title: ''
  type: Support
  url: https://www.skylerhealth.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skylerhealth.com/tou
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skylerhealth.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lucidlane
- group: commercial
  href: https://artifacts.apis.io/lucid-lane/terms/lucid-lane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lucid-lane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lucid-lane/eligibility/lucid-lane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lucid-lane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lucid-lane/ai-preferences/lucid-lane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lucid-lane-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lucid-lane/data-license/lucid-lane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lucid-lane-data-license.yml
created: '2026-07-17'
description: Lucid Lane (now operating as Skyler Health) is a telehealth mental health platform delivering virtual talk therapy and counseling for mental health conditions, an AI-powered coaching companion, and guided meditation and mindfulness content through its Listen Therapy service. Originally founded to help patients taper off opioids and manage medication dependence during and after surgery, the company has since broadened into remote behavioral and mental health care delivered to members, employers, clinics, and providers. It is a consumer- and employer-facing care service with no public developer or API surface; member access is via the Skyler Health member portal. Backed by Accel and Battery Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lucid-lane.png
layout: provider
modified: '2026-07-20'
name: Lucid Lane
nav: Providers
network: true
overview: 'Lucid Lane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Mental Health, and Behavioral Health.


  Lucid Lane''s developer surface includes signup flow, support, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.0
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
screenshot: https://apis.io/screenshots/lucid-lane/lucid-lane-2026-07-25T225639.png
security:
- kind: domain-security
  name: Lucid Lane Domain Security
  slug: lucid-lane-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lucid-lane
tags:
- Company
- Healthcare
- Telehealth
- Mental Health
- Behavioral Health
- Digital Therapeutics
- Wellness
- Teletherapy
- Startups
website: https://www.skylerhealth.com/
---
