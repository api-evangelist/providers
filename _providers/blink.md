---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Blink Charging Agentic Access
  operation_count: 3
  slug: blink-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.blinknetwork.com/map/v1
  baseurl_source: declared
  description: Geo-radius search for Blink charging station locations.
  name: Blink Charging Locations API
  slug: blink-locations-api
- baseURL: https://api.blinknetwork.com/map/v1
  baseurl_source: declared
  description: Name-based search for Blink charging station locations.
  name: Blink Charging Search API
  slug: blink-search-api
- baseURL: https://api.blinknetwork.com/map/v1
  baseurl_source: declared
  description: Live status lookup for a single Blink charging location.
  name: Blink Charging Status API
  slug: blink-status-api
artifact_total: 10
collections:
- collection_type: open
  name: Blink Charging & Status API (BlinkMap API) Locations API
  slug: open-blink-locations-api
- collection_type: open
  name: Blink Charging & Status API (BlinkMap API) Locations Search API
  slug: open-blink-search-api
- collection_type: open
  name: Blink Charging & API (BlinkMap API) Locations Status API
  slug: open-blink-status-api
common:
- group: other
  href: https://artifacts.apis.io/blink/capabilities/blink-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/blink-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blink/agentic-access/blink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blink-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blink/security/blink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blink-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blink/authentication/blink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blink-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blinkcharging
- group: company
  title: ''
  type: Website
  url: https://blinkcharging.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blinkcharging
- group: docs
  title: ''
  type: Documentation
  url: https://prod.blinknetwork.com/developer.html
- group: company
  title: ''
  type: News
  url: https://blinkcharging.com/news/blink-and-presto-announce-strategic-collaboration-to-provide-advanced-tools-for-ev-fleet-charging
- group: company
  title: ''
  type: News
  url: https://blinkcharging.com/news/hubject-teams-with-blink-charging-to-further-expand-intercharge-network-across-north-america
- group: company
  title: ''
  type: Blog
  url: https://blinkcharging.com/blog
created: '2026-07-03'
description: Blink Charging Co. (Nasdaq BLNK) operates the Blink Network of Level 2 and DC Fast electric vehicle chargers across North America and Europe, alongside brands acquired via SemaConnect, Blue Corner, BlueLA, and Envoy. Blink's charger hardware (Series 7/8/9) is OCPP 2.0.1 certified for CSMS interoperability, and in 2025 Blink joined Hubject's Intercharge eRoaming platform as a charge point operator using the OCPI protocol so third-party e-mobility service providers can route drivers and billing to Blink stations. Blink also runs a gated BlinkMap API developer program (station locations, hours, and live network status) and a Blink Fleet platform that partners such as Presto and BetterFleet integrate with via API for fleet charging, sessions, and billing. None of these programs currently publish a full public self-serve API reference; access requires signing up directly with Blink.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blink.png
layout: provider
modified: '2026-07-25'
name: Blink Charging
nav: Providers
network: true
overview: 'Blink Charging publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Locations API, Search API, and Status API. Tagged areas include EV Charging, Electric Vehicles, Charging Stations, OCPI, and OCPP.


  The Blink Charging catalog on APIs.io includes 1 Spectral governance ruleset.


  Blink Charging''s developer surface includes authentication, documentation, product news, engineering blog, and 7 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Blink Charging API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: blink-rules
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 20.4
      score: 5.0
      weight: 0.15
    base: 12.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 19.0
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 10.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/blink/blink-2026-07-25T203318.png
security:
- kind: authentication
  name: Blink Charging Authentication
  slug: blink-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Blink Charging Domain Security
  slug: blink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blink
tags:
- EV Charging
- Electric Vehicles
- Charging Stations
- OCPI
- OCPP
- Fleet Management
- Roaming
- DC Fast Charging
website: https://blinkcharging.com
---
