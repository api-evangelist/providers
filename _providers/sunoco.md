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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/sunoco/well-known/sunoco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sunoco-well-known.yml
- group: other
  href: https://artifacts.apis.io/sunoco/hosts/sunoco-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sunoco-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sunoco.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sunoco.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/sunoco/security/sunoco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunoco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sunoco.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.sunocolp.com
- group: company
  title: ''
  type: News
  url: https://www.sunocolp.com/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sunoco
- group: other
  title: ''
  type: ParentCompany
  url: https://www.energytransfer.com
- group: other
  title: ''
  type: StockTicker
  url: ''
- group: other
  title: ''
  type: BusinessSegments
  url: ''
- group: other
  title: ''
  type: Acquisitions
  url: ''
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://shop.sunoco.com/mcp
  - status: 200
    url: https://www.sunoco.com
  reason: no-developer-program
  state: none
created: '2026-05-03'
description: 'Sunoco LP (NYSE: SUN) is a master limited partnership and the premier independent fuel distributor in the United States, distributing over 15 billion gallons of fuel annually to approximately 11,000 Sunoco and partner-branded retail locations and operating more than 160 terminals. Sunoco LP is affiliated with Energy Transfer (parent of Sunoco GP, the general partner). On November 3, 2025 Sunoco closed its $9.1 billion acquisition of Parkland Corporation (announced May 5, 2025), creating SunocoCorp LLC, which began trading on the NYSE under ticker "SUNC". The Parkland acquisition substantially expands Sunoco''s footprint into Canada and additional international markets, adding Parkland''s refining, retail, and commercial fuels businesses to Sunoco''s North American distribution network.'
features:
- description: Customer loyalty program offering per-gallon fuel discounts and points on convenience-store purchases at participating Sunoco locations.
  name: Sunoco Go Rewards
- description: In-app mobile payment for fueling at the pump at participating Sunoco locations.
  name: Sunoco Pay
- description: High-performance racing fuels distributed through dealers and at trackside; Sunoco is the Official Fuel of NASCAR.
  name: Sunoco Race Fuels
- description: Web and app locator for Sunoco-branded retail outlets, including 94-octane availability.
  name: Station Locator
- description: Program enabling independent retailers to operate as Sunoco-branded sites under Brand and Image Solutions.
  name: Branded Distributor Program
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunoco.png
integrations:
- description: Energy Transfer is the parent of Sunoco GP, the general partner of Sunoco LP, and an integrated midstream relationship for pipeline and terminal logistics.
  name: Energy Transfer
- description: Acquired November 3, 2025 in a $9.1 billion transaction; adds Parkland's Canadian and international retail, commercial, and refining footprint to Sunoco.
  name: Parkland Corporation
- description: Sunoco is the Official Fuel of NASCAR; supplies race fuel across the major NASCAR series.
  name: NASCAR
layout: provider
modified: '2026-05-23'
name: Sunoco LP
nav: Providers
network: true
overview: 'Sunoco LP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Fuel, Fuel Distribution, Convenience Stores, and Midstream.


  Sunoco LP''s developer surface includes product news, authentication, and 8 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    base: 12.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.4
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunoco/sunoco-2026-09-02T161145.png
security:
- kind: domain-security
  name: Sunoco LP Domain Security
  slug: sunoco-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sunoco
tags:
- Energy
- Fuel
- Fuel Distribution
- Convenience Stores
- Midstream
- Pipelines
- Terminal
- Retail
use_cases:
- description: Wholesale supply of motor fuels to approximately 11,000 branded and partner-branded retail outlets.
  name: Retail Fuel Distribution
- description: Bulk fuel supply to commercial fleets, construction, agriculture, marine, and industrial customers.
  name: Commercial and Fleet Fueling
- description: Midstream movement and storage of refined products through owned pipelines and a network of over 160 terminals.
  name: Pipeline and Terminal Logistics
- description: Image, signage, payment, and loyalty programs supporting Sunoco-branded site operators.
  name: Branded Retail Operations
- description: Production and distribution of specialty high-octane racing fuels including NASCAR.
  name: Racing Fuels Supply
website: https://www.sunoco.com
---
