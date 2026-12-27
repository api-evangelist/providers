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
  href: https://artifacts.apis.io/pyka/security/pyka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flypyka.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flypyka.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://flypyka.com/about-us
- group: other
  href: https://artifacts.apis.io/pyka/privacy/pyka-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pyka-privacy-policy.yml
created: '2026-07-17'
description: Pyka is an Alameda, California company that designs and manufactures large, dual-use heavy-lift autonomous electric aircraft for commercial and defense operations. Its flagship products are the Pelican 2 autonomous crop-protection aircraft for aerial application and the DropShip long-range heavy-lift cargo UAS. Pyka builds a fully integrated, vertically owned autonomy stack — an Autonomy Engine (real-time OS, sensor fusion, flight control, and path planning), a Mission Control operator suite (simulation, communications, and operator interface), and custom aerospace-grade hardware. The company is backed by DCVC and Obvious Ventures. Pyka does not currently publish a public developer API, SDK, or developer portal; this profile captures its public web and domain-security footprint. Surfaced via VC portfolio enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pyka.png
layout: provider
modified: '2026-07-20'
name: Pyka
nav: Providers
network: true
overview: Pyka is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Aircraft, Drones, Aerospace, and Agriculture.
random_paper: 37
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.17
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pyka/pyka-2026-09-02T152356.png
security:
- kind: domain-security
  name: Pyka Domain Security
  slug: pyka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pyka
tags:
- Company
- Autonomous Aircraft
- Drones
- Aerospace
- Agriculture
- Logistics
- Defense
- Robotics
- Electric Aviation
website: https://flypyka.com
---
