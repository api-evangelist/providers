---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/fuze-health/security/fuze-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fuze-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fuzehealth.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fuzehealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fuzehealth.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://fuzehealth.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/fuze-health/terms/fuze-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fuze-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fuze-health/privacy/fuze-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fuze-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fuze-health/eligibility/fuze-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fuze-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fuze-health/data-license/fuze-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fuze-health-data-license.yml
created: '2026-07-17'
description: 'Fuze Health is a technology-powered healthcare company delivering comprehensive, patient-focused care at scale across three business units: FuzeRx (digital pharmacy and prescription fulfillment with patient engagement tools), Fuze Services (diagnostics, screening, clinical and genomics programs), and Fuze Technologies (proprietary healthcare software and consulting for partners). The company operates a unified digital platform that simplifies access, strengthens engagement, and supports patients throughout their care journeys, and reports serving 22 million patients, delivering 31 million prescriptions, and reaching 90% payer coverage. Fuze Health is backed by SoftBank Vision Fund. No public API or developer surface is published at this time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fuze-health.png
layout: provider
modified: '2026-07-19'
name: Fuze Health
nav: Providers
network: true
overview: 'Fuze Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Healthcare, Digital Pharmacy, and Prescription Fulfillment.


  Fuze Health''s developer surface includes support and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.2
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
screenshot: https://apis.io/screenshots/fuze-health/fuze-health-2026-07-25T215336.png
security:
- kind: domain-security
  name: Fuze Health Domain Security
  slug: fuze-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fuze-health
tags:
- Company
- Health Tech
- Healthcare
- Digital Pharmacy
- Prescription Fulfillment
- Diagnostics
- Patient Engagement
website: https://fuzehealth.com
---
