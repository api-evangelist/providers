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
    pagination_ratio: paginated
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
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KeepTrack Agentic Access
  operation_count: 5
  slug: keeptrack-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Keep Track is the free, open source tool that makes space exploration accessible to all - professionals and amateurs alike. With its user-friendly interface, you can simulate satellite launches, visua
  name: KeepTrack
  slug: keeptrack
- baseURL: https://www.keeptrack.space/api
  baseurl_source: declared
  description: Bulk catalog and listings.
  name: KeepTrack Catalog API
  slug: keeptrack-catalog-api
- baseURL: https://www.keeptrack.space/api
  baseurl_source: declared
  description: Retrieve orbital elements (TLE, OMM).
  name: KeepTrack Orbits API
  slug: keeptrack-orbits-api
- baseURL: https://www.keeptrack.space/api
  baseurl_source: declared
  description: Compute real-time positions and ephemerides.
  name: KeepTrack Positions API
  slug: keeptrack-positions-api
- baseURL: https://www.keeptrack.space/api
  baseurl_source: declared
  description: Search and retrieve catalog data about tracked space objects.
  name: KeepTrack Satellites API
  slug: keeptrack-satellites-api
artifact_total: 17
collections:
- collection_type: open
  name: KeepTrack Space Catalog API
  slug: open-keeptrack-catalog-api
- collection_type: open
  name: KeepTrack Space Catalog Orbits API
  slug: open-keeptrack-orbits-api
- collection_type: open
  name: KeepTrack Space Catalog Positions API
  slug: open-keeptrack-positions-api
- collection_type: open
  name: KeepTrack Space Catalog Satellites API
  slug: open-keeptrack-satellites-api
- collection_type: open
  name: KeepTrack Space API
  slug: open-keeptrack
common:
- group: commercial
  href: https://artifacts.apis.io/keeptrack/plans/keeptrack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keeptrack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keeptrack/rate-limits/keeptrack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keeptrack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keeptrack/finops/keeptrack-finops.yml
  title: ''
  type: FinOps
  url: finops/keeptrack-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://keeptrack.space/rss.xml
- group: company
  title: ''
  type: Website
  url: https://keeptrack.space
- group: agent
  href: https://artifacts.apis.io/keeptrack/agentic-access/keeptrack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keeptrack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/keeptrack/security/keeptrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keeptrack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keeptrack/authentication/keeptrack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keeptrack-authentication.yml
created: '2024-11-07T00:00:00.000Z'
description: Keep Track is the free, open source tool that makes space exploration accessible to all - professionals and amateurs alike. With its user-friendly interface, you can simulate satellite launches, visualize debris patterns, and explore a catalog of 30,000+ real satellites and debris. Zoom through geosynchronous orbits, run collision scenarios, and track debris fragmentation over time.
finops:
- has_sources: false
  method: generated
  name: KeepTrack Finops
  primary_unit: request
  service_category: API
  slug: keeptrack-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keeptrack.png
layout: provider
modified: '2026-10-06'
name: KeepTrack
nav: Providers
network: true
overview: 'KeepTrack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Orbits API, Positions API, and 2 more. Tagged areas include Satellite and Space.


  The KeepTrack catalog on APIs.io includes 1 Spectral governance ruleset.


  KeepTrack''s developer surface includes authentication and 7 more developer resources.'
plans:
- name: KeepTrack Plans Pricing
  plan_count: 3
  slug: keeptrack-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: KeepTrack Rate Limits
  slug: keeptrack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: KeepTrack API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 1
  slug: keeptrack-rules
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 14.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 13.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/keeptrack/keeptrack-2026-06-20T183941.png
security:
- kind: authentication
  name: KeepTrack Authentication
  slug: keeptrack-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: KeepTrack Domain Security
  slug: keeptrack-domain-security
  summary_line: TLSv1.3 · DMARC
slug: keeptrack
tags:
- Satellite
- Space
website: https://keeptrack.space
---
