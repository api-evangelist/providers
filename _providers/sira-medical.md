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
  href: https://artifacts.apis.io/sira-medical/security/sira-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sira-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siramedical.com
- group: company
  title: ''
  type: About
  url: https://siramedical.com/about/
- group: company
  title: ''
  type: Blog
  url: https://siramedical.com/news/
- group: operate
  title: ''
  type: Support
  url: https://siramedical.com/get-in-touch/
- group: start
  title: ''
  type: Login
  url: https://siramedical.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siramedical.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siramedical.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/sira-medical/terms/sira-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sira-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sira-medical/privacy/sira-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sira-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sira-medical/eligibility/sira-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sira-medical-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sira-medical/data-license/sira-medical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sira-medical-data-license.yml
created: '2026-07-17'
description: Sira Medical develops augmented reality software that transforms 3D radiological imaging into patient-specific holographic models projected onto real-world backgrounds. Delivered through head-mounted AR devices (such as Microsoft HoloLens) and mobile platforms, the technology helps surgeons perform preoperative planning with greater confidence, clinicians educate patients with understandable visualizations, medical schools train students on patient-specific anatomy, and medical-device makers design and validate implants. The company is backed by 500 Global, Eileses Capital, UCSF Innovation Ventures, and Microsoft for Startups. Sira Medical operates as a clinical AR software vendor and does not currently expose a public developer API, SDK, or developer portal; this profile captures its public identity, legal, and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sira-medical.png
layout: provider
modified: '2026-07-21'
name: Sira Medical
nav: Providers
network: true
overview: 'Sira Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Imaging, Augmented Reality, and Surgical Planning.


  Sira Medical''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.39
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sira-medical/sira-medical-2026-09-02T155643.png
security:
- kind: domain-security
  name: Sira Medical Domain Security
  slug: sira-medical-domain-security
  summary_line: TLSv1.3
slug: sira-medical
tags:
- Company
- Healthcare
- Medical Imaging
- Augmented Reality
- Surgical Planning
- Radiology
- Medical Devices
- Visualization
website: https://siramedical.com
---
