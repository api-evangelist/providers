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
- group: company
  title: ''
  type: Website
  url: https://www.meruhealth.com
- group: start
  title: ''
  type: SignUp
  url: https://signup.meruhealth.com/archetype
- group: operate
  title: ''
  type: Support
  url: https://support.meruhealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.meruhealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meruhealth.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meruhealth.com/legal/terms-of-use
- group: auth
  href: https://artifacts.apis.io/meru-health/security/meru-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meru-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/meru-health/terms/meru-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meru-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meru-health/privacy/meru-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meru-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meru-health/eligibility/meru-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meru-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/meru-health/ai-preferences/meru-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/meru-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/meru-health/data-license/meru-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meru-health-data-license.yml
created: '2026-07-17'
description: Meru Health is a digital mental health company delivering a therapist-guided 12-week program for anxiety, depression, stress, and burnout. The platform blends licensed-therapist video sessions, an on-demand app of mindfulness and behavioral practices, an HRV biofeedback wearable, and anonymous peer support. Sold B2B2C to health plans and employers as a covered benefit, it is measurement-based and outcomes-focused. No public developer API, portal, SDK, or documentation surface was found during enrichment; this profile captures the company identity plus a probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meru-health.png
layout: provider
modified: '2026-07-20'
name: Meru Health
nav: Providers
network: true
overview: 'Meru Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Mental Health, Digital Health, and Telehealth.


  Meru Health''s developer surface includes signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 12.1
      score: 10.4
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.49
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
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meru-health/meru-health-2026-08-07T172614.png
security:
- kind: domain-security
  name: Meru Health Domain Security
  slug: meru-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: meru-health
tags:
- Company
- Health Tech
- Mental Health
- Digital Health
- Telehealth
- Behavioral Health
- Wellness
website: https://www.meruhealth.com
---
