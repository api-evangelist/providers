---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Parcel Perform Agentic Access
  operation_count: 13
  slug: parcelperform-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.parcelperform.com/v5
  baseurl_source: declared
  description: Delivery-experience performance metrics behind the Analyze product. Entirely MODELED - no public reference page found.
  name: Parcel Perform Analytics API
  slug: parcelperform-analytics-api
- baseURL: https://api.parcelperform.com/v5
  baseurl_source: declared
  description: OAuth2 client-credentials token issuance. CONFIRMED path.
  name: Parcel Perform Authentication API
  slug: parcelperform-authentication-api
- baseURL: https://api.parcelperform.com/v5
  baseurl_source: declared
  description: Carrier/courier reference data. Entirely MODELED - no public reference page found.
  name: Parcel Perform Couriers API
  slug: parcelperform-couriers-api
- baseURL: https://api.parcelperform.com/v5
  baseurl_source: declared
  description: Create returns and return shipments. CONFIRMED operations; MODELED paths/schemas.
  name: Parcel Perform Returns API
  slug: parcelperform-returns-api
- baseURL: https://api.parcelperform.com/v5
  baseurl_source: declared
  description: Create, retrieve, list, and update shipments. CONFIRMED operations; MODELED paths/schemas.
  name: Parcel Perform Shipments API
  slug: parcelperform-shipments-api
- baseURL: https://api.parcelperform.com/v5
  baseurl_source: declared
  description: Normalized carrier tracking event timeline. CONFIRMED operations; MODELED paths/schemas.
  name: Parcel Perform Tracking Events API
  slug: parcelperform-tracking-events-api
- baseURL: https://api.parcelperform.com/v5
  baseurl_source: declared
  description: Outgoing webhook subscriptions for tracking updates. CONFIRMED operations; MODELED paths/schemas.
  name: Parcel Perform Webhooks API
  slug: parcelperform-webhooks-api
artifact_total: 23
collections:
- collection_type: open
  name: Parcel Perform Analytics API
  slug: open-parcelperform-analytics-api
- collection_type: open
  name: Parcel Perform Analytics Authentication API
  slug: open-parcelperform-authentication-api
- collection_type: open
  name: Parcel Perform Analytics Couriers API
  slug: open-parcelperform-couriers-api
- collection_type: open
  name: Parcel Perform Analytics Returns API
  slug: open-parcelperform-returns-api
- collection_type: open
  name: Parcel Perform Analytics Shipments API
  slug: open-parcelperform-shipments-api
- collection_type: open
  name: Parcel Perform Analytics Tracking Events API
  slug: open-parcelperform-tracking-events-api
- collection_type: open
  name: Parcel Perform Analytics Webhooks API
  slug: open-parcelperform-webhooks-api
- collection_type: open
  name: Parcel Perform API
  slug: open-parcelperform
common:
- group: company
  title: ''
  type: Blog
  url: https://www.perform.ai/insights
- group: other
  href: https://artifacts.apis.io/parcelperform/capabilities/parcelperform-capability-edges.yml
  title: Parcel Perform Business Capability Map
  type: CapabilityMap
  url: capabilities/parcelperform-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/parcelperform/agentic-access/parcelperform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parcelperform-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parcelperform/security/parcelperform-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parcelperform-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parcelperform/security/parcelperform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcelperform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parcelperform/authentication/parcelperform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parcelperform-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ParcelPerform
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parcel-perform
- group: company
  title: ''
  type: Website
  url: https://www.parcelperform.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.parcelperform.com/
- group: commercial
  href: https://artifacts.apis.io/parcelperform/plans/parcelperform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parcelperform-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parcelperform/rate-limits/parcelperform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parcelperform-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parcelperform/finops/parcelperform-finops.yml
  title: ''
  type: FinOps
  url: finops/parcelperform-finops.yml
created: '2026-07-03'
description: Parcel Perform is a Singapore-headquartered Data & Delivery Experience Platform that aggregates real-time tracking data across hundreds of carriers worldwide into one standardized event model, then layers post-purchase tracking pages, proactive notifications, logistics performance analytics, and returns management on top. The Parcel Perform API (developer portal at developer.parcelperform.com) lets merchants and platforms create and retrieve shipments and their tracking events, manage returns, and receive outgoing webhooks for tracking-status changes, authenticated with OAuth2 client-credentials bearer tokens.
finops:
- has_sources: true
  method: generated
  name: Parcel Perform Finops
  primary_unit: ''
  service_category: Logistics and Delivery Experience
  slug: parcelperform-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parcelperform.png
layout: provider
modified: '2026-10-06'
name: Parcel Perform
nav: Providers
network: true
overview: 'Parcel Perform publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analytics API, Authentication API, Couriers API, and 4 more. Tagged areas include Logistics, Shipment Tracking, Post-Purchase, Delivery Experience, and Returns.


  The Parcel Perform catalog on APIs.io includes 1 Spectral governance ruleset.


  Parcel Perform''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Parcel Perform Plans Pricing
  plan_count: 1
  slug: parcelperform-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: Parcel Perform Rate Limits
  slug: parcelperform-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Parcel Perform API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: parcelperform-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.4
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.6
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parcelperform/parcelperform-2026-08-07T191537.png
security:
- kind: authentication
  name: Parcel Perform Authentication
  slug: parcelperform-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Parcel Perform Domain Security
  slug: parcelperform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Parcel Perform Vulnerability Disclosure
  slug: parcelperform-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: parcelperform
tags:
- Logistics
- Shipment Tracking
- Post-Purchase
- Delivery Experience
- Returns
- E-Commerce
website: https://www.parcelperform.com/
---
