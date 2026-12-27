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
  href: https://artifacts.apis.io/forus-health/security/forus-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forus-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.forushealth.com
- group: operate
  title: ''
  type: Support
  url: https://forushealth.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forushealth.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/forus-health/privacy/forus-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forus-health-privacy-policy.yml
created: '2026-07-17'
description: Forus Health Pvt Ltd is a Bengaluru, India based medical device manufacturer specializing in advanced eye-care and retinal-imaging technology. Its 3nethra family of devices covers adult and neonatal retinal imaging, refraction and myopia management, and anterior-segment imaging, complemented by the FH-POISE AI diagnostic platform that screens for diabetic retinopathy, glaucoma, cataract, hypertensive retinopathy, age-related macular degeneration, and dry eye. Forus also operates connected telemedicine platforms (FH TeleCare, FH TeleEye, FH TeleOpticals) for remote eye screening. The company reports more than 5,000 installations across 85+ countries. This profile was surfaced as a portfolio company of Accel and added to the API Evangelist network; no public developer API or documentation surface was found during enrichment.
image: https://forushealth.com/wp-content/uploads/2021/09/forus-logo.png
layout: provider
modified: '2026-07-19'
name: Forus Health
nav: Providers
network: true
overview: 'Forus Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Medical Devices, Health, and Ophthalmology.


  Forus Health''s developer surface includes support and 4 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.32
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forus-health/forus-health-2026-07-25T215028.png
security:
- kind: domain-security
  name: Forus Health Domain Security
  slug: forus-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forus-health
tags:
- Company
- Manufacturing
- Medical Devices
- Health
- Ophthalmology
- Retinal Imaging
- Telehealth
- Artificial Intelligence
website: https://www.forushealth.com
---
