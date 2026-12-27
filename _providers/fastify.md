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
api_count: 1
apis:
- description: Fastify is a fast and low-overhead web framework for Node.js, designed for building high-performance APIs and microservices. It features a powerful plugin architecture, JSON Schema-based request and r
  name: Fastify
  slug: fastify
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/fastify/plans/fastify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fastify/rate-limits/fastify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fastify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fastify/finops/fastify-finops.yml
  title: ''
  type: FinOps
  url: finops/fastify-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/fastify/fastify/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/fastify/fastify/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/fastify/fastify/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/fastify/fastify/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/fastify/fastify/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/fastify/fastify/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/fastify/security/fastify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastify-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fastify-dev
- group: company
  title: ''
  type: Website
  url: https://fastify.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://fastify.dev/docs/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://fastify.dev/docs/latest/Guides/Getting-Started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fastify
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/fastify/fastify
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@fastifyjs
- group: build
  title: ''
  type: Plugins
  url: https://fastify.dev/ecosystem/
- group: other
  title: ''
  type: Benchmarks
  url: https://fastify.dev/benchmarks/
- group: build
  title: ''
  type: Integrations
  url: https://fastify.dev/ecosystem/
- group: agent
  title: ''
  type: LlmsText
  url: https://fastify.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/fastify/terms/fastify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fastify-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/fastify/data-license/fastify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fastify-data-license.yml
created: '2026-03-26'
description: Fastify is a fast and low-overhead web framework for Node.js, designed for building high-performance APIs and microservices. It features a powerful plugin architecture, JSON Schema-based request and response validation, automatic serialization, comprehensive logging with Pino, and TypeScript support out of the box.
finops:
- has_sources: false
  method: generated
  name: Fastify Finops
  primary_unit: request
  service_category: API
  slug: fastify-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fastify.png
json_schemas:
- name: Fastify Plugin and Server Configuration
  property_count: 18
  slug: fastify-plugin-config
- name: Fastify Route Schema Definition
  property_count: 10
  slug: fastify-route
layout: provider
modified: '2026-04-28'
name: Fastify
nav: Providers
network: true
overview: 'Fastify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Framework, High Performance, JavaScript, JSON Schema, and Node.js.


  The Fastify catalog on APIs.io includes 1 Spectral governance ruleset.


  Fastify''s developer surface includes documentation, getting-started guide, engineering blog, and 20 more developer resources.'
plans:
- name: Fastify Plans Pricing
  plan_count: 3
  slug: fastify-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Fastify Rate Limits
  slug: fastify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fastify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fastify-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: 7.7
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 23.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.64
  coverage:
    artifact_dirs: 14
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 14.3
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 29.6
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
screenshot: https://apis.io/screenshots/fastify/fastify-2026-06-20T181051.png
security:
- kind: domain-security
  name: Fastify Domain Security
  slug: fastify-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fastify
tags:
- Framework
- High Performance
- JavaScript
- JSON Schema
- Node.js
- TypeScript
website: https://fastify.dev/
---
