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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Netflix Zuul is an L7 application gateway built on Netty that provides dynamic routing, load balancing, authentication, monitoring, and resiliency for edge services. Zuul 3.x is the current release, s
  name: Netflix Zuul Gateway
  slug: netflix-zuul-gateway
- description: The Zuul Filters API provides the core extension point for building custom logic into the Zuul gateway pipeline. Developers implement inbound, endpoint, and outbound filters using synchronous or async
  name: Netflix Zuul Filters API
  slug: netflix-zuul-filters-api
- description: Zuul Push Messaging enables server-to-client push communications over WebSockets and Server Sent Events (SSE). It provides a PushConnectionRegistry for managing connected clients and supports distribu
  name: Netflix Zuul Push Messaging
  slug: netflix-zuul-push-messaging
- description: Netflix Zuul is a gateway service that provides dynamic routing, monitoring, resiliency, and security.
  name: Netflix Zuul
  slug: zuul
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/netflix-zuul/plans/netflix-zuul-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netflix-zuul-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/netflix-zuul/rate-limits/netflix-zuul-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netflix-zuul-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netflix-zuul/finops/netflix-zuul-finops.yml
  title: ''
  type: FinOps
  url: finops/netflix-zuul-finops.yml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Netflix/zuul/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://github.com/Netflix/zuul
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Netflix
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Netflix/zuul
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Netflix/zuul/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Netflix/zuul/wiki/Getting-Started-3.0
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Netflix/zuul/releases
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/Netflix/zuul/issues
- group: company
  title: ''
  type: Blog
  url: https://netflixtechblog.com/open-sourcing-zuul-2-82ea476cb2b3
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/netflix-zuul
- group: build
  title: ''
  type: Integrations
  url: https://netflixtechblog.com/integrations
- group: commercial
  href: https://artifacts.apis.io/netflix-zuul/terms/netflix-zuul-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/netflix-zuul-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/netflix-zuul/data-license/netflix-zuul-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/netflix-zuul-data-license.yml
created: '2026-03-16'
description: Netflix Zuul is an open-source L7 application gateway that provides dynamic routing, monitoring, resiliency, and security for edge services. Originally developed by Netflix, Zuul 2 uses Netty for non-blocking I/O and is commonly used as an API gateway and edge service.
finops:
- has_sources: false
  method: generated
  name: Netflix Zuul Finops
  primary_unit: request
  service_category: API
  slug: netflix-zuul-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netflix-zuul.png
layout: provider
modified: '2026-04-28'
name: Netflix Zuul
nav: Providers
network: true
overview: 'Netflix Zuul is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Gateway, Edge Service, Netflix, and Open Source.


  Netflix Zuul''s developer surface includes documentation, getting-started guide, changelog, engineering blog, Stack Overflow tag, and 11 more developer resources.'
plans:
- name: Netflix Zuul Plans Pricing
  plan_count: 3
  slug: netflix-zuul-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Netflix Zuul Rate Limits
  slug: netflix-zuul-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: base
      contribution: 0.69
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 60.7
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 16.5
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netflix-zuul/netflix-zuul-2026-06-20T190156.png
slug: netflix-zuul
tags:
- API Gateway
- Edge Service
- Netflix
- Open Source
---
