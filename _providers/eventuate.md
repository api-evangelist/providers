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
  score: 16.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Eventuate Agentic Access
  operation_count: 10
  slug: eventuate-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The Entities API from Eventuate — 2 operation(s) for entities.
  name: Eventuate Entities API
  slug: eventuate-entities-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The Events API from Eventuate — 1 operation(s) for events.
  name: Eventuate Events API
  slug: eventuate-events-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The Subscriptions API from Eventuate — 4 operation(s) for subscriptions.
  name: Eventuate Subscriptions API
  slug: eventuate-subscriptions-api
- baseURL_template: '{baseUrl}'
  baseurl_source: spec_template
  description: The System API from Eventuate — 1 operation(s) for system.
  name: Eventuate System API
  slug: eventuate-system-api
artifact_total: 15
collections:
- collection_type: open
  name: Eventuate REST API
  slug: open-eventuate-api
- collection_type: open
  name: Eventuate REST Entities API
  slug: open-eventuate-entities-api
- collection_type: open
  name: Eventuate REST Entities Events API
  slug: open-eventuate-events-api
- collection_type: open
  name: Eventuate REST Entities Subscriptions API
  slug: open-eventuate-subscriptions-api
- collection_type: open
  name: Eventuate REST Entities System API
  slug: open-eventuate-system-api
common:
- group: commercial
  href: https://artifacts.apis.io/eventuate/plans/eventuate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eventuate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eventuate/rate-limits/eventuate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eventuate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eventuate/finops/eventuate-finops.yml
  title: ''
  type: FinOps
  url: finops/eventuate-finops.yml
- group: agent
  href: https://artifacts.apis.io/eventuate/agentic-access/eventuate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eventuate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eventuate/security/eventuate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventuate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eventuate.io/
- group: docs
  title: ''
  type: Documentation
  url: https://eventuate.io/docs/general/getting-started.html
- group: start
  title: ''
  type: GettingStarted
  url: https://eventuate.io/exampleapps.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/eventuate-tram
- group: company
  title: ''
  type: Blog
  url: https://eventuate.io/news.html
created: '2026-03-26'
description: Eventuate is a platform for developing transactional microservices using event sourcing and CQRS patterns, providing frameworks for managing distributed data consistency across services without two-phase commit.
finops:
- has_sources: false
  method: generated
  name: Eventuate Finops
  primary_unit: request
  service_category: API
  slug: eventuate-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eventuate.png
layout: provider
modified: '2026-05-19'
name: Eventuate
nav: Providers
network: true
overview: 'Eventuate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Entities API, Events API, Subscriptions API, and 1 more. Tagged areas include CQRS, Distributed Data, Event Sourcing, Event-Driven, and Microservices.


  The Eventuate catalog on APIs.io includes 1 Spectral governance ruleset.


  Eventuate''s developer surface includes documentation, getting-started guide, GitHub presence, engineering blog, and 6 more developer resources.'
plans:
- name: Eventuate Plans Pricing
  plan_count: 3
  slug: eventuate-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Eventuate Rate Limits
  slug: eventuate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Eventuate API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 1
  slug: eventuate-rules
score:
  band: emerging
  composite: 21.5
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
    base: 24.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.47
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.8
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 21.5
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
screenshot: https://apis.io/screenshots/eventuate/eventuate-2026-06-20T180901.png
security:
- kind: domain-security
  name: Eventuate Domain Security
  slug: eventuate-domain-security
  summary_line: TLSv1.3
slug: eventuate
tags:
- CQRS
- Distributed Data
- Event Sourcing
- Event-Driven
- Microservices
- Sagas
website: https://eventuate.io/
---
