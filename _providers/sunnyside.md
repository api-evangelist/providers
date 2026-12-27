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
  type: Website
  url: https://www.sunnyside.co
- group: company
  title: ''
  type: Blog
  url: https://www.sunnyside.co/blog
- group: operate
  title: ''
  type: Support
  url: https://help.sunnyside.co/
- group: start
  title: ''
  type: SignUp
  url: https://app.sunnyside.co/diagnostic
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sunnyside.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunnyside.co/privacy
- group: auth
  href: https://artifacts.apis.io/sunnyside/security/sunnyside-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunnyside-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sunnyside/terms/sunnyside-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sunnyside-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sunnyside/privacy/sunnyside-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sunnyside-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sunnyside/eligibility/sunnyside-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sunnyside-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sunnyside/ai-preferences/sunnyside-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sunnyside-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sunnyside/data-license/sunnyside-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sunnyside-data-license.yml
created: '2026-07-17'
description: Sunnyside is a digital health platform for alcohol moderation, founded in 2020, that helps members cut back on or quit drinking through personalized weekly plans, drink tracking and analytics, human text-based coaching, habit-building exercises, and a supportive community. Its separate Sunnyside Med telehealth service connects members with licensed providers who can prescribe compounded naltrexone. Sunnyside is a consumer mobile app and telehealth service and does not currently publish a public developer API, SDKs, or developer documentation. It was surfaced as a portfolio company of Uncork Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunnyside.png
layout: provider
modified: '2026-07-21'
name: Sunnyside
nav: Providers
network: true
overview: 'Sunnyside is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Health and Wellness, Telehealth, and Behavior Change.


  Sunnyside''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.68
  coverage:
    artifact_dirs: 10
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
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunnyside/sunnyside-2026-09-02T161143.png
security:
- kind: domain-security
  name: Sunnyside Domain Security
  slug: sunnyside-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sunnyside
tags:
- Company
- Digital Health
- Health and Wellness
- Telehealth
- Behavior Change
- Alcohol Moderation
- Consumer App
website: https://www.sunnyside.co
---
