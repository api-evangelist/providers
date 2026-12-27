---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Metro Transit Agentic Access
  operation_count: 24
  slug: metro-transit-agentic-access
  summary_line: 24 operations · 6 acting
api_count: 4
apis:
- baseURL: https://svc.metrotransit.org/nextripv2
  baseurl_source: declared
  description: The Alerts API from Metro Transit — 3 operation(s) for alerts.
  name: Metro Transit Alerts API
  slug: metro-transit-alerts-api
- baseURL: https://svc.metrotransit.org/nextripv2
  baseurl_source: declared
  description: The NexTrip API from Metro Transit — 8 operation(s) for nextrip.
  name: Metro Transit NexTrip API
  slug: metro-transit-nextrip-api
- baseURL: https://svc.metrotransit.org/nextripv2
  baseurl_source: declared
  description: The Planner API from Metro Transit — 8 operation(s) for planner.
  name: Metro Transit Planner API
  slug: metro-transit-planner-api
- baseURL: https://svc.metrotransit.org/nextripv2
  baseurl_source: declared
  description: The Schedule API from Metro Transit — 5 operation(s) for schedule.
  name: Metro Transit Schedule API
  slug: metro-transit-schedule-api
artifact_total: 19
collections:
- collection_type: open
  name: Service Alerts API
  slug: open-metro-transit-alerts-api
- collection_type: open
  name: Service Alerts API
  slug: open-metro-transit-alerts
- collection_type: open
  name: Service Alerts NexTrip API
  slug: open-metro-transit-nextrip-api
- collection_type: open
  name: NexTrip API
  slug: open-metro-transit-nextrip
- collection_type: open
  name: Service Alerts Planner API
  slug: open-metro-transit-planner-api
- collection_type: open
  name: Service Alerts Schedule API
  slug: open-metro-transit-schedule-api
- collection_type: open
  name: Schedule API
  slug: open-metro-transit-schedule
- collection_type: open
  name: Trip Planner API
  slug: open-metro-transit-tripplanner
common:
- group: commercial
  href: https://artifacts.apis.io/metro-transit/plans/metro-transit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metro-transit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/metro-transit/rate-limits/metro-transit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metro-transit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/metro-transit/finops/metro-transit-finops.yml
  title: ''
  type: FinOps
  url: finops/metro-transit-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.metrotransit.org/news/
- group: agent
  href: https://artifacts.apis.io/metro-transit/agentic-access/metro-transit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metro-transit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/metro-transit/security/metro-transit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/metro-transit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/metro-transit/security/metro-transit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metro-transit-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metrotransit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/metro-transit
- group: start
  title: ''
  type: Portal
  url: https://www.metrotransit.org/developer-resources
- group: docs
  title: ''
  type: Documentation
  url: https://svc.metrotransit.org/swagger/index.html
- group: company
  title: ''
  type: Website
  url: https://www.metrotransit.org/
- group: build
  title: ''
  type: Integrations
  url: https://www.metrotransit.org/integrations
created: '2025-05-02'
description: Metro Transit provides real-time departure information, service alerts, trip planning, and schedule data APIs for the Minneapolis-Saint Paul metropolitan transit system. The APIs support creating transit departure displays and accessing real-time bus and train arrival data for the Twin Cities.
finops:
- has_sources: true
  method: generated
  name: Metro Transit Finops
  primary_unit: ''
  service_category: Public Transit Open Data
  slug: metro-transit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metro-transit.png
layout: provider
modified: '2026-10-06'
name: Metro Transit
nav: Providers
network: true
overview: 'Metro Transit publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including Alerts API, NexTrip API, Planner API, and 1 more. Tagged areas include Minneapolis, Minnesota, Public Transportation, Real-Time, and Transit.


  The Metro Transit catalog on APIs.io includes 1 Spectral governance ruleset.


  Metro Transit''s developer surface includes engineering blog, developer portal, documentation, and 10 more developer resources.'
plans:
- name: Metro Transit Plans Pricing
  plan_count: 1
  slug: metro-transit-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Metro Transit Rate Limits
  slug: metro-transit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Metro Transit API Rules
  rule_count: 38
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 4
  slug: metro-transit-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.78
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 40.0
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 21.4
  previous_composite: 25.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/metro-transit/metro-transit-2026-06-20T185302.png
security:
- kind: domain-security
  name: Metro Transit Domain Security
  slug: metro-transit-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Metro Transit Vulnerability Disclosure
  slug: metro-transit-vulnerability-disclosure
  summary_line: no policy recorded
slug: metro-transit
tags:
- Minneapolis
- Minnesota
- Public Transportation
- Real-Time
- Transit
website: https://www.metrotransit.org/
---
