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
  url: https://calahealth.com
- group: operate
  title: ''
  type: Support
  url: https://calahealth.com/support/help-center/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calahealth.com/terms/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calahealth.com/terms/website-terms-of-use/
- group: start
  title: ''
  type: Login
  url: https://mycala.com
- group: company
  title: ''
  type: Blog
  url: https://calahealth.com/about-us/newsroom/
- group: auth
  title: ''
  type: Security
  url: https://calahealth.com/security/
- group: auth
  href: https://artifacts.apis.io/cala-health/security/cala-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cala-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cala-health/security/cala-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cala-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cala-health/terms/cala-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cala-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cala-health/privacy/cala-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cala-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cala-health/eligibility/cala-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cala-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cala-health/data-license/cala-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cala-health-data-license.yml
created: '2026-07-17'
description: Cala Health is a bioelectronic medicine company that develops wearable neuromodulation therapies for chronic disease. Its FDA-cleared Cala kIQ and Cala TRIO systems deliver TAPS (Transcutaneous Afferent Patterned Stimulation) therapy through a wrist-worn device that is physician-prescribed and clinically proven to reduce action hand tremors associated with essential tremor and Parkinson's disease. Patients manage therapy and view results through the MyCala portal, and clinicians access data through the Cala 360 provider portal. Cala Health is a GV (Google Ventures) portfolio company operating in the life-sciences / medical-device sector. This profile currently exposes no public developer API; enrichment has captured the company's public security, privacy, and support surface.
image: https://calahealth.com/wp-content/uploads/2023/05/cala-logo-registered-black.svg
layout: provider
modified: '2026-07-18'
name: Cala Health
nav: Providers
network: true
overview: 'Cala Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Medical Devices, Neuromodulation, and Bioelectronic Medicine.


  Cala Health''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 12.1
      score: 15.8
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cala-health/cala-health-2026-07-25T204223.png
security:
- kind: domain-security
  name: Cala Health Domain Security
  slug: cala-health-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cala Health Vulnerability Disclosure
  slug: cala-health-vulnerability-disclosure
  summary_line: contact published
slug: cala-health
tags:
- Company
- Life Sciences
- Medical Devices
- Neuromodulation
- Bioelectronic Medicine
- Digital Health
- Wearables
- Neurology
website: https://calahealth.com
---
