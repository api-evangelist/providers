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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: High Mobility Agentic Access
  operation_count: 7
  slug: high-mobility-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.high-mobility.com
  baseurl_source: declared
  description: OAuth 2.0 token issuance for the High Mobility platform.
  name: High Mobility Authentication API
  slug: high-mobility-authentication-api
- baseURL: https://api.high-mobility.com
  baseurl_source: declared
  description: Manage fleet vehicle clearance status and onboarding.
  name: High Mobility Fleet Clearance API
  slug: high-mobility-fleet-clearance-api
- baseURL: https://api.high-mobility.com
  baseurl_source: declared
  description: Retrieve real-time vehicle telemetry organized by capability category.
  name: High Mobility Vehicle Data API
  slug: high-mobility-vehicle-data-api
- baseURL: https://api.high-mobility.com
  baseurl_source: declared
  description: Check brand and capability eligibility for a vehicle.
  name: High Mobility Vehicle Eligibility API
  slug: high-mobility-vehicle-eligibility-api
artifact_total: 17
collections:
- collection_type: open
  name: High Mobility Vehicle Authentication API
  slug: open-high-mobility-authentication-api
- collection_type: open
  name: High Mobility Vehicle Authentication Fleet Clearance API
  slug: open-high-mobility-fleet-clearance-api
- collection_type: open
  name: High Mobility Vehicle Authentication Vehicle Data API
  slug: open-high-mobility-vehicle-data-api
- collection_type: open
  name: High Mobility Vehicle Authentication Vehicle Eligibility API
  slug: open-high-mobility-vehicle-eligibility-api
- collection_type: open
  name: High Mobility Vehicle API
  slug: open-high-mobility
common:
- group: commercial
  href: https://artifacts.apis.io/high-mobility/plans/high-mobility-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/high-mobility-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/high-mobility/rate-limits/high-mobility-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/high-mobility-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/high-mobility/finops/high-mobility-finops.yml
  title: ''
  type: FinOps
  url: finops/high-mobility-finops.yml
- group: other
  href: https://artifacts.apis.io/high-mobility/capabilities/high-mobility-capability-edges.yml
  title: High Mobility Business Capability Map
  type: CapabilityMap
  url: capabilities/high-mobility-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/highmobility/open-api-specifications/issues
- group: agent
  href: https://artifacts.apis.io/high-mobility/agentic-access/high-mobility-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/high-mobility-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/high-mobility/security/high-mobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/high-mobility-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/high-mobility/authentication/high-mobility-authentication.yml
  title: ''
  type: Authentication
  url: authentication/high-mobility-authentication.yml
- group: auth
  href: https://artifacts.apis.io/high-mobility/scopes/high-mobility-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/high-mobility-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/high-mobility
- group: start
  title: ''
  type: Portal
  url: https://high-mobility.com/developers/
- group: company
  title: ''
  type: Website
  url: https://high-mobility.com/
- group: docs
  title: ''
  type: Documentation
  url: https://high-mobility.com/learn/documentation/
- group: start
  title: ''
  type: Signup
  url: https://high-mobility.com/developers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/highmobility
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.high-mobility.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.high-mobility.com/blog
created: '2026-03-16'
description: High Mobility provides a connected car API platform that enables developers to build apps using real-time data from vehicles. The platform provides access to car data such as location, fuel level, door locks, diagnostics, and other vehicle telemetry data.
finops:
- has_sources: false
  method: generated
  name: High Mobility Finops
  primary_unit: request
  service_category: API
  slug: high-mobility-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/high-mobility.png
layout: provider
modified: '2026-05-19'
name: High Mobility
nav: Providers
network: true
overview: 'High Mobility publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Fleet Clearance API, Vehicle Data API, and 1 more. Tagged areas include Automotive, Connected Vehicles, IoT, Vehicle Data, and Mobility.


  The High Mobility catalog on APIs.io includes 1 Spectral governance ruleset.


  High Mobility''s developer surface includes authentication, developer portal, documentation, signup flow, engineering blog, and 12 more developer resources.'
plans:
- name: High Mobility Plans Pricing
  plan_count: 3
  slug: high-mobility-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: High Mobility Rate Limits
  slug: high-mobility-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: High Mobility API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: high-mobility-rules
scopes:
- name: High Mobility Scopes
  scope_count: 1
  slug: high-mobility-scopes
  summary_line: 1 scope · clientCredentials/authorizationCode
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 59.2
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 37.1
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
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/high-mobility/high-mobility-2026-06-20T182732.png
security:
- kind: authentication
  name: High Mobility Authentication
  slug: high-mobility-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: High Mobility Domain Security
  slug: high-mobility-domain-security
  summary_line: TLSv1.3 · HSTS
slug: high-mobility
tags:
- Automotive
- Connected Vehicles
- IoT
- Vehicle Data
- Mobility
- Telematics
website: https://high-mobility.com/
---
