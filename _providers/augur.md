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
  href: https://artifacts.apis.io/augur/security/augur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://augur.io/
created: '2026-07-17'
description: Augur, Inc. was a Boulder, Colorado startup (founded 2012) that offered a cross-device attribution API using machine learning to recognize a unique device and its owner across laptops, phones, and tablets without relying on cookies, serving ad-tech and security customers to personalize experiences and improve conversion. Techstars-backed (also iGan Partners and Right Side Capital), Augur raised roughly $1.16M before being acquired by Wunderkind (formerly Bounce Exchange / BounceX) on 2017-05-04. The augur.io domain no longer resolves to a live product origin (Cloudflare edge returns HTTP 522) and no developer portal, API reference, or SDKs remain publicly reachable, so this profile is retained as an inactive/acquired historical record rather than a live API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/augur.png
layout: provider
modified: '2026-07-18'
name: Augur
nav: Providers
network: true
overview: Augur is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Attribution, Cross-Device, AdTech, and Device Recognition.
random_paper: 28
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/augur/augur-2026-10-11T181121.png
security:
- kind: domain-security
  name: Augur Domain Security
  slug: augur-domain-security
  summary_line: TLSv1.3 · DMARC
slug: augur
tags:
- Company
- Attribution
- Cross-Device
- AdTech
- Device Recognition
- Machine Learning
- Acquired
website: https://augur.io/
---
