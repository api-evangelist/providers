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
  url: https://nimbushealth.com
- group: auth
  href: https://artifacts.apis.io/nimbus-health/security/nimbus-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nimbus-health-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nimbushealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nimbushealth.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.nimbushealth.com/contact
- group: commercial
  href: https://artifacts.apis.io/nimbus-health/terms/nimbus-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nimbus-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nimbus-health/privacy/nimbus-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nimbus-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nimbus-health/eligibility/nimbus-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nimbus-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nimbus-health/ai-preferences/nimbus-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nimbus-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nimbus-health/data-license/nimbus-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nimbus-health-data-license.yml
created: '2026-07-17'
description: Nimbus Health is a technology-enabled network of outpatient pulmonary care clinics treating chronic respiratory disease. Founded in 2022, it acquires and unifies established pulmonary practices onto a shared clinical and operational platform, operating eight clinics across Arizona, Georgia, and South Carolina and serving more than thirty thousand patients with care for COPD, asthma, interstitial lung disease, pulmonary fibrosis, bronchiectasis, sleep apnea, and chronic cough. It is backed by 8VC, 2048 Ventures, and General Catalyst. No public developer API, documentation, or developer portal surface was found during enrichment; this profile captures company identity and domain-security posture as a portfolio lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nimbus-health.png
layout: provider
modified: '2026-07-20'
name: Nimbus Health
nav: Providers
network: true
overview: 'Nimbus Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pulmonary Care, Respiratory, and Clinics.


  Nimbus Health''s developer surface includes support and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.57
  coverage:
    artifact_dirs: 8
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nimbus-health/nimbus-health-2026-10-11T191751.png
security:
- kind: domain-security
  name: Nimbus Health Domain Security
  slug: nimbus-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nimbus-health
tags:
- Company
- Healthcare
- Pulmonary Care
- Respiratory
- Clinics
- Health Tech
website: https://nimbushealth.com
---
