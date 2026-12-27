---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: SuperTest is a Node.js library for testing HTTP servers by providing a high-level abstraction for HTTP assertions with a fluent API built on SuperAgent. Supports GET, POST, PUT, DELETE, PATCH HTTP met
  name: SuperTest
  slug: supertest
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/supertest/rules/supertest-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/supertest-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/supertest/json-ld/supertest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supertest-context.jsonld
- group: design
  href: https://artifacts.apis.io/supertest/vocabulary/supertest-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supertest-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/supertest/hosts/supertest-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/supertest-hosts.yml
- group: other
  href: https://artifacts.apis.io/supertest/vendors/supertest-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/supertest-vendors.yml
- group: build
  href: https://artifacts.apis.io/supertest/packages/supertest-packages.yml
  title: ''
  type: SDKs
  url: packages/supertest-packages.yml
- group: build
  href: https://artifacts.apis.io/supertest/packages/supertest-packages.yml
  title: ''
  type: Packages
  url: packages/supertest-packages.yml
- group: commercial
  href: https://artifacts.apis.io/supertest/plans/supertest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supertest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/supertest/rate-limits/supertest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/supertest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/supertest/finops/supertest-finops.yml
  title: ''
  type: FinOps
  url: finops/supertest-finops.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/forwardemail/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/forwardemail/.github/blob/main/CONTRIBUTING.md
- group: company
  title: ''
  type: Website
  url: https://github.com/ladjs/supertest
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/ladjs/supertest#readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ladjs
- group: build
  title: ''
  type: NPM Package
  url: https://www.npmjs.com/package/supertest
- group: commercial
  title: ''
  type: License
  url: https://github.com/ladjs/supertest/blob/master/LICENSE
- group: operate
  title: ''
  type: Issues
  url: https://github.com/ladjs/supertest/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/ladjs/supertest/releases
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI or other machine-readable contract found at https://www.supertest.ai
  evidence:
  - status: 404
    url: https://www.supertest.ai/openapi.json
  - status: 404
    url: https://www.supertest.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-25'
description: SuperTest is a Node.js library for testing HTTP servers by providing a high-level abstraction for HTTP assertions with a fluent API built on SuperAgent. Maintained by the Forward Email / ladjs open source organization, SuperTest allows developers to pass any http.Server or Express/Koa application and test HTTP requests and responses with chained assertions. It is widely used with Mocha, Jest, and other JavaScript testing frameworks for integration and end-to-end API testing.
examples:
- key_count: 4
  name: SuperTest Get Request Example
  slug: supertest-get-request-example
- key_count: 4
  name: SuperTest Post Request Example
  slug: supertest-post-request-example
finops:
- has_sources: false
  method: generated
  name: SuperTest Finops
  primary_unit: request
  service_category: API
  slug: supertest-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supertest.png
json_schemas:
- name: SuperTest Test Configuration
  property_count: 8
  slug: supertest-test-config
json_structures:
- name: SuperTest Test Config Structure
  property_count: 0
  slug: supertest-test-config-structure
jsonld:
- class_count: 17
  name: Supertest Context
  property_count: 3
  slug: supertest-context
layout: provider
modified: '2026-05-02'
name: SuperTest
nav: Providers
network: true
overview: 'SuperTest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Testing, Functional Testing, HTTP Testing, Node.js, and JavaScript.


  The SuperTest catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SuperTest''s developer surface includes documentation, release notes, and 17 more developer resources.'
plans:
- name: SuperTest Plans Pricing
  plan_count: 3
  slug: supertest-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: SuperTest Rate Limits
  slug: supertest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SuperTest — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: supertest-jsonschema-spectral-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    - against: base
      contribution: 4.41
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 20.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.7
    catalog_earned_first_party: 0.0
    catalog_gap: 60.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 21.3
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 22.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supertest/supertest-2026-06-20T194726.png
slug: supertest
tags:
- Testing
- Functional Testing
- HTTP Testing
- Node.js
- JavaScript
- Open Source
- API Testing
- Integration Testing
- SuperAgent
- Fluent API
---
