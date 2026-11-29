---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Skydropx Agentic Access
  operation_count: 32
  slug: skydropx-agentic-access
  summary_line: 32 operations · 13 acting
api_count: 1
apis:
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Reusable saved addresses and carrier validation.
  name: Skydropx Address Templates API
  slug: skydropx-address-templates-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: OAuth2 client-credentials token issuance.
  name: Skydropx Authentication API
  slug: skydropx-authentication-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Carrier services, packagings, and consignment-note codes.
  name: Skydropx Catalog API
  slug: skydropx-catalog-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Prepaid credit balance and extra charges.
  name: Skydropx Finance API
  slug: skydropx-finance-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Orders and their generated shipping label URLs.
  name: Skydropx Orders and Labels API
  slug: skydropx-orders-and-labels-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Schedule and manage carrier pickups (recolecciones).
  name: Skydropx Pickups API
  slug: skydropx-pickups-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Multi-carrier rate quotations for a parcel.
  name: Skydropx Quotations API
  slug: skydropx-quotations-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Create, list, retrieve, cancel, and protect shipments.
  name: Skydropx Shipments API
  slug: skydropx-shipments-api
- baseURL: https://pro.skydropx.com/api/v1
  baseurl_source: declared
  description: Track shipments and report tracking events.
  name: Skydropx Tracking API
  slug: skydropx-tracking-api
artifact_total: 27
collections:
- collection_type: open
  name: Skydropx Pro Address Templates API
  slug: open-skydropx-address-templates-api
- collection_type: open
  name: Skydropx Pro Address Templates Authentication API
  slug: open-skydropx-authentication-api
- collection_type: open
  name: Skydropx Pro Address Templates Catalog API
  slug: open-skydropx-catalog-api
- collection_type: open
  name: Skydropx Pro Address Templates Finance API
  slug: open-skydropx-finance-api
- collection_type: open
  name: Skydropx Pro Address Templates Orders and Labels API
  slug: open-skydropx-orders-and-labels-api
- collection_type: open
  name: Skydropx Pro Address Templates Pickups API
  slug: open-skydropx-pickups-api
- collection_type: open
  name: Skydropx Pro Address Templates Quotations API
  slug: open-skydropx-quotations-api
- collection_type: open
  name: Skydropx Pro Address Templates Shipments API
  slug: open-skydropx-shipments-api
- collection_type: open
  name: Skydropx Pro Address Templates Tracking API
  slug: open-skydropx-tracking-api
- collection_type: open
  name: Skydropx Pro API
  slug: open-skydropx
common:
- group: other
  href: https://artifacts.apis.io/skydropx/capabilities/skydropx-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/skydropx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/skydropx/agentic-access/skydropx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skydropx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/skydropx/security/skydropx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skydropx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/skydropx/authentication/skydropx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skydropx-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skydropx
- group: company
  title: ''
  type: Website
  url: https://www.skydropx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skydropx.com/
- group: commercial
  href: https://artifacts.apis.io/skydropx/plans/skydropx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skydropx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/skydropx/rate-limits/skydropx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skydropx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skydropx/finops/skydropx-finops.yml
  title: ''
  type: FinOps
  url: finops/skydropx-finops.yml
created: '2026-07-12'
description: Skydropx is a Mexican multi-carrier shipping and logistics platform that lets e-commerce sellers and businesses compare rates, generate labels, schedule pickups, and track parcels across national and international carriers from a single API. Its modern Skydropx Pro API (base https://pro.skydropx.com/api/v1) is a REST interface secured with OAuth2 client-credentials Bearer tokens and covers quotations, shipments, labels/orders, pickups, address templates, tracking, and account credit balances. A separate classic Skydropx API (https://api.skydropx.com/v1, authenticated with an API key Token header) and a Radar tracking API also exist. Billing is prepaid - the platform is free to use and you pay per label from a wallet balance.
finops:
- has_sources: true
  method: generated
  name: Skydropx Finops
  primary_unit: ''
  service_category: Shipping and Logistics
  slug: skydropx-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skydropx.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.skydropx.com over HTTP.
  name: Skydropx MCP Server
  slug: skydropx
modified: '2026-07-12'
name: Skydropx
nav: Providers
network: true
overview: 'Skydropx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Address Templates API, Authentication API, Catalog API, and 6 more. Tagged areas include Shipping, Logistics, Multi-Carrier, Mexico, and Latin America.


  The Skydropx catalog on APIs.io includes 1 Spectral governance ruleset.


  Skydropx''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Skydropx Plans Pricing
  plan_count: 2
  slug: skydropx-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Skydropx Rate Limits
  slug: skydropx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Skydropx API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 7
  slug: skydropx-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 20.4
      score: 5.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.24
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.5
    developer_ergonomics: 28.6
    discoverability: 75.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/skydropx/skydropx-2026-09-02T155757.png
security:
- kind: authentication
  name: Skydropx Authentication
  slug: skydropx-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Skydropx Domain Security
  slug: skydropx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skydropx
tags:
- Shipping
- Logistics
- Multi-Carrier
- Mexico
- Latin America
- Labels
- Rates
- Parcel
- Tracking
- Fulfillment
- Software-as-a-Service
website: https://www.skydropx.com/
---
