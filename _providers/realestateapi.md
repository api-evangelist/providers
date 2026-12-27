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
    operation_distinctiveness: distinct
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: RealEstateAPI Agentic Access
  operation_count: 9
  slug: realestateapi-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.realestateapi.com
  baseurl_source: declared
  description: Automated valuation model
  name: RealEstateAPI AVM API
  slug: realestateapi-avm-api
- baseURL: https://api.realestateapi.com
  baseurl_source: declared
  description: Comparable property analytics
  name: RealEstateAPI Comparables API
  slug: realestateapi-comparables-api
- baseURL: https://api.realestateapi.com
  baseurl_source: declared
  description: Involuntary lien records
  name: RealEstateAPI Liens API
  slug: realestateapi-liens-api
- baseURL: https://api.realestateapi.com
  baseurl_source: declared
  description: MLS listing data
  name: RealEstateAPI MLS API
  slug: realestateapi-mls-api
- baseURL: https://api.realestateapi.com
  baseurl_source: declared
  description: Parcel boundary and GIS data
  name: RealEstateAPI Parcel API
  slug: realestateapi-parcel-api
- baseURL: https://api.realestateapi.com
  baseurl_source: declared
  description: Detailed property records
  name: RealEstateAPI Property Detail API
  slug: realestateapi-property-detail-api
- baseURL: https://api.realestateapi.com
  baseurl_source: declared
  description: Search and filter properties
  name: RealEstateAPI Property Search API
  slug: realestateapi-property-search-api
- baseURL: https://api.realestateapi.com
  baseurl_source: declared
  description: Owner contact tracing
  name: RealEstateAPI Skip Trace API
  slug: realestateapi-skip-trace-api
artifact_total: 24
collections:
- collection_type: open
  name: RealEstate AVM API
  slug: open-realestateapi-avm-api
- collection_type: open
  name: RealEstate AVM Comparables API
  slug: open-realestateapi-comparables-api
- collection_type: open
  name: RealEstate AVM Liens API
  slug: open-realestateapi-liens-api
- collection_type: open
  name: RealEstate AVM MLS API
  slug: open-realestateapi-mls-api
- collection_type: open
  name: RealEstate AVM Parcel API
  slug: open-realestateapi-parcel-api
- collection_type: open
  name: RealEstate AVM Property Detail API
  slug: open-realestateapi-property-detail-api
- collection_type: open
  name: RealEstate AVM Property Search API
  slug: open-realestateapi-property-search-api
- collection_type: open
  name: RealEstate AVM Skip Trace API
  slug: open-realestateapi-skip-trace-api
- collection_type: open
  name: RealEstateAPI
  slug: open-realestateapi
common:
- group: commercial
  href: https://artifacts.apis.io/realestateapi/plans/realestateapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/realestateapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/realestateapi/rate-limits/realestateapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/realestateapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/realestateapi/finops/realestateapi-finops.yml
  title: ''
  type: FinOps
  url: finops/realestateapi-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.realestateapi.com/
- group: other
  href: https://artifacts.apis.io/realestateapi/capabilities/realestateapi-capability-edges.yml
  title: RealEstateAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/realestateapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/realestateapi/agentic-access/realestateapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/realestateapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/realestateapi/security/realestateapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realestateapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/realestateapi/authentication/realestateapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realestateapi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realestateapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/realestateapi
- group: start
  title: ''
  type: Portal
  url: https://www.realestateapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.realestateapi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.realestateapi.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://app.realestateapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.realestateapi.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.realestateapi.com/blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.realestateapi.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.realestateapi.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.realestateapi.com/privacy-policy/
created: '2026-03-16'
description: RealEstateAPI.com offers expressive property data APIs designed for building prop-tech applications. The platform exposes nationwide US property records including ownership, valuations, MLS listings, comparables, parcel boundary data, skip tracing, and involuntary liens through a unified JSON REST API.
finops:
- has_sources: false
  method: generated
  name: RealEstateAPI Finops
  primary_unit: request
  service_category: API
  slug: realestateapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/realestateapi.png
layout: provider
modified: '2026-05-19'
name: RealEstateAPI
nav: Providers
network: true
overview: 'RealEstateAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including AVM API, Comparables API, Liens API, and 5 more. Tagged areas include Real Estate, Property Data, MLS, Valuation, and Geospatial.


  The RealEstateAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  RealEstateAPI''s developer surface includes authentication, developer portal, documentation, pricing, signup flow, engineering blog, and 13 more developer resources.'
plans:
- name: RealEstateAPI Plans Pricing
  plan_count: 3
  slug: realestateapi-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: RealEstateAPI Rate Limits
  slug: realestateapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: RealEstateAPI API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: realestateapi-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 53.7
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/realestateapi/realestateapi-2026-06-20T192646.png
security:
- kind: authentication
  name: RealEstateAPI Authentication
  slug: realestateapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RealEstateAPI Domain Security
  slug: realestateapi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: realestateapi
tags:
- Real Estate
- Property Data
- MLS
- Valuation
- Geospatial
- Skip Tracing
- PropTech
website: https://www.realestateapi.com/
---
