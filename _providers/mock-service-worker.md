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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Mock Service Worker (MSW) is an open-source library for mocking REST, GraphQL, WebSocket, and Server-Sent Events APIs at the network level. It provides setupWorker for browser environments and setupSe
  name: Mock Service Worker
  slug: msw
artifact_total: 9
common:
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
- group: company
  title: ''
  type: Blog
  url: https://mswjs.io/rss.xml
- group: commercial
  href: https://artifacts.apis.io/mock-service-worker/data-license/mock-service-worker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mock-service-worker-data-license.yml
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
overview: 'Mock Service Worker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Mocking, GraphQL, HTTP, Mock Servers, and Mocking.


  The Mock Service Worker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mock Service Worker''s developer surface includes documentation, getting-started guide, GitHub presence, code examples, engineering blog, and 13 more developer resources.'
plans:
- name: Mock Service Worker Plans Pricing
  plan_count: 3
  slug: mock-service-worker-plans-pricing
random_paper: 11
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
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 19.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 13
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 9.8
    contract_quality: 15.7
    developer_ergonomics: 28.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mock-service-worker/mock-service-worker-2026-06-20T185631.png
security:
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
