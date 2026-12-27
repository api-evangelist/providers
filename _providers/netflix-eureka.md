---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 2
  name: Netflix Eureka Agentic Access
  operation_count: 13
  slug: netflix-eureka-agentic-access
  summary_line: 13 operations · 6 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: http://localhost:8761/eureka
  baseurl_source: declared
  description: Query registered applications
  name: Netflix Eureka Applications API
  slug: netflix-eureka-applications-api
- baseURL: http://localhost:8761/eureka
  baseurl_source: declared
  description: Manage service instances
  name: Netflix Eureka Instances API
  slug: netflix-eureka-instances-api
- baseURL: http://localhost:8761/eureka
  baseurl_source: declared
  description: Virtual IP address based queries
  name: Netflix Eureka VIP API
  slug: netflix-eureka-vip-api
artifact_total: 12
collections:
- collection_type: open
  name: Netflix Eureka REST API
  slug: open-eureka-rest-api
- collection_type: open
  name: Netflix Eureka REST Applications API
  slug: open-netflix-eureka-applications-api
- collection_type: open
  name: Netflix Eureka REST Applications Instances API
  slug: open-netflix-eureka-instances-api
- collection_type: open
  name: Netflix Eureka REST Applications VIP API
  slug: open-netflix-eureka-vip-api
common:
- group: commercial
  href: https://artifacts.apis.io/netflix-eureka/plans/netflix-eureka-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netflix-eureka-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/netflix-eureka/rate-limits/netflix-eureka-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netflix-eureka-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netflix-eureka/finops/netflix-eureka-finops.yml
  title: ''
  type: FinOps
  url: finops/netflix-eureka-finops.yml
- group: other
  href: https://artifacts.apis.io/netflix-eureka/capabilities/netflix-eureka-capability-edges.yml
  title: Netflix Eureka Business Capability Map
  type: CapabilityMap
  url: capabilities/netflix-eureka-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/netflix-eureka/agentic-access/netflix-eureka-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netflix-eureka-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/Netflix/eureka
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Netflix/eureka/wiki
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Netflix
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Netflix/eureka/wiki/Getting-Started
- group: operate
  title: ''
  type: FAQ
  url: https://github.com/Netflix/eureka/wiki/Eureka-2.0-Motivations
- group: operate
  title: ''
  type: Issues
  url: https://github.com/Netflix/eureka/issues
created: '2026-03-26'
description: Netflix Eureka is a RESTful service registry used for service discovery, load balancing, and failover of middle-tier servers in microservice and cloud-native architectures, originally built for the AWS cloud.
finops:
- has_sources: false
  method: generated
  name: Netflix Eureka Finops
  primary_unit: request
  service_category: API
  slug: netflix-eureka-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netflix-eureka.png
layout: provider
modified: '2026-05-19'
name: Netflix Eureka
nav: Providers
network: true
overview: 'Netflix Eureka publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Applications API, Instances API, and VIP API. Tagged areas include Cloud-Native, Failover, Java, Load Balancing, and Microservices.


  The Netflix Eureka catalog on APIs.io includes 1 Spectral governance ruleset.


  Netflix Eureka''s developer surface includes documentation, getting-started guide, FAQ, and 8 more developer resources.'
plans:
- name: Netflix Eureka Plans Pricing
  plan_count: 3
  slug: netflix-eureka-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Netflix Eureka Rate Limits
  slug: netflix-eureka-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Netflix Eureka API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: netflix-eureka-rules
score:
  band: emerging
  composite: 23.9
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
    base: 26.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.1
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 23.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
screenshot: https://apis.io/screenshots/netflix-eureka/netflix-eureka-2026-06-20T190154.png
slug: netflix-eureka
tags:
- Cloud-Native
- Failover
- Java
- Load Balancing
- Microservices
- Netflix
- Service Discovery
- Service Registry
---
