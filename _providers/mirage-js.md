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
- description: Mirage JS is a JavaScript library for mocking APIs. It enables frontend developers to build complete features, write realistic tests, and share working prototypes without a real backend. Mirage runs i
  name: Mirage JS
  slug: mirage-js
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mirage-js/plans/mirage-js-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mirage-js-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mirage-js/rate-limits/mirage-js-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mirage-js-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mirage-js/finops/mirage-js-finops.yml
  title: ''
  type: FinOps
  url: finops/mirage-js-finops.yml
- group: auth
  href: https://artifacts.apis.io/mirage-js/security/mirage-js-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirage-js-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://miragejs.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/miragejs/miragejs
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/pPsdsrn
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/miragejs
created: '2025-01-08'
description: Mirage JS is an open source API mocking library for JavaScript that lets you build, test, and share complete frontend features without depending on a backend. It runs alongside your frontend code as in-browser middleware, providing a built-in database, factories for seeding data, route handlers, and serializers. It is framework-agnostic and works with React, Vue, Angular, Ember, and any modern test runner. Mirage JS is itself a library (not a hosted REST API), so this entry indexes its documentation and project resources.
finops:
- has_sources: false
  method: generated
  name: Mirage JS Finops
  primary_unit: request
  service_category: API
  slug: mirage-js-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mirage-js.png
layout: provider
modified: '2026-04-28'
name: Mirage JS
nav: Providers
network: true
overview: 'Mirage JS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Mocking, Testing, JavaScript, and Open Source.


  Mirage JS''s developer surface includes GitHub presence and 7 more developer resources.'
plans:
- name: Mirage JS Plans Pricing
  plan_count: 3
  slug: mirage-js-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Mirage JS Rate Limits
  slug: mirage-js-rate-limits
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mirage-js/mirage-js-2026-06-20T185607.png
security:
- kind: domain-security
  name: Mirage JS Domain Security
  slug: mirage-js-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mirage-js
tags:
- API Mocking
- Testing
- JavaScript
- Open Source
website: https://miragejs.com/
---
