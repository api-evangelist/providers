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
  href: https://artifacts.apis.io/plume-health/security/plume-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plume-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getplume.co/
- group: start
  title: ''
  type: SignUp
  url: https://getplume.co/get-started/
- group: start
  title: ''
  type: GettingStarted
  url: https://getplume.co/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://getplume.co/services-pricing/
- group: company
  title: ''
  type: Blog
  url: https://getplume.co/blog
- group: operate
  title: ''
  type: Support
  url: https://support.getplume.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getplume.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getplume.co/terms
- group: commercial
  href: https://artifacts.apis.io/plume-health/terms/plume-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plume-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plume-health/privacy/plume-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plume-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plume-health/eligibility/plume-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plume-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plume-health/ai-preferences/plume-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plume-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plume-health/data-license/plume-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plume-health-data-license.yml
created: '2026-07-17'
description: Plume Health (Plume) is a telehealth company delivering gender-affirming care to transgender and gender non-conforming people across the United States. Through a mobile app and licensed clinicians, Plume provides gender-affirming hormone therapy (estrogen and testosterone), mental health support, medical letters for surgery and identification changes, and everyday clinical care, all on a monthly membership subscription. Founded in 2019 and backed by General Catalyst, Plume operates as a HIPAA-covered, LegitScript-certified consumer healthcare provider. It is a consumer-facing care service and does not currently publish a public developer API or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plume-health.png
layout: provider
modified: '2026-07-20'
name: Plume Health
nav: Providers
network: true
overview: 'Plume Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Gender-Affirming Care.


  Plume Health''s developer surface includes signup flow, getting-started guide, pricing, engineering blog, support, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 19.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.7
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
screenshot: https://apis.io/screenshots/plume-health/plume-health-2026-09-02T151546.png
security:
- kind: domain-security
  name: Plume Health Domain Security
  slug: plume-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plume-health
tags:
- Company
- Health
- Healthcare
- Telehealth
- Gender-Affirming Care
- Mental Health
- HIPAA
- Consumer Health
website: https://getplume.co/
---
