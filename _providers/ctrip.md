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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Partner-gated B2B travel distribution API documented at openapi.ctrip.com
  name: Ctrip Open Platform
  slug: ctrip-open-platform
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ctrip/llms/ctrip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ctrip-llms.txt
- group: other
  href: https://artifacts.apis.io/ctrip/hosts/ctrip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ctrip-hosts.yml
- group: other
  href: https://artifacts.apis.io/ctrip/vendors/ctrip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ctrip-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ctrip/security/ctrip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctrip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ctrip.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openapi.ctrip.com/
- group: docs
  title: ''
  type: Documentation
  url: https://connect.trip.com/doc/trip
coverage:
  checked: '2026-12-08'
  detail: Developer portal requires partner login, no public baseURL or OpenAPI spec is accessible.
  evidence:
  - status: 200
    url: https://openapi.ctrip.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: 'Ctrip (Ctrip.com International / Trip.com Group, NASDAQ: TCOM) is one of the world''s largest online travel agencies, founded in 1999 and headquartered in Shanghai, China. Its consumer platform sells hotels, flights, train tickets, car rentals, tours, cruises, and travel packages across China and internationally, and the broader Trip.com Group also operates the Trip.com, Qunar, and Skyscanner brands. Ctrip exposes partner and B2B travel-distribution capabilities through the Ctrip Open Platform (openapi.ctrip.com), the Trip.com Group open platform (connect.trip.com), and a corporate-travel developer platform (ctripbiz). These developer surfaces are partner-gated and largely account-restricted; no public OpenAPI or first-party SDK has been discovered for this profile.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ctrip.png
layout: provider
modified: '2026-07-18'
name: Ctrip
nav: Providers
network: true
overview: 'Ctrip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Technology, Travel, Online Travel Agency, and Hotels.


  Ctrip''s developer surface includes documentation and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 10.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ctrip/ctrip-2026-07-25T210858.png
security:
- kind: domain-security
  name: Ctrip Domain Security
  slug: ctrip-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: ctrip
tags:
- Company
- Consumer Technology
- Travel
- Online Travel Agency
- Hotels
- Flights
- Trip.com Group
- China
website: https://www.ctrip.com/
---
