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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Moleculer is a fast, modern, and powerful microservices framework for Node.js. It provides built-in service discovery, load balancing, fault tolerance with circuit breaker, request retries, distribute
  name: Moleculer
  slug: moleculer
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/moleculer/plans/moleculer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moleculer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moleculer/rate-limits/moleculer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moleculer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moleculer/finops/moleculer-finops.yml
  title: ''
  type: FinOps
  url: finops/moleculer-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://medium.com/moleculer
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/moleculer
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/moleculerjs/moleculer/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/moleculerjs/moleculer/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/moleculerjs/moleculer/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/moleculerjs/moleculer/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/moleculerjs/moleculer/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/moleculerjs/moleculer/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/moleculer/security/moleculer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moleculer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moleculer.services/
- group: docs
  title: ''
  type: Documentation
  url: https://moleculer.services/docs/0.14/
- group: start
  title: ''
  type: GettingStarted
  url: https://moleculer.services/docs/0.14/usage.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moleculerjs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/moleculerjs/moleculer
- group: build
  title: ''
  type: Examples
  url: https://github.com/moleculerjs/moleculer-examples
- group: agent
  title: ''
  type: LlmsText
  url: https://moleculer.services/llms.txt
- group: commercial
  href: https://artifacts.apis.io/moleculer/data-license/moleculer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moleculer-data-license.yml
created: '2026-03-26'
description: Moleculer is a fast, modern, and powerful microservices framework for Node.js. It provides built-in service discovery, load balancing, fault tolerance with circuit breaker, request retries, distributed event handling, and support for multiple serializers and transporters including NATS, Redis, MQTT, and AMQP.
finops:
- has_sources: false
  method: generated
  name: Moleculer Finops
  primary_unit: request
  service_category: API
  slug: moleculer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moleculer.png
json_schemas:
- name: Moleculer Broker Configuration
  property_count: 24
  slug: moleculer-config
- name: Moleculer Service Schema
  property_count: 13
  slug: moleculer-service
layout: provider
modified: '2026-10-06'
name: Moleculer
nav: Providers
network: true
overview: 'Moleculer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fault Tolerance, Framework, JavaScript, Load Balancing, and Microservices.


  The Moleculer catalog on APIs.io includes 1 Spectral governance ruleset.


  Moleculer''s developer surface includes engineering blog, documentation, getting-started guide, code examples, and 16 more developer resources.'
plans:
- name: Moleculer Plans Pricing
  plan_count: 3
  slug: moleculer-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Moleculer Rate Limits
  slug: moleculer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Moleculer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: moleculer-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: 7.59
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 24.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.62
  coverage:
    artifact_dirs: 12
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 22.1
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 30.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moleculer/moleculer-2026-06-20T185709.png
security:
- kind: domain-security
  name: Moleculer Domain Security
  slug: moleculer-domain-security
  summary_line: TLSv1.3 · HSTS
slug: moleculer
tags:
- Fault Tolerance
- Framework
- JavaScript
- Load Balancing
- Microservices
- Node.js
- Service Discovery
website: https://moleculer.services/
---
