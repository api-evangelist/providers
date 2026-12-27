---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: VistaCenter, VitalConnect's cloud clinician application, transmits events to third-party application servers by POSTing to a subscriber-supplied Target URL. Event classes are patient notifications, ne
  name: VistaCenter Webhooks
  slug: vistacenter-webhooks
artifact_total: 5
asyncapis:
- description: ''
  name: Vitalconnect Vistacenter Webhooks
  slug: vitalconnect-vistacenter-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://vitalconnect.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vitalconnect.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://vitalconnect.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://vitalconnect.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://vitalconnect.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vitalconnect.com/eula/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vitalconnect.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://vitalconnect.com/compliance/
- group: design
  href: https://artifacts.apis.io/vitalconnect/asyncapi/vitalconnect-vistacenter-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vitalconnect-vistacenter-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vitalconnect/conventions/vitalconnect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vitalconnect-conventions.yml
- group: design
  href: https://artifacts.apis.io/vitalconnect/lifecycle/vitalconnect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vitalconnect-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/vitalconnect/plans/vitalconnect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vitalconnect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vitalconnect/rate-limits/vitalconnect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vitalconnect-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/vitalconnect/llms/vitalconnect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vitalconnect-llms.txt
- group: auth
  href: https://artifacts.apis.io/vitalconnect/security/vitalconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitalconnect-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vitalconnect/terms/vitalconnect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vitalconnect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vitalconnect/privacy/vitalconnect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vitalconnect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vitalconnect/compliance/vitalconnect-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vitalconnect-compliance.yml
- group: other
  href: https://artifacts.apis.io/vitalconnect/eligibility/vitalconnect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vitalconnect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vitalconnect/ai-preferences/vitalconnect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vitalconnect-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vitalconnect/data-license/vitalconnect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vitalconnect-data-license.yml
coverage:
  checked: '2026-09-04'
  detail: 'The FDA-cleared VitalPatch Instructions For Use state that the device works with software built on "the VitalConnect Application Programming Interface (API)" and then direct the reader to contact VitalConnect, Inc. to obtain MAN-001, the VitalConnect Platform Integration Manual - Developer Guide — so the reference exists, is named in a regulatory filing, and is published nowhere: vitalconnect.com has no /developers or /api page, api. and developer.vitalconnect.com do not resolve, docs.vitalconnect.com is an internal Google Drive share behind an hd=vitalconnect.com sign-in, and every named /.well-known/ and spec path 404s.'
  evidence:
  - status: 200
    url: https://www.fda.gov/media/137398/download
  - status: 404
    url: https://vitalconnect.com/developers/
  - status: 404
    url: https://vitalconnect.com/openapi.json
  - status: 404
    url: https://vitalconnect.com/.well-known/api-catalog
  - status: 404
    url: https://vitalconnect.com/llms.txt
  - status: 200
    url: https://docs.vitalconnect.com/
  - status: 0
    url: https://api.vitalconnect.com/
  reason: sales-gate
  state: gated
created: '2026-09-04'
description: VitalConnect is a San Jose, California medical device company whose VitalPatch biosensor and Vista Solution platform deliver continuous wireless remote patient monitoring and mobile cardiac telemetry. The single-use adhesive VitalPatch streams up to eleven physiological measurements — single-lead ECG, heart rate, heart rate variability, respiratory rate, skin temperature, body posture, fall detection and step count — to VistaPoint relay software running on a VistaTablet or VistaPhone, and on to the cloud-hosted VistaCenter clinician dashboard used for cardiac monitoring, hospital-at-home, inpatient expansion, chronic disease management and decentralized clinical trials. The VitalConnect Platform exposes an application programming interface documented in MAN-001, the VitalConnect Platform Integration Manual — Developer Guide, which the FDA-cleared VitalPatch Instructions For Use direct integrators to request directly from the company; no public developer portal, API reference
  or machine-readable specification is published. VistaCenter does publicly document an outbound webhook surface that POSTs notification, patient and device events to a customer-configured target URL for EHR, billing and alerting integrations. iRhythm Technologies agreed in August 2026 to acquire VitalConnect for approximately $287.5 million.
image: https://vitalconnect.com/wp-content/uploads/2026/02/VitalConnect%C2%AE-black-276px-center78px.png
layout: provider
modified: '2026-09-04'
name: VitalConnect
nav: Providers
network: true
overview: 'VitalConnect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Healthcare, Medical Devices, Remote Patient Monitoring, and Cardiac Monitoring.


  The VitalConnect catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  VitalConnect''s developer surface includes documentation, support, engineering blog, and 18 more developer resources.'
plans:
- name: VitalConnect Plans Pricing
  plan_count: 0
  slug: vitalconnect-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: VitalConnect Rate Limits
  slug: vitalconnect-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 28.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.94
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 27.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vitalconnect/vitalconnect-2026-10-11T133048.png
security:
- kind: domain-security
  name: VitalConnect Domain Security
  slug: vitalconnect-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vitalconnect
tags:
- Health
- Healthcare
- Medical Devices
- Remote Patient Monitoring
- Cardiac Monitoring
- Biosensors
- Wearables
- Telehealth
- Clinical Trials
- Webhook
website: https://vitalconnect.com/
---
