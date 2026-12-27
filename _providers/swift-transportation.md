---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Knight-Swift Transportation supports EDI integration for freight tendering, shipment tracking, and invoicing. Trading partners can submit load tenders (EDI 204), receive responses (EDI 990), get shipm
  name: Knight-Swift EDI Integration
  slug: knight-swift-edi
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/swift-transportation/plans/swift-transportation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swift-transportation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swift-transportation/rate-limits/swift-transportation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swift-transportation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swift-transportation/finops/swift-transportation-finops.yml
  title: ''
  type: FinOps
  url: finops/swift-transportation-finops.yml
- group: auth
  href: https://artifacts.apis.io/swift-transportation/security/swift-transportation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swift-transportation-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swift-transportation
- group: company
  title: ''
  type: Website
  url: https://knight-swift.com
- group: company
  title: ''
  type: Website
  url: https://www.knighttrans.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.knight-swift.com/overview/default.aspx
- group: company
  title: ''
  type: Careers
  url: https://www.knighttrans.com/careers/
- group: start
  title: ''
  type: CustomerPortal
  url: https://www.knighttrans.com/shipping/
- group: other
  title: ''
  type: LoadBoard
  url: https://www.swifttrans.com/services/swift-logistics
- group: start
  title: ''
  type: DriverPortal
  url: https://www.knighttrans.com/driving/
- group: company
  title: ''
  type: Blog
  url: https://www.knighttrans.com/feed/
created: '2026-03-24'
description: Swift Transportation, now operating as Knight-Swift Transportation Holdings (KNX), is the largest full truckload motor carrier in North America. The company provides truckload, LTL, logistics, and intermodal transportation services across the US, Mexico, and Canada. Technology integration is primarily through EDI for freight tendering, shipment status, and invoicing workflows with trading partners and shippers.
finops:
- has_sources: false
  method: generated
  name: Swift Transportation Finops
  primary_unit: request
  service_category: API
  slug: swift-transportation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swift-transportation.png
layout: provider
modified: '2026-05-03'
name: Swift Transportation
nav: Providers
network: true
overview: 'Swift Transportation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include EDI, Freight, Logistics, Transportation, and Truckload.


  Swift Transportation''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Swift Transportation Plans Pricing
  plan_count: 3
  slug: swift-transportation-plans-pricing
press:
- date: ''
  title: Announcements Archives
  url: https://www.knighttrans.com/knight-life/category/announcements/
- date: ''
  title: AI Provides a Predictive Edge for Fleet Maintenance - TT
  url: https://www.ttnews.com/articles/ai-predictive-fleet-maintenance
- date: ''
  title: Knight-Swift Transportation Implements Netradyne's ...
  url: https://www.businesswire.com/news/home/20250403264641/en/Knight-Swift-Transportation-Implements-Netradynes-Advanced-Artificial-Intelligence-for-Enhanced-Fleet-Safety
- date: ''
  title: Knight-Swift Transportation Implements Netradyne's ...
  url: https://www.nasdaq.com/press-release/knight-swift-transportation-implements-netradynes-advanced-artificial-intelligence
- date: ''
  title: Swift Transportation
  url: https://www.facebook.com/DriveSwift/posts/we-are-thrilled-to-announce-swift-transportations-partnership-with-netradyneat-k/1082165473940179/
random_paper: 26
rate_limits:
- limit_count: 5
  name: Swift Transportation Rate Limits
  slug: swift-transportation-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swift-transportation/swift-transportation-2026-06-20T194806.png
security:
- kind: domain-security
  name: Swift Transportation Domain Security
  slug: swift-transportation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: swift-transportation
tags:
- EDI
- Freight
- Logistics
- Transportation
- Truckload
- Fortune 1000
website: https://knight-swift.com
---
