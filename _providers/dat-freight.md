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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: DAT Freight & Analytics Agentic Access
  operation_count: 10
  slug: dat-freight-agentic-access
  summary_line: 10 operations · 7 acting
api_count: 1
apis:
- baseURL: https://identity.api.dat.com
  baseurl_source: declared
  description: Instant digital load booking.
  name: DAT Freight & Analytics BookNow API
  slug: dat-freight-booknow-api
- baseURL: https://identity.api.dat.com
  baseurl_source: declared
  description: Create and manage load and truck postings.
  name: DAT Freight & Analytics Freight Posting API
  slug: dat-freight-freight-posting-api
- baseURL: https://identity.api.dat.com
  baseurl_source: declared
  description: Two-tier organization and user token issuance.
  name: DAT Freight & Analytics Identity API
  slug: dat-freight-identity-api
- baseURL: https://identity.api.dat.com
  baseurl_source: declared
  description: Search available loads and trucks on the DAT One marketplace.
  name: DAT Freight & Analytics Load Board Search API
  slug: dat-freight-load-board-search-api
- baseURL: https://identity.api.dat.com
  baseurl_source: declared
  description: Spot and contract freight-rate lookups.
  name: DAT Freight & Analytics RateView API
  slug: dat-freight-rateview-api
- baseURL: https://identity.api.dat.com
  baseurl_source: declared
  description: Shipment location and status visibility.
  name: DAT Freight & Analytics Tracking API
  slug: dat-freight-tracking-api
artifact_total: 20
collections:
- collection_type: open
  name: DAT Freight & Analytics API (Modeled) BookNow API
  slug: open-dat-freight-booknow-api
- collection_type: open
  name: DAT Freight & Analytics API (Modeled) BookNow Freight Posting API
  slug: open-dat-freight-freight-posting-api
- collection_type: open
  name: DAT Freight & Analytics API (Modeled) BookNow Identity API
  slug: open-dat-freight-identity-api
- collection_type: open
  name: DAT Freight & Analytics API (Modeled) BookNow Load Board Search API
  slug: open-dat-freight-load-board-search-api
- collection_type: open
  name: DAT Freight & Analytics API (Modeled) BookNow RateView API
  slug: open-dat-freight-rateview-api
- collection_type: open
  name: DAT Freight & Analytics API (Modeled) BookNow Tracking API
  slug: open-dat-freight-tracking-api
- collection_type: open
  name: DAT Freight & Analytics API (Modeled)
  slug: open-dat-freight
common:
- group: other
  href: https://artifacts.apis.io/dat-freight/capabilities/dat-freight-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/dat-freight-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dat-freight/agentic-access/dat-freight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dat-freight-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dat-freight/security/dat-freight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dat-freight-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dat-freight/authentication/dat-freight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dat-freight-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dat-solutions
- group: company
  title: ''
  type: Website
  url: https://www.dat.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dat.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.dat.com/api-integration
- group: commercial
  href: https://artifacts.apis.io/dat-freight/plans/dat-freight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dat-freight-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dat-freight/rate-limits/dat-freight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dat-freight-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dat-freight/finops/dat-freight-finops.yml
  title: ''
  type: FinOps
  url: finops/dat-freight-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.dat.com/blog
created: '2026-07-05'
description: 'DAT Freight & Analytics operates the largest truckload freight marketplace in North America - the DAT One load board - along with RateView, the industry''s benchmark for spot and contract freight rates drawn from hundreds of billions of dollars in real transactions. DAT exposes these products to Transportation Management Systems (TMS) and freight platforms through the DAT Developer Portal (developer.dat.com), a RESTful API suite covering load posting and search, RateView rate lookups, BookNow instant booking, and shipment tracking. Access is subscription-gated: RESTful integration requires a DAT One load board subscription and a service (organization) account, and RateView access requires a Combo Pro or Combo Premium plan. Every request is authenticated with a two-tier token model - an organization token issued from service-account credentials plus a user token for the account making the call.'
finops:
- has_sources: true
  method: generated
  name: DAT Freight & Analytics Finops
  primary_unit: ''
  service_category: Freight and Logistics Data
  slug: dat-freight-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dat-freight.png
layout: provider
modified: '2026-07-05'
name: DAT Freight & Analytics
nav: Providers
network: true
overview: 'DAT Freight & Analytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including BookNow API, Freight Posting API, Identity API, and 3 more. Tagged areas include Freight, Trucking, Load Board, Logistics, and Freight Rates.


  The DAT Freight & Analytics catalog on APIs.io includes 1 Spectral governance ruleset.


  DAT Freight & Analytics'' developer surface includes authentication, documentation, signup flow, engineering blog, and 8 more developer resources.'
plans:
- name: DAT Freight & Analytics Plans Pricing
  plan_count: 4
  slug: dat-freight-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: DAT Freight & Analytics Rate Limits
  slug: dat-freight-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: DAT Freight & Analytics API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: dat-freight-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 25.0
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dat-freight/dat-freight-2026-07-25T211230.png
security:
- kind: authentication
  name: DAT Freight & Analytics Authentication
  slug: dat-freight-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DAT Freight & Analytics Domain Security
  slug: dat-freight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dat-freight
tags:
- Freight
- Trucking
- Load Board
- Logistics
- Freight Rates
- Rate View
- Supply Chain
- Transportation
- Analytics
website: https://www.dat.com
---
