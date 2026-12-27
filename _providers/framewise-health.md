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
  type: Blog
  url: https://www.framewisehealth.com/blog/
- group: auth
  href: https://artifacts.apis.io/framewise-health/security/framewise-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/framewise-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://framewisehealth.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://framewisehealth.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://framewisehealth.com/terms
- group: operate
  title: ''
  type: Support
  url: mailto:contact@framewisehealth.com
- group: auth
  title: ''
  type: Compliance
  url: https://framewisehealth.com
- group: design
  href: https://artifacts.apis.io/framewise-health/conformance/framewise-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/framewise-health-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/framewise-health/terms/framewise-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/framewise-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/framewise-health/privacy/framewise-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/framewise-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/framewise-health/compliance/framewise-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/framewise-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/framewise-health/eligibility/framewise-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/framewise-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/framewise-health/ai-preferences/framewise-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/framewise-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/framewise-health/data-license/framewise-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/framewise-health-data-license.yml
created: '2026-07-17'
description: Framewise Health is an AI-native patient engagement platform (Y Combinator, Spring 2026) that converts a patient's medical records into personalized, clinically-reviewed educational videos. The platform pulls patient data from electronic health records over any FHIR R4 endpoint, generates discharge and treatment-adherence education tailored to the individual using institutional protocols and drug-information databases, and delivers it by SMS in 75+ languages with no app and no login. It then tracks patient comprehension in real time, giving care teams engagement data to flag which patients need follow-up. Framewise integrates with Epic, Oracle Health (Cerner), Athenahealth, ModMed, eClinicalWorks, and NextGen, and is HIPAA and SOC 2 compliant with an AWS BAA and end-to-end encryption. It targets hospitals, pharmaceutical companies, medical device manufacturers, and private clinics seeking to improve patient outcomes and medication adherence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/framewise-health.png
layout: provider
modified: '2026-10-06'
name: Framewise Health
nav: Providers
network: true
overview: 'Framewise Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Patient Engagement, Patient Education, and FHIR.


  Framewise Health''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 12.1
      score: 14.4
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/framewise-health/framewise-health-2026-07-25T215113.png
security:
- kind: domain-security
  name: Framewise Health Domain Security
  slug: framewise-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: framewise-health
tags:
- Company
- Healthcare
- Patient Engagement
- Patient Education
- FHIR
- EHR Integration
- Health Literacy
- Artificial Intelligence
- HIPAA
- SOC 2
website: https://framewisehealth.com
---
