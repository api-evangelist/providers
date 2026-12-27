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
  href: https://artifacts.apis.io/medical-informatics/security/medical-informatics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medical-informatics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sickbay.com/
- group: company
  title: ''
  type: Blog
  url: https://sickbay.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://sickbay.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sickbay.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sickbay.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/medical-informatics/terms/medical-informatics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medical-informatics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medical-informatics/privacy/medical-informatics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medical-informatics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medical-informatics/eligibility/medical-informatics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medical-informatics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/medical-informatics/ai-preferences/medical-informatics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/medical-informatics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/medical-informatics/data-license/medical-informatics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medical-informatics-data-license.yml
created: '2026-07-17'
description: Medical Informatics Corp. (MIC) is a Houston, Texas healthcare technology company behind the FDA-cleared Sickbay platform for virtual and remote patient monitoring. Founded in 2010 by Emma Fauss and Craig Rusin, Sickbay archives, aggregates, and transforms otherwise unrecorded high-resolution physiological waveform data across disparate, vendor-neutral biomedical devices to enable anytime, anywhere remote monitoring, TeleICUs, alarm management, workflow automation, and patient-centered predictive analytics and AI across the continuum of care. The company is backed by DCVC, Intel Capital, Catalio Capital, and the Texas Medical Center. Sickbay is a clinical SaaS platform with no public developer API surface; integration is delivered through the vendor as HL7/device connectivity.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medical-informatics.png
layout: provider
modified: '2026-07-20'
name: Medical Informatics
nav: Providers
network: true
overview: 'Medical Informatics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Patient Monitoring, and Clinical Informatics.


  Medical Informatics'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 27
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
    artifact_dirs: 9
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
screenshot: https://apis.io/screenshots/medical-informatics/medical-informatics-2026-08-07T172338.png
security:
- kind: domain-security
  name: Medical Informatics Domain Security
  slug: medical-informatics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medical-informatics
tags:
- Company
- Healthcare
- Medical Devices
- Patient Monitoring
- Clinical Informatics
- Predictive Analytics
- Remote Patient Monitoring
- Digital Health
website: https://sickbay.com/
---
