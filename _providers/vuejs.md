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
    consent_identity: signal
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
  score: 2.9
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'Core Vue.js composition and options API for building reactive user interfaces. Provides reactivity primitives (ref, reactive, computed, watch), lifecycle hooks, component system, template directives, '
  name: Vue.js Core API
  slug: vuejs-core-api
- description: Official client-side routing solution for Vue.js single-page applications. Vue Router provides declarative routing with nested routes, dynamic route matching, navigation guards, route lazy-loading, an
  name: Vue Router
  slug: vue-router
- description: The official state management library for Vue.js, designed for composability and TypeScript support. Pinia provides a simpler and more intuitive API than Vuex with stores defined using the Composition
  name: Pinia
  slug: pinia
- description: 'Next-generation frontend build tooling powering the Vue.js development experience. Vite provides near-instant server startup with native ES modules, hot module replacement (HMR), optimized production '
  name: Vite
  slug: vite
- description: Collection of essential Vue Composition Utilities for Vue.js, providing over 200 composable functions for common browser APIs, sensors, animations, state management helpers, and utility patterns. VueU
  name: VueUse
  slug: vueuse
- description: 'The intuitive Vue framework for building full-stack web applications with Vue.js. Nuxt provides server-side rendering (SSR), static site generation (SSG), file-based routing, auto-imports, and a rich '
  name: Nuxt.js
  slug: nuxtjs
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/vuejs/security/vuejs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vuejs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vuejs/plans/vuejs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vuejs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vuejs/rate-limits/vuejs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vuejs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vuejs/finops/vuejs-finops.yml
  title: ''
  type: FinOps
  url: finops/vuejs-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.vuejs.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.vuejs.org/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/vuejs/core/blob/main/CHANGELOG.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vuejs.org/about/coc.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vuejs.org/about/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://vuejs.org/support/
- group: other
  title: ''
  type: Sponsors
  url: https://vuejs.org/sponsor/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/vuejs
- group: build
  title: ''
  type: NPM
  url: https://www.npmjs.com/package/vue
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/vue
- group: operate
  title: ''
  type: Forums
  url: https://forum.vuejs.org/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/vuejs
- group: design
  href: https://artifacts.apis.io/vuejs/vocabulary/vuejs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vuejs-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/vuejs/json-schema/vuejs-component-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/vuejs-component-schema.json
- group: design
  href: https://artifacts.apis.io/vuejs/json-ld/vuejs-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/vuejs-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://vuejs.org/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://vuejs.org/llms.txt
- group: commercial
  href: https://artifacts.apis.io/vuejs/terms/vuejs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vuejs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vuejs/privacy/vuejs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vuejs-privacy-policy.yml
created: '2024-01-01'
description: Vue.js is a progressive JavaScript framework for building user interfaces and single-page applications. Created by Evan You and maintained by an open-source community, Vue.js is designed to be incrementally adoptable and focuses on the view layer. It integrates with other libraries or existing projects and powers complex single-page applications when combined with modern tooling like Vue Router, Pinia state management, and Vite build tooling. Vue.js is one of the most popular frontend frameworks with over 4 million weekly npm downloads and a rich ecosystem of components and plugins.
finops:
- has_sources: false
  method: generated
  name: Vue.js Finops
  primary_unit: request
  service_category: API
  slug: vuejs-finops
  template: true
image: https://vuejs.org/images/logo.png
json_schemas:
- name: Vue.js Component Options
  property_count: 23
  slug: vuejs-component
json_structures:
- name: Vue.js Sfc Structure
  property_count: 0
  slug: vuejs-sfc-structure
jsonld:
- class_count: 3
  name: Vuejs Context
  property_count: 17
  slug: vuejs-context
layout: provider
modified: '2026-05-03'
name: Vue.js
nav: Providers
network: true
overview: 'Vue.js is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Component-Based, Framework, Frontend, JavaScript, and Open Source.


  The Vue.js catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vue.js'' developer surface includes engineering blog, changelog, support, and 20 more developer resources.'
plans:
- name: Vue.js Plans Pricing
  plan_count: 3
  slug: vuejs-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Vue.js Rate Limits
  slug: vuejs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vue.js — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vuejs-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 27.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 23.5
    contract_quality: 20.5
    developer_ergonomics: 18.6
    discoverability: 60.7
    operational_transparency: 26.2
  previous_composite: 27.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vuejs/vuejs-2026-06-20T201149.png
security:
- kind: domain-security
  name: Vue.js Domain Security
  slug: vuejs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: vuejs
tags:
- Component-Based
- Framework
- Frontend
- JavaScript
- Open Source
- UI
website: https://www.vuejs.org/
---
