---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.aerodome.com'', ''status'': 308, ''note'': ''declared website redirects to https://www.flocksafety.com/products/flock-dfr — a different registrable domain (aerodome.com -> flocksafety.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/aerodome/security/aerodome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aerodome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aerodome.com
created: '2026-07-17'
description: Aerodome was a Drone-as-First-Responder (DFR) company founded in 2023 by former California police officer Rahul Sidhu (CEO) and Kenaniah Cerny (Chief Architect). It built a fully integrated, automated, and remotely operated software platform that let public-safety agencies dispatch autonomous drones directly from 911 calls, pairing DJI drone hardware, robotic battery-swap docking nests, and radar with Aerodome DFR software featuring augmented-reality street overlays, automated flight operations, computer-aided-dispatch integration, and live airspace awareness. The company reported average 86-second response times to 911 calls. Backed by a16z, CRV, and 2048 Ventures across a seed (Oct 2023) and $21.5M Series A (May 2024), Aerodome was acquired by Flock Safety in October 2024 for over $300 million; its technology and software now ship as the Flock Safety "Flock DFR" product line, and the aerodome.com domain redirects to that product page.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aerodome.png
layout: provider
modified: '2026-07-17'
name: Aerodome
nav: Providers
network: true
overview: Aerodome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Drone as First Responder, Public Safety, and Law Enforcement.
random_paper: 4
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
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
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aerodome/aerodome-2026-07-25T181724.png
security:
- kind: domain-security
  name: Aerodome Domain Security
  slug: aerodome-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: aerodome
tags:
- Company
- Drones
- Drone as First Responder
- Public Safety
- Law Enforcement
- Emergency Response
- Defense Tech
- Aerial Intelligence
- Autonomous Systems
website: https://www.aerodome.com
---
