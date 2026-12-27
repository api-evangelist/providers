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
- group: company
  title: ''
  type: Website
  url: https://tripp.com
- group: operate
  title: ''
  type: Support
  url: https://help.tripp.com
- group: auth
  href: https://artifacts.apis.io/tripp/security/tripp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripp-domain-security.yml
created: '2026-07-17'
description: TRIPP is a digital mental-wellness company whose consumer app delivers immersive, interactive meditation, breathwork and mood-management experiences across virtual-reality headsets (including Meta Quest and PlayStation VR) and mobile devices. It blends guided sessions, generative visuals, spatial audio and gamified "trips" to help people manage stress, focus, mood and sleep. Tripp is backed by Mayfield. As of this enrichment pass Tripp operates a consumer-facing application and an Intercom-powered help center but publishes no public developer API, SDK, or documentation portal; its web properties sit behind a bot-mitigation (captcha) wall, so no OpenAPI, llms.txt, or /.well-known discovery documents were retrievable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tripp.png
layout: provider
modified: '2026-07-21'
name: Tripp
nav: Providers
network: true
overview: 'Tripp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wellness, Mental Health, Meditation, and Virtual Reality.


  Tripp''s developer surface includes support and 2 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.49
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tripp/tripp-2026-09-02T164254.png
security:
- kind: domain-security
  name: Tripp Domain Security
  slug: tripp-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tripp
tags:
- Company
- Wellness
- Mental Health
- Meditation
- Virtual Reality
- Consumer App
- Mobile
website: https://tripp.com
---
