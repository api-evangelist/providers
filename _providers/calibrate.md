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
  href: https://artifacts.apis.io/calibrate/security/calibrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calibrate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joincalibrate.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joincalibrate.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.joincalibrate.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.joincalibrate.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joincalibrate.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joincalibrate.com/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://apply.joincalibrate.com/
- group: start
  title: ''
  type: Login
  url: https://app.joincalibrate.com/
- group: commercial
  href: https://artifacts.apis.io/calibrate/terms/calibrate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calibrate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calibrate/privacy/calibrate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calibrate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calibrate/eligibility/calibrate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calibrate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calibrate/ai-preferences/calibrate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calibrate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calibrate/data-license/calibrate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calibrate-data-license.yml
created: '2026-07-17'
description: Calibrate is a telehealth metabolic-health and weight-loss company that pairs clinician-prescribed GLP-1 medications with 1:1 video coaching and a science-backed educational curriculum to help members improve metabolic health and achieve sustainable weight loss. Programs are sold directly to individuals (from $199/month) and through employer benefits. Calibrate delivers its service through consumer web and iOS mobile apps rather than a public developer API; this profile tracks the company's public web and account surface. Backed by Threshold Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/calibrate.png
layout: provider
modified: '2026-07-18'
name: Calibrate
nav: Providers
network: true
overview: 'Calibrate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Weight Loss, and Metabolic Health.


  Calibrate''s developer surface includes pricing, engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.66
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
  previous_composite: 13.7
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
screenshot: https://apis.io/screenshots/calibrate/calibrate-2026-07-25T204230.png
security:
- kind: domain-security
  name: Calibrate Domain Security
  slug: calibrate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: calibrate
tags:
- Company
- Healthcare
- Telehealth
- Weight Loss
- Metabolic Health
- GLP-1
- Digital Health
website: https://www.joincalibrate.com/
---
