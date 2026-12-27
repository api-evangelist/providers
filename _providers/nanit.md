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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.nanit.com/blogs/parent-confidently
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nanit.com/blogs/parent-confidently.atom
- group: auth
  href: https://artifacts.apis.io/nanit/security/nanit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nanit.com
- group: operate
  title: ''
  type: Support
  url: https://support.nanit.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nanit.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nanit.com/policies/terms-of-service
- group: other
  href: https://artifacts.apis.io/nanit/privacy/nanit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nanit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nanit/eligibility/nanit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nanit-eligibility.yml
created: '2026-07-17'
description: Nanit is a consumer smart baby-monitoring company whose camera-based system tracks infant sleep patterns, monitors breathing motion through wearable Breathing Wear, and sends real-time safety notifications to parents. Its products pair 1080p HD video with computer-vision analytics, alongside a companion mobile app, sound machines, and sleep-guidance content, sold direct-to-consumer as hardware plus app subscriptions. As of this enrichment pass Nanit publishes no public developer API, SDK, CLI, or webhook surface for third-party integration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nanit.png
layout: provider
modified: '2026-10-06'
name: Nanit
nav: Providers
network: true
overview: 'Nanit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Baby Monitor, Smart Home, and IoT.


  Nanit''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nanit/nanit-2026-08-07T184617.png
security:
- kind: domain-security
  name: Nanit Domain Security
  slug: nanit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nanit
tags:
- Company
- Consumer
- Baby Monitor
- Smart Home
- IoT
- Sleep Tracking
- Connected Devices
- Computer Vision
- Parenting
website: https://www.nanit.com
---
