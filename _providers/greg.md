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
  href: https://artifacts.apis.io/greg/security/greg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greg.app/
- group: company
  title: ''
  type: Blog
  url: https://greg.app/blog/
- group: operate
  title: ''
  type: Support
  url: https://greg.app/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greg.app/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://greg.app/terms/
- group: commercial
  href: https://artifacts.apis.io/greg/terms/greg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greg/privacy/greg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greg-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greg/eligibility/greg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greg-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/greg/ai-preferences/greg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/greg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/greg/data-license/greg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/greg-data-license.yml
created: '2026-07-17'
description: Greg is a consumer mobile application for plant identification and care, available on iOS and Android. Users photograph a plant to identify it in seconds and receive smart, personalized care guidance — watering schedules, light and soil recommendations, and reminders — alongside a community of plant enthusiasts, care articles, and a plant directory. Greg is an Index Ventures portfolio company in the AI/ML space, applying computer-vision plant recognition. It is a consumer app and does not currently publish a developer API, SDK, or developer portal.
image: https://media.greg.app/static/plantx-website-assets/home/Greg_App_PlantVision.png
layout: provider
modified: '2026-07-19'
name: Greg
nav: Providers
network: true
overview: 'Greg is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Plants, Plant Care, and Gardening.


  Greg''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greg/greg-2026-07-25T220318.png
security:
- kind: domain-security
  name: Greg Domain Security
  slug: greg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greg
tags:
- Company
- Artificial Intelligence
- Plants
- Plant Care
- Gardening
- Plant Identification
- Computer Vision
- Mobile App
- Consumer
website: https://greg.app/
---
