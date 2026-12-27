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
  href: https://artifacts.apis.io/casana/security/casana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://casanacare.com/
- group: company
  title: ''
  type: About
  url: https://casanacare.com/about
- group: operate
  title: ''
  type: Support
  url: https://casanacare.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://casanacare.com/
- group: start
  title: ''
  type: Login
  url: https://home.casanacare.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://casanacare.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://casanacare.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/casana/terms/casana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/casana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/casana/privacy/casana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/casana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/casana/eligibility/casana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/casana-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/casana/ai-preferences/casana-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/casana-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/casana/data-license/casana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/casana-data-license.yml
created: '2026-07-17'
description: Casana (Casana Care) is a Rochester, New York digital-health company building passive, in-home remote patient monitoring hardware. Its flagship Smart Seat (formerly the Heart Seat) is a toilet-seat replacement that captures vital signs — heart rate, heart-rate variability, blood-oxygen (SpO2), respiration rate, blood-pressure insights, and sit-to-stand power — during normal bathroom use, with no wearables, no daily charging, and explicitly no camera or microphone. Readings sync to companion iOS, Android, and web apps for patients, families, and caregivers. The company operates in the digital health, remote patient monitoring, and connected medical-device space and is backed by General Catalyst and Kaiser Permanente. As of this profile Casana publishes a consumer product, companion apps, and legal/privacy pages, but no public developer program, API, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/casana.png
layout: provider
modified: '2026-07-18'
name: Casana
nav: Providers
network: true
overview: 'Casana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Remote Patient Monitoring, and Vital Signs.


  Casana''s developer surface includes support, pricing, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/casana/casana-2026-07-25T204710.png
security:
- kind: domain-security
  name: Casana Domain Security
  slug: casana-domain-security
  summary_line: DMARC
slug: casana
tags:
- Company
- Healthcare
- Digital Health
- Remote Patient Monitoring
- Vital Signs
- Cardiovascular
- Connected Medical Devices
- Consumer Health
website: https://casanacare.com/
---
