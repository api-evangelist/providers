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
  href: https://artifacts.apis.io/perch/security/perch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.catapult.com/perch
- group: operate
  title: ''
  type: Support
  url: https://www.catapult.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.catapult.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.catapult.com/learning-library
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.catapult.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.catapult.com/standard-terms
- group: agent
  href: https://artifacts.apis.io/perch/well-known/perch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perch-well-known.yml
- group: other
  href: https://artifacts.apis.io/perch/privacy/perch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/perch-privacy-policy.yml
created: '2026-07-17'
description: Perch is a computer-vision weight-room performance monitoring system that captures athlete movement — velocity-based training, jump testing, and strength programming — from 3D cameras mounted on the rack, without wearables or tethers. Spun out of MIT and backed by SoftBank Vision Fund and Techstars, Perch was acquired by sports-technology company Catapult; the perch.fit domain now 301-redirects to catapult.com/perch, where the product is sold and supported as part of Catapult's athlete-monitoring suite. Perch exposes no public API, developer portal, SDK, or machine-readable API specification — this profile is retained as an identity record for the acquired brand.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/perch.png
layout: provider
modified: '2026-07-20'
name: Perch
nav: Providers
network: true
overview: 'Perch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Sports Technology, Athlete Monitoring, and Computer Vision.


  Perch''s developer surface includes support, pricing, engineering blog, and 6 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.34
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 12.3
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
screenshot: https://apis.io/screenshots/perch/perch-2026-09-02T151042.png
security:
- kind: domain-security
  name: Perch Domain Security
  slug: perch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: perch
tags:
- Company
- Consumer
- Sports Technology
- Athlete Monitoring
- Computer Vision
- Fitness
- Strength Training
- Acquired
- Sports
- Analytics
- Video Analysis
website: https://www.catapult.com/perch
---
