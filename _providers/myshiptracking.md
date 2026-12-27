---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MyShipTracking Agentic Access
  operation_count: 10
  slug: myshiptracking-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://api.myshiptracking.com/api/v2
  baseurl_source: declared
  description: Account details and credit balance.
  name: MyShipTracking Account API
  slug: myshiptracking-account-api
- baseURL: https://api.myshiptracking.com/api/v2
  baseurl_source: declared
  description: Port details, port calls, and arrival estimates.
  name: MyShipTracking Ports API
  slug: myshiptracking-ports-api
- baseURL: https://api.myshiptracking.com/api/v2
  baseurl_source: declared
  description: Vessel positions, particulars, history, and search.
  name: MyShipTracking Vessels API
  slug: myshiptracking-vessels-api
artifact_total: 14
collections:
- collection_type: open
  name: MyShipTracking Account API
  slug: open-myshiptracking-account-api
- collection_type: open
  name: MyShipTracking Account Ports API
  slug: open-myshiptracking-ports-api
- collection_type: open
  name: MyShipTracking Account Vessels API
  slug: open-myshiptracking-vessels-api
- collection_type: open
  name: MyShipTracking API
  slug: open-myshiptracking
common:
- group: agent
  href: https://artifacts.apis.io/myshiptracking/agentic-access/myshiptracking-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myshiptracking-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/myshiptracking/security/myshiptracking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myshiptracking-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/myshiptracking/authentication/myshiptracking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myshiptracking-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.myshiptracking.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.myshiptracking.com/
- group: commercial
  href: https://artifacts.apis.io/myshiptracking/plans/myshiptracking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myshiptracking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/myshiptracking/rate-limits/myshiptracking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/myshiptracking-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/myshiptracking/finops/myshiptracking-finops.yml
  title: ''
  type: FinOps
  url: finops/myshiptracking-finops.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/myshiptracking
created: '2026-07-12'
description: MyShipTracking is a real-time terrestrial AIS vessel-tracking platform. Its REST API delivers live vessel positions, voyage and static particulars, vessels within a geographic zone or near a reference ship, historical tracks, port details, port calls, estimated arrivals, and fleet management - all returned in a standardized JSON or XML envelope. Access is credit-metered under monthly subscription plans or a pay-per-use coin model, authenticated with an API key over Bearer or x-api-key.
finops:
- has_sources: true
  method: generated
  name: MyShipTracking Finops
  primary_unit: ''
  service_category: Maritime and Location Data
  slug: myshiptracking-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/myshiptracking.png
layout: provider
modified: '2026-07-12'
name: MyShipTracking
nav: Providers
network: true
overview: 'MyShipTracking publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Ports API, and Vessels API. Tagged areas include Vessel Tracking, AIS, Maritime, Ship Tracking, and Real-Time Data.


  The MyShipTracking catalog on APIs.io includes 1 Spectral governance ruleset.


  MyShipTracking''s developer surface includes authentication, documentation, and 7 more developer resources.'
plans:
- name: MyShipTracking Plans Pricing
  plan_count: 5
  slug: myshiptracking-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: MyShipTracking Rate Limits
  slug: myshiptracking-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: MyShipTracking API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 3
  slug: myshiptracking-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 26.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.78
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 39.1
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 24.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
screenshot: https://apis.io/screenshots/myshiptracking/myshiptracking-2026-08-07T184540.png
security:
- kind: authentication
  name: MyShipTracking Authentication
  slug: myshiptracking-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: MyShipTracking Domain Security
  slug: myshiptracking-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myshiptracking
tags:
- Vessel Tracking
- AIS
- Maritime
- Ship Tracking
- Real-Time Data
- Ships
- Port Calls
- Maritime Data
- Location
- Fleet Tracking
website: https://www.myshiptracking.com
---
