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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/apx/security/apx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apx.group
- group: company
  title: ''
  type: Blog
  url: https://apx.group/blog/
- group: operate
  title: ''
  type: Support
  url: https://apx.group/contactus/
- group: start
  title: ''
  type: Login
  url: https://apxapp.tech/#/login
created: '2026-07-17'
description: APX (APX Logistics Solutions) is a Southeast Asian less-than-truckload (LTL) digital logistics platform headquartered in Bangkok, with operations in Thailand, Malaysia, and Singapore. It positions itself as the region's first LTL digital logistics provider, offering domestic and cross-border shipping, international sea and air freight, customs brokerage, warehousing and distribution, project logistics, and heavy-lift/breakbulk services. Its proprietary technology platform provides online shipment booking, real-time tracking with ETA notifications, digital proof-of-delivery, AI-assisted route optimization, a driver app, and analytics dashboards including CO2/ESG reporting. APX is a portfolio company of 500 Global and was added to the API Evangelist network as a stub for enrichment. As of this enrichment pass APX publishes no first-party public developer API, SDKs, or developer portal; shipment tracking is currently integrable only via third-party aggregators.
image: https://apx.group/wp-content/uploads/2024/08/cropped-APX-master-logo-scaled-1.webp
layout: provider
modified: '2026-07-18'
name: APX
nav: Providers
network: true
overview: 'APX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Shipping, Freight, and Supply Chain.


  APX''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 7.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apx/apx-2026-07-25T200948.png
security:
- kind: domain-security
  name: APX Domain Security
  slug: apx-domain-security
  summary_line: TLSv1.2 · DMARC
slug: apx
tags:
- Company
- Logistics
- Shipping
- Freight
- Supply Chain
- Southeast Asia
- Transportation
- Customs
- Warehousing
website: https://apx.group
---
