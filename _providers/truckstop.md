---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-12'
api_count: 8
apis:
- description: REST API for posting, updating, refreshing, and deleting loads on the Truckstop load board. Includes Load Boost for promoted visibility, pause/unpause for BIN loads, and tender management for booked l
  name: Truckstop Load Management API
  slug: truckstop-load-management-api
- description: API for carriers and brokers to search available loads on the Truckstop load board with filtering, sorting, and bulk detail retrieval.
  name: Truckstop Load Search API
  slug: truckstop-load-search-api
- description: API for managing carrier networks, including bulk add/update/remove by DOT number, preferred carrier lists, carrier groups, compliance status access, and carrier search within groups.
  name: Truckstop Carrier Network API
  slug: truckstop-carrier-network-api
- description: API for accessing predictive rate data including booked rate estimates and trendlines over 4-week and 36-month periods, posted rate estimates, and rate crowdsourcing submissions.
  name: Truckstop Rate Insights API
  slug: truckstop-rate-insights-api
- description: API for carrier risk analysis including single and multiple carrier risk reports by MC/DOT number, search by email or phone, RMIS certification status queries, and monitored carrier list management.
  name: Truckstop Risk Factor API
  slug: truckstop-risk-factor-api
- description: API for posting trucks with equipment options, searching posted trucks, viewing truck details individually and in bulk, deleting trucks, and accessing Hot Prospects hidden capacity search.
  name: Truckstop Truck Management API
  slug: truckstop-truck-management-api
- description: API for managing freight-related documents associated with loads and transactions on the Truckstop platform.
  name: Truckstop Document API
  slug: truckstop-document-api
- description: API for retrieving booked load details by Load ID, tender details by Tender ID, CSV exports of booked loads, and tenders by account for freight payment processing.
  name: Truckstop Booked Rates API
  slug: truckstop-booked-rates-api
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/truckstop/security/truckstop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truckstop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truckstop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.truckstop.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/truckstop
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truckstop/
- group: company
  title: ''
  type: Blog
  url: https://truckstop.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://truckstop.com/product/load-board/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.truckstop.com/
- group: other
  title: ''
  type: X
  url: https://x.com/trckstopdotcom
- group: commercial
  href: https://artifacts.apis.io/truckstop/plans/truckstop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truckstop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truckstop/rate-limits/truckstop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truckstop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truckstop/finops/truckstop-finops.yml
  title: ''
  type: FinOps
  url: finops/truckstop-finops.yml
created: '2026-06-13'
description: Truckstop is a freight marketplace and load board platform offering a REST API for managing load postings, carrier searches, rate negotiation, and freight payment processing. The platform serves shippers, brokers, and carriers with tools for truck and lane searching, rate insights, carrier compliance monitoring, tender management, risk factor analysis, and document management. Founded in 1995 as the first load board on the internet, Truckstop provides API integrations requiring a signed Systems Integration Agreement (SIA) and supports both Resource Owner Password and Authorization Code OAuth 2.0 flows.
finops:
- has_sources: false
  method: generated
  name: Truckstop Finops
  primary_unit: ''
  service_category: ''
  slug: truckstop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truckstop.png
layout: provider
modified: '2026-06-13'
name: Truckstop
nav: Providers
network: true
overview: 'Truckstop is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Load Management API, and 7 more. Tagged areas include Freight, Load Board, Trucking, Logistics, and Freight Marketplace.


  Truckstop''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Truckstop Plans Pricing
  plan_count: 13
  slug: truckstop-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Truckstop Rate Limits
  slug: truckstop-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.06
      facet: regulatory
      mean: 20.4
      score: 0.0
      weight: 0.15
    base: 21.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truckstop/truckstop-2026-06-20T195750.png
security:
- kind: domain-security
  name: Truckstop Domain Security
  slug: truckstop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: truckstop
tags:
- Freight
- Load Board
- Trucking
- Logistics
- Freight Marketplace
- Carrier Search
- Rate Insights
- Transportation
- Shippers
- Freight Brokerage
website: https://truckstop.com/
---
