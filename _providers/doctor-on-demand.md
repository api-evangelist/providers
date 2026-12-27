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
  href: https://artifacts.apis.io/doctor-on-demand/security/doctor-on-demand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doctor-on-demand-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doctorondemand.com
- group: company
  title: ''
  type: Blog
  url: https://doctorondemand.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://doctorondemand.com/how-to-contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doctorondemand.com/site-privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://includedhealth.com/legal/terms/
- group: start
  title: ''
  type: SignUp
  url: https://doctorondemand.com/join/
- group: start
  title: ''
  type: Login
  url: https://doctorondemand.com/login/
- group: commercial
  href: https://artifacts.apis.io/doctor-on-demand/terms/doctor-on-demand-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doctor-on-demand-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doctor-on-demand/privacy/doctor-on-demand-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doctor-on-demand-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doctor-on-demand/eligibility/doctor-on-demand-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doctor-on-demand-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doctor-on-demand/ai-preferences/doctor-on-demand-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doctor-on-demand-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/doctor-on-demand/data-license/doctor-on-demand-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doctor-on-demand-data-license.yml
created: '2026-07-17'
description: Doctor on Demand is a telehealth platform offering 24/7 virtual medical care through video visits with board-certified clinicians. Services span urgent care, mental health therapy, psychiatry, primary care, and preventive health, with prescriptions routed to local pharmacies. Now part of Included Health, it serves consumers directly and through employer and health-plan benefit programs. It was surfaced as a portfolio company of a16z, GV, and Shasta Ventures. As of this enrichment pass Doctor on Demand publishes no public developer or partner API program; this profile carries the company identity and probed domain-security posture only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doctor-on-demand.png
layout: provider
modified: '2026-07-18'
name: Doctor on Demand
nav: Providers
network: true
overview: 'Doctor on Demand is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telehealth, Healthcare, Digital Health, and Mental Health.


  Doctor on Demand''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.95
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.0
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
screenshot: https://apis.io/screenshots/doctor-on-demand/doctor-on-demand-2026-07-25T212215.png
security:
- kind: domain-security
  name: Doctor on Demand Domain Security
  slug: doctor-on-demand-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: doctor-on-demand
tags:
- Company
- Telehealth
- Healthcare
- Digital Health
- Mental Health
- Virtual Care
website: https://doctorondemand.com
---
