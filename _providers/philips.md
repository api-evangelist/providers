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
api_count: 1
apis:
- description: HSDP is Philips' cloud platform for building connected health applications. It packages a suite of building-block services - including Identity and Access Management, Provisioning, IoT/Connect for dev
  name: Philips HealthSuite Digital Platform (HSDP)
  slug: hsdp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/philips/security/philips-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/philips-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/philips/security/philips-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/philips-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/philips-software
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/philips
- group: company
  title: ''
  type: Website
  url: https://www.philips.com/
- group: company
  title: ''
  type: HealthcareWebsite
  url: https://www.usa.philips.com/healthcare
- group: start
  title: ''
  type: HSDPPortal
  url: https://www.hsdp.io/
- group: operate
  title: ''
  type: HSDPStatus
  url: https://status.hsdp.io/
created: '2026-05-05'
description: A Dutch multinational health technology company focused on diagnostic imaging, patient monitoring, image-guided therapy, ultrasound, sleep and respiratory care, and connected care solutions. Philips transitioned from a diversified electronics conglomerate to a dedicated healthcare technology leader and operates the HealthSuite Digital Platform (HSDP) as its cloud-based platform for connected health applications. HSDP exposes Identity & Access Management, Provisioning, IoT/Connect, Foundation, Cognitive, Clinical Data, and Notification building blocks to enable consumer health and professional healthcare applications, but access is gated behind a customer portal at www.hsdp.io with developer documentation distributed to authenticated customers and partners rather than the open public web. Philips also operates vertical Connected Care offerings (Patient Monitoring, eICU/Capsule, Sleep & Respiratory Care/SimplyGo, IntelliSpace) layered on HSDP. The legacy Philips Hue lighting API
  is no longer a Philips offering - Hue has been spun off into Signify and is published at developers.meethue.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/philips.png
layout: provider
modified: '2026-05-09'
name: Philips
nav: Providers
network: true
overview: Philips is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Medical Devices, Connected Care, Patient Monitoring, and Health Suite.
random_paper: 1
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 10.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/philips/philips-2026-06-20T191638.png
security:
- kind: domain-security
  name: Philips Domain Security
  slug: philips-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Philips Vulnerability Disclosure
  slug: philips-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: philips
tags:
- Healthcare
- Medical Devices
- Connected Care
- Patient Monitoring
- Health Suite
- HSDP
- Imaging
- IoT
- Cloud Platform
website: https://www.philips.com/
---
