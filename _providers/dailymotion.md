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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dailymotion Developer API
  name: Dailymotion
  slug: dailymotion
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/dailymotion/security/dailymotion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dailymotion-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dailymotion/security/dailymotion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dailymotion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer.dailymotion.com/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  title: ''
  type: Webhooks
  url: https://developers.dailymotion.com/docs/webhooks
created: '2026-05-28'
description: Dailymotion Developer API
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dailymotion.png
layout: provider
modified: '2026-05-30'
name: Dailymotion
nav: Providers
network: true
overview: Dailymotion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video and Public APIs.
random_paper: 33
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 7.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.86
  coverage:
    artifact_dirs: 4
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 16.7
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dailymotion/dailymotion-2026-06-20T175448.png
security:
- kind: domain-security
  name: Dailymotion Domain Security
  slug: dailymotion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dailymotion Vulnerability Disclosure
  slug: dailymotion-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dailymotion
tags:
- Video
- Public APIs
website: https://developer.dailymotion.com/
---
