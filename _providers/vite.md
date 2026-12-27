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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Vite Agentic Access
  operation_count: 6
  slug: vite-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 2
apis:
- baseURL: http://localhost:5173
  baseurl_source: spec
  description: Create and manage the Vite development server
  name: Vite Dev Server API
  slug: vite-dev-server-api
- baseURL: http://localhost:5173
  baseurl_source: spec
  description: HMR-related plugin capabilities
  name: Vite Hot Module Replacement API
  slug: vite-hot-module-replacement-api
artifact_total: 18
collections:
- collection_type: open
  name: Vite JavaScript Dev Server API
  slug: open-vite-dev-server-api
- collection_type: open
  name: Vite JavaScript Dev Server Hot Module Replacement API
  slug: open-vite-hot-module-replacement-api
- collection_type: open
  name: Vite JavaScript API
  slug: open-vite-javascript-api
- collection_type: open
  name: Vite Plugin API
  slug: open-vite-plugin-api
common:
- group: commercial
  href: https://artifacts.apis.io/vite/plans/vite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vite/rate-limits/vite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vite/finops/vite-finops.yml
  title: ''
  type: FinOps
  url: finops/vite-finops.yml
- group: other
  href: https://artifacts.apis.io/vite/capabilities/vite-capability-edges.yml
  title: Vite Business Capability Map
  type: CapabilityMap
  url: capabilities/vite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vite/agentic-access/vite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vite/security/vite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vitejs.dev
- group: docs
  title: ''
  type: Documentation
  url: https://vite.dev/guide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vitejs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/vitejs/vite
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/vite_js
- group: operate
  title: ''
  type: Discord
  url: https://chat.vitejs.dev
- group: build
  title: ''
  type: npm Package
  url: https://www.npmjs.com/package/vite
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/vitejs/vite/blob/main/packages/vite/CHANGELOG.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/vitejs/vite/blob/main/LICENSE
- group: build
  title: ''
  type: Integrations
  url: https://github.com/vitejs/awesome-vite
- group: build
  title: ''
  type: SDKs
  url: https://github.com/vitejs/vite-plugin-vue
- group: build
  title: ''
  type: SDKs
  url: https://github.com/vitejs/vite-plugin-react
- group: agent
  title: ''
  type: LlmsText
  url: https://vite.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/vite/terms/vite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vite-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/vite/data-license/vite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vite-data-license.yml
created: '2025-01-08'
description: Vite is a next-generation frontend build tool that dramatically improves the frontend development experience. It provides a lightning-fast dev server using native ES modules, an optimized production build via Rolldown/Rollup, a rich plugin API, and a fully-typed JavaScript API for programmatic usage.
examples:
- key_count: 5
  name: Vite Javascript Api Build Example
  slug: vite-javascript-api-build-example
- key_count: 5
  name: Vite Javascript Api Create Server Example
  slug: vite-javascript-api-create-server-example
finops:
- has_sources: false
  method: generated
  name: Vite Finops
  primary_unit: request
  service_category: API
  slug: vite-finops
  template: true
image: https://vitejs.dev/logo.svg
json_schemas:
- name: Vite InlineConfig
  property_count: 13
  slug: vite-inline-config
json_structures:
- name: Vite Inline Config Structure
  property_count: 0
  slug: vite-inline-config-structure
jsonld:
- class_count: 8
  name: Vite Context
  property_count: 36
  slug: vite-context
layout: provider
modified: '2026-05-19'
name: Vite
nav: Providers
network: true
overview: 'Vite publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Dev Server API and Hot Module Replacement API. Tagged areas include Build Tools, Bundler, Development Server, ESM, and Frontend.


  The Vite catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vite''s developer surface includes documentation, changelog, and 19 more developer resources.'
plans:
- name: Vite Plans Pricing
  plan_count: 3
  slug: vite-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Vite Rate Limits
  slug: vite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vite — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vite-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Vite API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: vite-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.72
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 53.8
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vite/vite-2026-06-20T201105.png
security:
- kind: domain-security
  name: Vite Domain Security
  slug: vite-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: vite
tags:
- Build Tools
- Bundler
- Development Server
- ESM
- Frontend
- Hot Module Replacement
- JavaScript
- Plugin API
- TypeScript
- Vite
website: https://vitejs.dev
---
