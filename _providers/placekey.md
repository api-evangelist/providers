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
    openapi_examples: verified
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
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Placekey Agentic Access
  operation_count: 2
  slug: placekey-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.placekey.io/v1
  baseurl_source: declared
  description: The Bulk API from Placekey — 1 operation(s) for bulk.
  name: Placekey Bulk API
  slug: placekey-bulk-api
- baseURL: https://api.placekey.io/v1
  baseurl_source: declared
  description: The Lookup API from Placekey — 1 operation(s) for lookup.
  name: Placekey Lookup API
  slug: placekey-lookup-api
artifact_total: 12
collections:
- collection_type: open
  name: Placekey Bulk API
  slug: open-placekey-bulk-api
- collection_type: open
  name: Placekey Bulk Lookup API
  slug: open-placekey-lookup-api
- collection_type: open
  name: Placekey API
  slug: open-placekey
common:
- group: company
  title: ''
  type: Blog
  url: https://www.placekey.io/blog
- group: agent
  href: https://artifacts.apis.io/placekey/agentic-access/placekey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/placekey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/placekey/security/placekey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/placekey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/placekey/authentication/placekey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/placekey-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Placekey
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/placekey
- group: company
  title: ''
  type: Website
  url: https://www.placekey.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.placekey.io
- group: commercial
  href: https://artifacts.apis.io/placekey/plans/placekey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/placekey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/placekey/rate-limits/placekey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/placekey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/placekey/finops/placekey-finops.yml
  title: ''
  type: FinOps
  url: finops/placekey-finops.yml
created: '2026-06-21'
description: Placekey is a free, universal identifier for any physical place, designed to make it easy to join and match address and point-of-interest data across disparate datasets. The Placekey API resolves an address or latitude/longitude into a single Placekey, supporting both single and bulk (up to 100 per batch) lookups for address matching, deduplication, and data enrichment.
finops:
- has_sources: true
  method: generated
  name: Placekey Finops
  primary_unit: ''
  service_category: Location and Mapping
  slug: placekey-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/placekey.png
layout: provider
modified: '2026-10-06'
name: Placekey
nav: Providers
network: true
overview: 'Placekey publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Bulk API and Lookup API. Tagged areas include Location, Geocoding, Address Matching, Identifiers, and POI.


  The Placekey catalog on APIs.io includes 1 Spectral governance ruleset.


  Placekey''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Placekey Plans Pricing
  plan_count: 4
  slug: placekey-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: Placekey Rate Limits
  slug: placekey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Placekey API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: placekey-rules
score:
  band: thin
  composite: 30.2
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
    base: 32.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.21
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
screenshot: https://apis.io/screenshots/placekey/placekey-2026-09-02T151351.png
security:
- kind: authentication
  name: Placekey Authentication
  slug: placekey-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Placekey Domain Security
  slug: placekey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: placekey
tags:
- Location
- Geocoding
- Address Matching
- Identifiers
- POI
- Geospatial
website: https://www.placekey.io
---
