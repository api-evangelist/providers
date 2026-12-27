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
  href: https://artifacts.apis.io/burnbot/security/burnbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/burnbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://burnbot.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://burnbot.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://burnbot.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://burnbot.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://burnbot.com/careers
created: '2026-07-17'
description: Burnbot is a wildfire mitigation and fuels management company that builds autonomous, remotely-operated machines and delivers field services to reduce hazardous vegetation and conduct controlled, precision fuel-reduction burns. Its equipment operates in steep, remote, and hazardous terrain around the clock in most weather conditions, cutting fuel loads without disturbing healthy vegetation or compacting soil, and is used across fire hazard mitigation, systematic fuels management, and timber operations. Burnbot works with utilities, transportation agencies, land managers, and tribal governments including PG&E, Caltrans, the U.S. Forest Service, and CAL FIRE. Burnbot was surfaced as a portfolio company of DCVC and added to the API Evangelist network. It is a hardware and field-services company with no public developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/burnbot.png
layout: provider
modified: '2026-07-18'
name: Burnbot
nav: Providers
network: true
overview: 'Burnbot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wildfire Mitigation, Fuels Management, Robotics, and Autonomous Machines.


  Burnbot''s developer surface includes support and 5 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/burnbot/burnbot-2026-07-25T204110.png
security:
- kind: domain-security
  name: Burnbot Domain Security
  slug: burnbot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: burnbot
tags:
- Company
- Wildfire Mitigation
- Fuels Management
- Robotics
- Autonomous Machines
- Climate
- Forestry
- Timber Operations
- Field Service Management
website: https://burnbot.com
---
