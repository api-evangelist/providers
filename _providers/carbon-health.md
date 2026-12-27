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
  href: https://artifacts.apis.io/carbon-health/security/carbon-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbon-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carbonhealth.com
- group: company
  title: ''
  type: Blog
  url: https://carbonhealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.carbonhealth.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carbonhealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carbonhealth.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/carbon-health/terms/carbon-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carbon-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carbon-health/privacy/carbon-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carbon-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carbon-health/eligibility/carbon-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carbon-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carbon-health/ai-preferences/carbon-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carbon-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carbon-health/data-license/carbon-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carbon-health-data-license.yml
created: '2026-07-17'
description: Carbon Health is a technology-enabled healthcare provider offering primary, urgent, virtual, and pediatric care through in-person clinics and telemedicine across the United States. It operates on its own clinical technology platform (CarbyOS) and offers services including same-day appointments, cold/flu/COVID testing, STI/STD testing, sports physicals, occupational and workplace health, and clinical research for sponsors. Carbon Health was surfaced as a portfolio company of 500 Global and DCVC and added to the API Evangelist network. No public developer API, OpenAPI, or FHIR patient-access surface was found during enrichment; this profile captures the company identity, public web properties, and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carbon-health.png
layout: provider
modified: '2026-07-18'
name: Carbon Health
nav: Providers
network: true
overview: 'Carbon Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Urgent Care, and Primary Care.


  Carbon Health''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.1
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
screenshot: https://apis.io/screenshots/carbon-health/carbon-health-2026-07-25T204512.png
security:
- kind: domain-security
  name: Carbon Health Domain Security
  slug: carbon-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carbon-health
tags:
- Company
- Healthcare
- Telehealth
- Urgent Care
- Primary Care
- Digital Health
- Clinical Research
website: https://carbonhealth.com
---
