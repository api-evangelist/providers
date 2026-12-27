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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Particle Space Agentic Access
  operation_count: 7
  slug: particle-space-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.particlespace.com
  baseurl_source: declared
  description: Address and property search / lookup.
  name: Particle Space Address Search API
  slug: particle-space-address-search-api
- baseURL: https://api.particlespace.com
  baseurl_source: declared
  description: Comparable properties for a subject property.
  name: Particle Space Comparables API
  slug: particle-space-comparables-api
- baseURL: https://api.particlespace.com
  baseurl_source: declared
  description: For-sale, for-rent, and off-market property listings.
  name: Particle Space Listings API
  slug: particle-space-listings-api
- baseURL: https://api.particlespace.com
  baseurl_source: declared
  description: Property records and detailed attributes.
  name: Particle Space Property Records API
  slug: particle-space-property-records-api
- baseURL: https://api.particlespace.com
  baseurl_source: declared
  description: Automated valuation model (AVM) value and rent estimates.
  name: Particle Space Valuations API
  slug: particle-space-valuations-api
artifact_total: 17
collections:
- collection_type: open
  name: Particle Space Address Search API
  slug: open-particle-space-address-search-api
- collection_type: open
  name: Particle Space Address Search Comparables API
  slug: open-particle-space-comparables-api
- collection_type: open
  name: Particle Space Address Search Listings API
  slug: open-particle-space-listings-api
- collection_type: open
  name: Particle Space Address Search Property Records API
  slug: open-particle-space-property-records-api
- collection_type: open
  name: Particle Space Address Search Valuations API
  slug: open-particle-space-valuations-api
- collection_type: open
  name: Particle Space API
  slug: open-particle-space
common:
- group: other
  href: https://artifacts.apis.io/particle-space/capabilities/particle-space-capability-edges.yml
  title: Particle Space Business Capability Map
  type: CapabilityMap
  url: capabilities/particle-space-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/particle-space/agentic-access/particle-space-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/particle-space-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/particle-space/authentication/particle-space-authentication.yml
  title: ''
  type: Authentication
  url: authentication/particle-space-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/particlespace
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/particle-space
- group: company
  title: ''
  type: Website
  url: https://particlespace.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.particlespace.com/
- group: commercial
  href: https://artifacts.apis.io/particle-space/plans/particle-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/particle-space-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/particle-space/rate-limits/particle-space-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/particle-space-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/particle-space/finops/particle-space-finops.yml
  title: ''
  type: FinOps
  url: finops/particle-space-finops.yml
created: '2026-06-21'
description: Particle Space is proptech infrastructure that exposes real-estate and property data through a REST API, Dashboard, SDKs, and white-labeled UIs. The platform provides real-time access to millions of properties for sale, rent, and off-market - property records, address and property search, valuations, comparables, and listings - using publishable and secret API keys with live and test modes.
finops:
- has_sources: true
  method: generated
  name: Particle Space Finops
  primary_unit: ''
  service_category: Real Estate and Property Data
  slug: particle-space-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/particle-space.png
layout: provider
modified: '2026-06-21'
name: Particle Space
nav: Providers
network: true
overview: 'Particle Space publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Address Search API, Comparables API, Listings API, and 2 more. Tagged areas include Real Estate, Property Data, PropTech, Listings, and Valuation.


  The Particle Space catalog on APIs.io includes 1 Spectral governance ruleset.


  Particle Space''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Particle Space Plans Pricing
  plan_count: 3
  slug: particle-space-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Particle Space Rate Limits
  slug: particle-space-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Particle Space API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: particle-space-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 24.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.63
  coverage:
    artifact_dirs: 13
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 39.1
    developer_ergonomics: 17.4
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 22.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Particle Space Authentication
  slug: particle-space-authentication
  summary_line: http · 1 scheme
slug: particle-space
tags:
- Real Estate
- Property Data
- PropTech
- Listings
- Valuation
website: https://particlespace.com/
---
