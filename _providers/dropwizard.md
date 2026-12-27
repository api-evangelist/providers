---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 19.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Dropwizard Agentic Access
  operation_count: 7
  slug: dropwizard-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: JVM diagnostic endpoints.
  name: Dropwizard Diagnostics API
  slug: dropwizard-diagnostics-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: Health check and liveness endpoints.
  name: Dropwizard Health API
  slug: dropwizard-health-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: Application metrics endpoints.
  name: Dropwizard Metrics API
  slug: dropwizard-metrics-api
- baseURL: http://localhost:8081
  baseurl_source: spec
  description: Administrative task execution endpoints.
  name: Dropwizard Tasks API
  slug: dropwizard-tasks-api
artifact_total: 16
collections:
- collection_type: open
  name: Dropwizard Admin API
  slug: open-dropwizard-admin
- collection_type: open
  name: Dropwizard Admin Diagnostics API
  slug: open-dropwizard-diagnostics-api
- collection_type: open
  name: Dropwizard Admin Diagnostics Health API
  slug: open-dropwizard-health-api
- collection_type: open
  name: Dropwizard Admin Diagnostics Metrics API
  slug: open-dropwizard-metrics-api
- collection_type: open
  name: Dropwizard Admin Diagnostics Tasks API
  slug: open-dropwizard-tasks-api
common:
- group: commercial
  href: https://artifacts.apis.io/dropwizard/plans/dropwizard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dropwizard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dropwizard/rate-limits/dropwizard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dropwizard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dropwizard/finops/dropwizard-finops.yml
  title: ''
  type: FinOps
  url: finops/dropwizard-finops.yml
- group: agent
  href: https://artifacts.apis.io/dropwizard/agentic-access/dropwizard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dropwizard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dropwizard/security/dropwizard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dropwizard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dropwizard.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dropwizard.io/en/stable/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dropwizard.io/en/stable/getting-started.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dropwizard
created: '2026-03-26'
description: Dropwizard is a Java framework for developing ops-friendly, high-performance RESTful web services, pulling together stable, mature libraries from the Java ecosystem into a simple, lightweight package.
finops:
- has_sources: false
  method: generated
  name: Dropwizard Finops
  primary_unit: request
  service_category: API
  slug: dropwizard-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dropwizard.png
json_schemas:
- name: Dropwizard Configuration
  property_count: 4
  slug: dropwizard-config
layout: provider
modified: '2026-05-19'
name: Dropwizard
nav: Providers
network: true
overview: 'Dropwizard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Diagnostics API, Health API, Metrics API, and 1 more. Tagged areas include API Development, Framework, Java, Microservices, and REST.


  The Dropwizard catalog on APIs.io includes 1 Spectral governance ruleset.


  Dropwizard''s developer surface includes documentation, getting-started guide, and 7 more developer resources.'
plans:
- name: Dropwizard Plans Pricing
  plan_count: 3
  slug: dropwizard-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Dropwizard Rate Limits
  slug: dropwizard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dropwizard — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: dropwizard-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.5
  coverage:
    artifact_dirs: 13
    catalog_earned: 46.7
    catalog_earned_first_party: 0.0
    catalog_gap: 68.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 46.3
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 22.5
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
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dropwizard/dropwizard-2026-06-20T180247.png
security:
- kind: domain-security
  name: Dropwizard Domain Security
  slug: dropwizard-domain-security
  summary_line: TLSv1.3
slug: dropwizard
tags:
- API Development
- Framework
- Java
- Microservices
- REST
- Web Services
website: https://www.dropwizard.io/
---
