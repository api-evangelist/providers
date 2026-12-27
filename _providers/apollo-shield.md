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
  href: https://artifacts.apis.io/apollo-shield/security/apollo-shield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apollo-shield-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apolloshield.com/
created: '2026-07-17'
description: 'ApolloShield develops counter-drone (counter-UAS / cUAS) systems that detect, classify, and neutralize unauthorized aerial threats. Its product suite spans RF detection sensors (omnidirectional Omni RF Sensor up to 1.5 km and directional sensors 2-5 km with triangulation), active-defense jammers (portable RF Gun under 4 kg, stationary, mobile, and vehicle-mounted RF Jammers), the integrated RF Sense&Block system, a CUAS vehicle, and a centralized Command Center that manages sensors and issues real-time alerts via SMS, email, and API. The platform uses AI-assisted RF fingerprinting to identify drone communications and can force unauthorized drones to return home. Command Center runs on-premise or cloud-based. Note: jammers cannot be sold in the United States except to federal government entities and require regulatory compliance in other jurisdictions. ApolloShield exposes no public developer API, documentation, SDK, or portal today; the only programmatic surface referenced
  is outbound Command Center alert delivery. Surfaced as a portfolio company of Partech.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apollo-shield.png
layout: provider
modified: '2026-07-17'
name: Apollo Shield
nav: Providers
network: true
overview: Apollo Shield is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Counter-Drone, Counter-UAS, Drone Detection, and Airspace Security.
random_paper: 5
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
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
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apollo-shield/apollo-shield-2026-07-25T200752.png
security:
- kind: domain-security
  name: Apollo Shield Domain Security
  slug: apollo-shield-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apollo-shield
tags:
- Company
- Counter-Drone
- Counter-UAS
- Drone Detection
- Airspace Security
- Physical Security
- Defense Technology
- RF Sensors
website: https://www.apolloshield.com/
---
