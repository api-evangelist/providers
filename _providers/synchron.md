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
  url: https://synchron.com/
- group: company
  title: ''
  type: Blog
  url: https://synchron.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synchron.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synchron.com/terms
- group: auth
  href: https://artifacts.apis.io/synchron/security/synchron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synchron-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/synchron/terms/synchron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synchron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/synchron/privacy/synchron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synchron-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/synchron/eligibility/synchron-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/synchron-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/synchron/data-license/synchron-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/synchron-data-license.yml
created: '2026-07-17'
description: Synchron is a clinical-stage neurotechnology company developing an implantable brain-computer interface (BCI). Its flagship device, the Stentrode, is placed in a blood vessel near the motor cortex through a minimally invasive endovascular procedure (via the jugular vein) rather than open brain surgery, letting people with paralysis control digital devices with their thoughts. Synchron has co-developed a Bluetooth-based interface aligned with Apple's BCI-HID protocol, connecting brain signals to iPhone, iPad, and Vision Pro through Switch Control, and runs a Cognitive AI division decoding neural data in real time. The Stentrode is an investigational device under FDA and TGA clinical trials and is not yet commercially approved. Synchron publishes no public developer API, SDK, or documentation surface; this profile captures its corporate identity and probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synchron.png
layout: provider
modified: '2026-07-21'
name: Synchron
nav: Providers
network: true
overview: 'Synchron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brain-Computer Interface, Neurotechnology, Medical Devices, and Implantable Devices.


  Synchron''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synchron/synchron-2026-09-02T161453.png
security:
- kind: domain-security
  name: Synchron Domain Security
  slug: synchron-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: synchron
tags:
- Company
- Brain-Computer Interface
- Neurotechnology
- Medical Devices
- Implantable Devices
- Health
- Neurology
- Assistive Technology
website: https://synchron.com/
---
