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
- group: other
  href: https://artifacts.apis.io/byd/hosts/byd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/byd-hosts.yml
- group: build
  href: https://artifacts.apis.io/byd/integrations/byd-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/byd-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.byd.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.byd.com/us/legal/privacy
- group: auth
  href: https://artifacts.apis.io/byd/security/byd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/byd-domain-security.yml
coverage:
  detail: BYD does not publish a public developer program or API surface.
  evidence:
  - status: 200
    url: https://www.byd.com
  reason: tenant-only
  state: none
created: '2026-07-17'
description: BYD Company Ltd. is a Chinese multinational manufacturing conglomerate headquartered in Shenzhen, founded in 1995 by Wang Chuanfu and publicly listed in Hong Kong (1211) and Shenzhen (002594). Originally a rechargeable-battery maker, BYD has grown into one of the world's largest producers of new-energy vehicles (battery-electric and plug-in hybrid cars, buses, and trucks), power batteries (including the Blade Battery), consumer and automotive electronics, rail transit systems (SkyRail/SkyShuttle), forklifts, and solar and energy-storage products. It was surfaced as a portfolio company of HSG and added to the API Evangelist network for enrichment; BYD is a hardware and manufacturing company and does not publish a public developer or API program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/byd.png
layout: provider
modified: '2026-07-18'
name: BYD
nav: Providers
network: true
overview: BYD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Electric Vehicles, Automotive, and Batteries.
random_paper: 39
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 5.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/byd/byd-2026-07-25T204136.png
security:
- kind: domain-security
  name: BYD Domain Security
  slug: byd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: byd
tags:
- Company
- Technology
- Electric Vehicles
- Automotive
- Batteries
- Energy Storage
- Electronics
- Manufacturing
- Rail Transit
website: https://www.byd.com
---
