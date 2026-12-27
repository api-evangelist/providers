---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.clearcapital.com
  baseurl_source: declared
  description: Lending-grade automated valuation model (ClearAVM) and Rental AVM delivered over a RESTful interface, returning a point value estimate, value certainty, and supporting analytics for a subject property
  name: Clear Capital ClearAVM / Valuation API
  slug: clearavm-valuation-api
- baseURL: https://api.clearcapital.com
  baseurl_source: declared
  description: Property characteristics (bedrooms, bathrooms, gross living area, photos), home price index and historical trends, sales and listing history, and owner and tax history, sourced from Clear Capital's pr
  name: Clear Capital Property Data API
  slug: property-data-api
- baseURL: https://api.clearcapital.com
  baseurl_source: declared
  description: Comparable sales and comparable rentals for a subject property, ranked by Clear Capital's proprietary ClearRank algorithm, returned as part of a customizable Property Analytics valuation report. Exact
  name: Clear Capital Comparables (Comps) API
  slug: comps-api
- baseURL: https://api.clearcapital.com
  baseurl_source: declared
  description: Ordering and fulfillment of Clear Capital valuation products via the Property Valuation API - Hybrid Appraisal, Desktop Appraisal (GSE 1004 Desktop/70D), Broker Price Opinion (BPO), Collateral Desktop
  name: Clear Capital Appraisal & Orders API
  slug: appraisal-orders-api
artifact_total: 11
collections:
- collection_type: open
  name: Clear Capital API
  slug: open-clear-capital
common:
- group: company
  title: ''
  type: Blog
  url: https://www.clearcapital.com/resources/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.clearcapital.com/feed/
- group: auth
  href: https://artifacts.apis.io/clear-capital/security/clear-capital-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clear-capital-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clear-capital/security/clear-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clear-capital-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clear-capital/authentication/clear-capital-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clear-capital-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clearcapital
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clear-capital
- group: company
  title: ''
  type: Website
  url: https://www.clearcapital.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.clearcapital.com/introduction
- group: commercial
  href: https://artifacts.apis.io/clear-capital/plans/clear-capital-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clear-capital-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clear-capital/rate-limits/clear-capital-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clear-capital-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clear-capital/finops/clear-capital-finops.yml
  title: ''
  type: FinOps
  url: finops/clear-capital-finops.yml
created: '2026-06-21'
description: Clear Capital is a real-estate valuation and property data platform serving mortgage lenders, investors, and capital markets. Its developer surface is exposed through two sales-led REST products - the Property Analytics API (ClearAVM automated valuations, comparables ranked by ClearRank, property characteristics, and market trends) and the Property Valuation API (ordering and fulfillment of appraisal and valuation products such as Hybrid/Desktop appraisal, BPO, CDA, and UDC). Access is gated behind a commercial agreement; full reference docs live at docs.api.clearcapital.com.
finops:
- has_sources: true
  method: generated
  name: Clear Capital Finops
  primary_unit: ''
  service_category: Real Estate and Property Data
  slug: clear-capital-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clear-capital.png
layout: provider
modified: '2026-10-06'
name: Clear Capital
nav: Providers
network: true
overview: 'Clear Capital publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including ClearAVM / Valuation API, Property Data API, Comparables (Comps) API, and 1 more. Tagged areas include Real Estate, Property Data, Valuation, AVM, and Appraisal.


  Clear Capital''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Clear Capital Plans Pricing
  plan_count: 1
  slug: clear-capital-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Clear Capital Rate Limits
  slug: clear-capital-rate-limits
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 24.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 39.3
    developer_ergonomics: 25.1
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 24.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/clear-capital/clear-capital-2026-07-25T205535.png
security:
- kind: authentication
  name: Clear Capital Authentication
  slug: clear-capital-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Clear Capital Domain Security
  slug: clear-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Clear Capital Trust Center
  slug: clear-capital-trust-center
  summary_line: SOC 2
slug: clear-capital
tags:
- Real Estate
- Property Data
- Valuation
- AVM
- Appraisal
- Mortgage
website: https://www.clearcapital.com
---
