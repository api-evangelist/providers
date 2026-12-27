---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Mock Service Worker (MSW) is an open-source library for mocking REST, GraphQL, WebSocket, and Server-Sent Events APIs at the network level. It provides setupWorker for browser environments and setupSe
  name: Mock Service Worker
  slug: msw
- description: Mock Service Worker API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-11); not the provider's own document.
  name: Mock Service Worker API
  slug: mock-service-worker-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/mock-service-worker/rules/mock-service-worker-rules.yml
  title: ''
  type: Spectral
  url: rules/mock-service-worker-rules.yml
- group: design
  href: https://artifacts.apis.io/mock-service-worker/vocabulary/mock-service-worker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mock-service-worker-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mock-service-worker/data-model/mock-service-worker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mock-service-worker-data-model.yml
- group: design
  href: https://artifacts.apis.io/mock-service-worker/conformance/mock-service-worker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mock-service-worker-conformance.yml
- group: design
  href: https://artifacts.apis.io/mock-service-worker/rules/mock-service-worker-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mock-service-worker-jsonschema-spectral-rules.yml
- group: operate
  href: https://artifacts.apis.io/mock-service-worker/changelog/mock-service-worker-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mock-service-worker-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mock-service-worker/authentication/mock-service-worker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mock-service-worker-authentication.yml
- group: other
  href: https://artifacts.apis.io/mock-service-worker/hosts/mock-service-worker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mock-service-worker-hosts.yml
- group: other
  href: https://artifacts.apis.io/mock-service-worker/vendors/mock-service-worker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mock-service-worker-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/mock-service-worker/plans/mock-service-worker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mock-service-worker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mock-service-worker/rate-limits/mock-service-worker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mock-service-worker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mock-service-worker/finops/mock-service-worker-finops.yml
  title: ''
  type: FinOps
  url: finops/mock-service-worker-finops.yml
- group: auth
  href: https://artifacts.apis.io/mock-service-worker/security/mock-service-worker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mock-service-worker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mswjs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mswjs.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://mswjs.io/docs/quick-start
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mswjs/msw
- group: build
  title: ''
  type: Examples
  url: https://github.com/mswjs/examples
- group: build
  title: ''
  type: NPM
  url: https://www.npmjs.com/package/msw
- group: operate
  title: ''
  type: Discord
  url: https://kettanaito.com/discord
- group: other
  title: ''
  type: Sponsor
  url: https://github.com/sponsors/mswjs
- group: other
  title: ''
  type: OpenCollective
  url: https://opencollective.com/mswjs
- group: commercial
  title: ''
  type: License
  url: https://github.com/mswjs/msw/blob/main/LICENSE.md
- group: design
  href: https://artifacts.apis.io/mock-service-worker/json-ld/mock-service-worker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mock-service-worker-context.jsonld
- group: docs
  href: https://artifacts.apis.io/mock-service-worker/json-schema/mock-service-worker-handler-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/mock-service-worker-handler-schema.json
- group: build
  title: ''
  type: Integrations
  url: https://mswjs.io/ecosystem
- group: company
  title: ''
  type: Blog
  url: https://mswjs.io/rss.xml
- group: commercial
  href: https://artifacts.apis.io/mock-service-worker/data-license/mock-service-worker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mock-service-worker-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Documentation is served as a JavaScript-rendered VitePress site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://mswjs.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2025-01-08'
description: Mock Service Worker (MSW) is an industry-standard, open-source API mocking library for the browser and Node.js. MSW intercepts outgoing requests at the network level using Service Workers in browsers and a request interception algorithm in Node.js, allowing developers to write client-agnostic mocks for HTTP, GraphQL, WebSocket, and Server-Sent Events and reuse them across any framework, tool, or environment for development, testing, and debugging.
finops:
- has_sources: false
  method: generated
  name: Mock Service Worker Finops
  primary_unit: request
  service_category: API
  slug: mock-service-worker-finops
  template: true
graphqls:
- description: Mock Service Worker (MSW) is an open-source library for mocking REST, GraphQL, WebSocket, and Server-Sent Events APIs at the network level. It provides setupWorker for browser environments and setupSe
  name: Mock Service Worker GraphQL API
  slug: mock-service-worker-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mock-service-worker.png
json_schemas:
- name: GetUserResponse
  property_count: 3
  slug: mock-service-worker-get-user-response
- name: Mock Service Worker Handler
  property_count: 0
  slug: mock-service-worker-handler
jsonld:
- class_count: 4
  name: Mock Service Worker Context
  property_count: 0
  slug: mock-service-worker-context
layout: provider
modified: '2026-04-28'
name: Mock Service Worker
nav: Providers
network: true
overview: 'Mock Service Worker is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Mocking, GraphQL, HTTP, Mock Servers, and Mocking.


  The Mock Service Worker catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Mock Service Worker''s developer surface includes changelog, authentication, documentation, getting-started guide, GitHub presence, code examples, engineering blog, and 21 more developer resources.'
plans:
- name: Mock Service Worker Plans Pricing
  plan_count: 3
  slug: mock-service-worker-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Mock Service Worker Rate Limits
  slug: mock-service-worker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mock Service Worker — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mock-service-worker-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Mock Service Worker API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: mock-service-worker-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 26.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.35
  coverage:
    artifact_dirs: 26
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 21.6
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 26.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mock-service-worker/mock-service-worker-2026-06-20T185631.png
security:
- kind: authentication
  name: Mock Service Worker Authentication
  slug: mock-service-worker-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mock Service Worker Domain Security
  slug: mock-service-worker-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mock-service-worker
tags:
- API Mocking
- GraphQL
- HTTP
- Mock Servers
- Mocking
- Service Worker
- Testing
- WebSocket
website: https://mswjs.io/
---
