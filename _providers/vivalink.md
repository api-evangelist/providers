---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: VivaLNK Agentic Access
  operation_count: 16
  slug: vivalink-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.vivalink.com
  baseurl_source: declared
  description: VivaLNK wearable biosensors and their assignment to subjects.
  name: VivaLNK Devices API
  slug: vivalink-devices-api
- baseURL: https://api.vivalink.com
  baseurl_source: declared
  description: HL7 FHIR R4 resources for EHR/CTMS interoperability.
  name: VivaLNK FHIR API
  slug: vivalink-fhir-api
- baseURL: https://api.vivalink.com
  baseurl_source: declared
  description: Subjects (patients / study participants) enrolled for monitoring.
  name: VivaLNK Subjects API
  slug: vivalink-subjects-api
- baseURL: https://api.vivalink.com
  baseurl_source: declared
  description: Biometric measurements captured from wearables.
  name: VivaLNK Vital Signs API
  slug: vivalink-vital-signs-api
- baseURL: https://api.vivalink.com
  baseurl_source: declared
  description: Subscriptions for pushed biometric data and alert events.
  name: VivaLNK Webhooks API
  slug: vivalink-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: VivaLNK Biometrics Data Platform API (Modeled) Devices API
  slug: open-vivalink-devices-api
- collection_type: open
  name: VivaLNK Biometrics Data Platform API (Modeled) Devices FHIR API
  slug: open-vivalink-fhir-api
- collection_type: open
  name: VivaLNK Biometrics Data Platform API (Modeled) Devices Subjects API
  slug: open-vivalink-subjects-api
- collection_type: open
  name: VivaLNK Biometrics Data Platform API (Modeled) Devices Vital Signs API
  slug: open-vivalink-vital-signs-api
- collection_type: open
  name: VivaLNK Biometrics Data Platform API (Modeled) Devices Webhooks API
  slug: open-vivalink-webhooks-api
- collection_type: open
  name: VivaLNK Biometrics Data Platform API (Modeled)
  slug: open-vivalink
common:
- group: other
  href: https://artifacts.apis.io/vivalink/capabilities/vivalink-capability-edges.yml
  title: VivaLNK Business Capability Map
  type: CapabilityMap
  url: capabilities/vivalink-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vivalink/agentic-access/vivalink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vivalink-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vivalink/security/vivalink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivalink-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vivalink/authentication/vivalink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vivalink-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VivaLnk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vivalnk-inc-
- group: company
  title: ''
  type: Website
  url: https://www.vivalink.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.vivalink.com/vivalink-sdk
- group: start
  title: ''
  type: SignUp
  url: https://www.vivalink.com/contact
- group: commercial
  href: https://artifacts.apis.io/vivalink/plans/vivalink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vivalink-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vivalink/rate-limits/vivalink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vivalink-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vivalink/finops/vivalink-finops.yml
  title: ''
  type: FinOps
  url: finops/vivalink-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.vivalink.com/blog
created: '2026-07-05'
description: VivaLNK (Vivalink) is a connected-health company providing medical-grade wearable biosensors and a Biometrics Data Platform for remote patient monitoring (RPM), hospital-at-home, and decentralized clinical trials. Its wearable sensors capture ECG, heart rate, heart rate variability, respiratory rate, RR interval, body/axillary temperature, SpO2, blood pressure, and three-axis accelerometer data. Mobile edge clients read the sensors over Bluetooth Low Energy (BLE) and deliver data to the cloud over RESTful HTTPS services (Amazon API Gateway plus Amazon Kinesis for near-real-time ingestion). The platform exposes machine-to-machine (M2M) cloud web-service APIs, webhook push, FHIR-based integration, and bulk data-file downloads for EHR, CTMS, and clinical-application integration. The developer surface is delivered through VivaLNK's SDK and Developer Program and is partner-gated; the full API reference is provided under license rather than published openly, so the endpoints described
  here are modeled from VivaLNK's documented platform capabilities.
finops:
- has_sources: true
  method: generated
  name: VivaLNK Finops
  primary_unit: ''
  service_category: Connected Health and Remote Patient Monitoring
  slug: vivalink-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vivalink.png
layout: provider
modified: '2026-07-05'
name: VivaLNK
nav: Providers
network: true
overview: 'VivaLNK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Devices API, FHIR API, Subjects API, and 2 more. Tagged areas include Connected Health, Remote Patient Monitoring, RPM, Wearables, and Biosensors.


  The VivaLNK catalog on APIs.io includes 1 Spectral governance ruleset.


  VivaLNK''s developer surface includes authentication, documentation, signup flow, engineering blog, and 9 more developer resources.'
plans:
- name: VivaLNK Plans Pricing
  plan_count: 3
  slug: vivalink-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: VivaLNK Rate Limits
  slug: vivalink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: VivaLNK API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: vivalink-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.05
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 54.9
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vivalink/vivalink-2026-09-02T170130.png
security:
- kind: authentication
  name: VivaLNK Authentication
  slug: vivalink-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VivaLNK Domain Security
  slug: vivalink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vivalink
tags:
- Connected Health
- Remote Patient Monitoring
- RPM
- Wearables
- Biosensors
- Biometrics
- ECG
- Vital Signs
- Digital Health
- IoT
- Clinical Trials
website: https://www.vivalink.com
---
