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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://irhythmtech.com
- group: company
  title: ''
  type: Careers
  url: https://www.irhythmtech.com/us/en/who-we-are/careers
- group: company
  title: ''
  type: Blog
  url: https://www.irhythmtech.com/us/en/who-we-are/news-events
- group: operate
  title: ''
  type: Support
  url: https://www.irhythmtech.com/us/en/who-we-are/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.irhythmtech.com/us/en/who-we-are/trust-center/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.irhythmtech.com/us/en/who-we-are/trust-center/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.irhythmtech.com/us/en/who-we-are/trust-center/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.irhythmtech.com/us/en/who-we-are/trust-center/security
- group: auth
  href: https://artifacts.apis.io/irhythmtech/security/irhythmtech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/irhythmtech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/irhythmtech/security/irhythmtech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irhythmtech-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/irhythmtech/terms/irhythmtech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/irhythmtech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/irhythmtech/privacy/irhythmtech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/irhythmtech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/irhythmtech/compliance/irhythmtech-compliance.yml
  title: ''
  type: Attestations
  url: compliance/irhythmtech-compliance.yml
created: '2026-07-17'
description: 'iRhythm Technologies is a publicly traded (NASDAQ: IRTC) digital healthcare company specializing in ambulatory cardiac monitoring for the detection and management of heart arrhythmias. Its Zio service pairs a wearable single-lead ECG biosensor patch (Zio monitor and Zio AT) with FDA-cleared AI/deep-learning algorithms, qualified cardiac technician verification, and cloud-based data analytics to produce end-of-wear diagnostic reports for clinicians. The platform includes the ZioSuite clinician portal for report interpretation and patient management, the MyZio patient app for symptom logging and education, EHR integration, and telehealth workflows. iRhythm was surfaced as a portfolio company of Norwest Venture Partners and added to the API Evangelist network. It does not publish a public developer API or documentation portal; enrichment is limited to public identity, trust, and domain-security signals.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/irhythmtech.png
layout: provider
modified: '2026-07-19'
name: Irhythmtech
nav: Providers
network: true
overview: 'Irhythmtech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Cardiac Monitoring, and Medical Devices.


  Irhythmtech''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.68
  coverage:
    artifact_dirs: 7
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
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irhythmtech/irhythmtech-2026-07-25T222906.png
security:
- kind: domain-security
  name: Irhythmtech Domain Security
  slug: irhythmtech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Irhythmtech Trust Center
  slug: irhythmtech-trust-center
  summary_line: SOC 2 Type II, HIPAA, FIPS 140-2, CCPA, GDPR, EU/US Privacy Shield Framework
slug: irhythmtech
tags:
- Company
- Healthcare
- Digital Health
- Cardiac Monitoring
- Medical Devices
- Remote Patient Monitoring
- Diagnostics
- Wearables
- Artificial Intelligence
website: https://irhythmtech.com
---
