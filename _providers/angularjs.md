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
- description: The AngularJS (Angular.js, version 1.x) core framework API for building dynamic single-page web applications using JavaScript. AngularJS introduced the MVC pattern to front-end development, two-way da
  name: AngularJS Core API
  slug: angularjs-core-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/angularjs/plans/angularjs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/angularjs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/angularjs/rate-limits/angularjs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/angularjs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/angularjs/finops/angularjs-finops.yml
  title: ''
  type: FinOps
  url: finops/angularjs-finops.yml
- group: auth
  href: https://artifacts.apis.io/angularjs/security/angularjs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angularjs-domain-security.yml
- group: company
  title: AngularJS Website
  type: Website
  url: https://angularjs.org/
- group: docs
  title: AngularJS API Documentation
  type: Documentation
  url: https://docs.angularjs.org/api
- group: build
  title: AngularJS GitHub Repository
  type: GitHub
  url: https://github.com/angular/angular.js
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://docs.angularjs.org/misc/started
- group: docs
  title: Developer Guide
  type: Guide
  url: https://docs.angularjs.org/guide
- group: other
  title: AngularJS Downloads
  type: Download
  url: https://code.angularjs.org
- group: other
  title: AngularJS CDN
  type: CDN
  url: https://ajax.googleapis.com/ajax/libs/angularjs/
- group: company
  title: Angular Blog
  type: Blog
  url: https://blog.angular.io
- group: operate
  title: Stack Overflow AngularJS Tag
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/angularjs
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/angular/angular.js/blob/master/LICENSE
- group: docs
  title: Migration Guide to Modern Angular
  type: Guide
  url: https://docs.angularjs.org/misc/migrate
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.angularjs.org/llms.txt
- group: commercial
  href: https://artifacts.apis.io/angularjs/data-license/angularjs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/angularjs-data-license.yml
created: '2024-01-01'
description: AngularJS (Angular.js, version 1.x) is the original Angular JavaScript framework for building dynamic single-page web applications, created by Google. It introduced MVC patterns to front-end development with two-way data binding, dependency injection, directives, filters, services, and controllers. AngularJS reached End of Life on December 31, 2021 and is no longer actively maintained. Developers should migrate to the modern Angular framework (v14+).
finops:
- has_sources: false
  method: generated
  name: AngularJS Finops
  primary_unit: request
  service_category: API
  slug: angularjs-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/angularjs.png
layout: provider
modified: '2026-04-19'
name: AngularJS
nav: Providers
network: true
overview: 'AngularJS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include End of Life, Framework, Frontend, Google, and JavaScript.


  AngularJS''s developer surface includes documentation, GitHub presence, getting-started guide, engineering blog, Stack Overflow tag, and 12 more developer resources.'
plans:
- name: AngularJS Plans Pricing
  plan_count: 3
  slug: angularjs-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: AngularJS Rate Limits
  slug: angularjs-rate-limits
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 11.9
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/angularjs/angularjs-2026-06-20T172000.png
security:
- kind: domain-security
  name: AngularJS Domain Security
  slug: angularjs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: angularjs
tags:
- End of Life
- Framework
- Frontend
- Google
- JavaScript
- Legacy
- MVC
- Open Source
- Single Page Application
website: https://angularjs.org/
---
