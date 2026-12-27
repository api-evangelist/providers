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
  href: https://artifacts.apis.io/s3-graphics/security/s3-graphics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/s3-graphics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.s3graphics.com
coverage:
  checked: '2026-08-04'
  detail: Legacy GPU/graphics hardware company; live site is a marketing and driver-download page with no web API, SDK, or developer platform.
  migrated: true
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: S3 Graphics, Inc. is a legacy graphics, video, and multimedia accelerator company known for its GPU architectures (Savage, Chrome and DeltaChrome, plus the earlier ViRGE and Trio chipsets) and its display drivers. Originally founded as S3 Incorporated in 1989, the graphics business later operated as S3 Graphics under VIA and HTC ownership. Its public web presence is a legacy marketing and driver-download site (still Flash/Ruffle based); it exposes no modern web API, SDK, or developer platform. The historical "Developers" area was a hardware developer-relations channel offering GPU sample cards during the DeltaChrome era, not a programmatic API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/s3-graphics.png
layout: provider
modified: '2026-07-21'
name: S3 Graphics
nav: Providers
network: true
overview: S3 Graphics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Graphics, GPU, Semiconductors, and Hardware.
random_paper: 20
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
  coverage:
    artifact_dirs: 3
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
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/s3-graphics/s3-graphics-2026-09-02T154227.png
security:
- kind: domain-security
  name: S3 Graphics Domain Security
  slug: s3-graphics-domain-security
  summary_line: TLSv1.3
slug: s3-graphics
tags:
- Company
- Graphics
- GPU
- Semiconductors
- Hardware
- Drivers
- Legacy
website: https://www.s3graphics.com
---
