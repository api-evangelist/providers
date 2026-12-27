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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/blueflite/security/blueflite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueflite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blueflite.com/
- group: company
  title: ''
  type: Blog
  url: https://www.blueflite.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blueflite.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blueflite.com/terms-conditions/
- group: commercial
  href: https://artifacts.apis.io/blueflite/terms/blueflite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blueflite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blueflite/privacy/blueflite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blueflite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blueflite/eligibility/blueflite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blueflite-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/blueflite/data-license/blueflite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blueflite-data-license.yml
created: '2026-07-17'
description: blueflite is a Techstars-backed unmanned aircraft systems (UAS) company that designs and manufactures autonomous cargo and delivery drones built on its SLATE platform for all-weather, time-sensitive logistics. Its aircraft target last-mile shipping and medical or life-saving delivery (such as defibrillators and emergency supplies), and the company complements the hardware with blueDelivery (a consumer ordering app), blueDigital (a cloud productivity tool), and blueControl, alongside drone consulting, engineering, and project services. blueflite is on the FAA Section 44807 approved UAS list and holds FCC conditional approval, and was founded by Frank Noppel and James McClearen. No public developer or API surface is currently published.
image: https://www.blueflite.com/wp-content/uploads/2021/09/footer-logo-1.png
layout: provider
modified: '2026-07-18'
name: blueflite
nav: Providers
network: true
overview: 'blueflite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, UAS, Logistics, and Delivery.


  blueflite''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 36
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
    artifact_dirs: 10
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
screenshot: https://apis.io/screenshots/blueflite/blueflite-2026-07-25T203456.png
security:
- kind: domain-security
  name: blueflite Domain Security
  slug: blueflite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blueflite
tags:
- Company
- Drones
- UAS
- Logistics
- Delivery
- Aerospace
- Autonomous Vehicles
- Medical Delivery
- Last Mile Delivery
website: https://blueflite.com/
---
