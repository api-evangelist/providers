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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Stoplight Elements Agentic Access
  operation_count: 6
  slug: elements-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://stoplight.io
  baseurl_source: spec
  description: Configuration props and attributes for the Stoplight Elements API component controlling layout, visibility, Try It behavior, routing, and OpenAPI specification loading.
  name: Stoplight Elements Configuration API
  slug: elements-configuration-api
- baseURL: https://stoplight.io
  baseurl_source: spec
  description: Integration and embedding guides for using Elements in React, Angular, and plain HTML via Web Components or CDN.
  name: Stoplight Elements Integration API
  slug: elements-integration-api
artifact_total: 13
collections:
- collection_type: open
  name: Stoplight Elements Configuration API
  slug: open-elements-configuration-api
- collection_type: open
  name: Stoplight Elements API
  slug: open-elements-elements
- collection_type: open
  name: Stoplight Elements Configuration Integration API
  slug: open-elements-integration-api
common:
- group: commercial
  href: https://artifacts.apis.io/elements/plans/elements-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elements-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elements/rate-limits/elements-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elements-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/elements/finops/elements-finops.yml
  title: ''
  type: FinOps
  url: finops/elements-finops.yml
- group: agent
  href: https://artifacts.apis.io/elements/agentic-access/elements-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elements-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/elements/security/elements-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elements-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stoplight
- group: docs
  title: Stoplight Elements Documentation
  type: Documentation
  url: https://docs.stoplight.io/docs/elements
- group: build
  title: Stoplight Elements GitHub Repository
  type: GitHub
  url: https://github.com/stoplightio/elements
- group: build
  title: Stoplight Elements npm Package
  type: npm
  url: https://www.npmjs.com/package/@stoplight/elements
- group: other
  title: Stoplight Elements CDN Bundle
  type: CDN
  url: https://unpkg.com/@stoplight/elements/web-components.min.js
- group: start
  title: Stoplight Elements Getting Started with React
  type: GettingStarted
  url: https://docs.stoplight.io/docs/elements/b074dc07b3bae-getting-started-with-elements-in-react
- group: start
  title: Stoplight Elements Getting Started with Web Components
  type: GettingStarted
  url: https://docs.stoplight.io/docs/elements/19a7f9f0cbf23-getting-started-with-web-component
- group: start
  title: Stoplight Elements Getting Started with Angular
  type: GettingStarted
  url: https://docs.stoplight.io/docs/elements/507fb7fab9b7d-getting-started-with-elements-in-angular
- group: docs
  title: Stoplight Elements Configuration Options
  type: Reference
  url: https://docs.stoplight.io/docs/elements/ZG9jOjMyNjU5MTM-elements-configuration-options
- group: company
  title: Stoplight Open Source Website
  type: Website
  url: https://stoplight.io/open-source/elements
- group: operate
  title: Stoplight Elements Changelog
  type: ChangeLog
  url: https://github.com/stoplightio/elements/blob/main/CHANGELOG.md
- group: commercial
  title: Stoplight Elements License (Apache 2.0)
  type: License
  url: https://github.com/stoplightio/elements/blob/main/LICENSE
- group: docs
  href: https://artifacts.apis.io/elements/json-schema/elements-configuration-schema.json
  title: Stoplight Elements Configuration JSON Schema
  type: JSONSchema
  url: json-schema/elements-configuration-schema.json
- group: design
  href: https://artifacts.apis.io/elements/json-ld/elements-context.jsonld
  title: Stoplight Elements JSON-LD Context
  type: JSONLD
  url: json-ld/elements-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://stoplight.io/integrations
created: '2026-03-18'
description: Stoplight Elements is an open-source API documentation component library for rendering OpenAPI specifications interactively. It provides embeddable React and Web Components that produce beautiful, interactive API reference documentation from any OpenAPI 2.0, 3.0, or 3.1 document, with support for a Try It console, code sample generation, sidebar and stacked layouts, and internal operation filtering.
finops:
- has_sources: false
  method: generated
  name: Stoplight Elements Finops
  primary_unit: request
  service_category: API
  slug: elements-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elements.png
json_schemas:
- name: Stoplight Elements Configuration
  property_count: 20
  slug: elements-configuration
jsonld:
- class_count: 0
  name: Elements Context
  property_count: 7
  slug: elements-context
layout: provider
modified: '2026-05-19'
name: Stoplight Elements
nav: Providers
network: true
overview: 'Stoplight Elements publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Configuration API and Integration API. Tagged areas include API Documentation, Developer Tools, Documentation, Interactive Docs, and OpenAPI.


  The Stoplight Elements catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stoplight Elements'' developer surface includes documentation, GitHub presence, getting-started guide, changelog, and 16 more developer resources.'
plans:
- name: Stoplight Elements Plans Pricing
  plan_count: 3
  slug: elements-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Stoplight Elements Rate Limits
  slug: elements-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stoplight Elements — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: elements-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 29.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 51.7
    catalog_earned_first_party: 0.0
    catalog_gap: 63.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 58.4
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/elements/elements-2026-06-20T180557.png
security:
- kind: domain-security
  name: Stoplight Elements Domain Security
  slug: elements-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elements
tags:
- API Documentation
- Developer Tools
- Documentation
- Interactive Docs
- OpenAPI
- React
- Web Components
website: https://stoplight.io/open-source/elements
---
