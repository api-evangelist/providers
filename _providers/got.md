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
- description: Got is a human-friendly and powerful HTTP request library for Node.js with support for streams, retries, and pagination.
  name: Got
  slug: got
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/got/hosts/got-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/got-hosts.yml
- group: other
  href: https://artifacts.apis.io/got/vendors/got-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/got-vendors.yml
- group: build
  href: https://artifacts.apis.io/got/packages/got-packages.yml
  title: ''
  type: SDKs
  url: packages/got-packages.yml
- group: build
  href: https://artifacts.apis.io/got/packages/got-packages.yml
  title: ''
  type: Packages
  url: packages/got-packages.yml
- group: commercial
  href: https://artifacts.apis.io/got/plans/got-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/got-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/got/rate-limits/got-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/got-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/got/finops/got-finops.yml
  title: ''
  type: FinOps
  url: finops/got-finops.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/sindresorhus/got
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/sindresorhus/got#readme
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sindresorhus/got
- group: build
  title: ''
  type: NPM
  url: https://www.npmjs.com/package/got
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/sindresorhus/got#usage
- group: operate
  title: ''
  type: Support
  url: https://github.com/sindresorhus/got/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/sindresorhus/got/blob/main/license
- group: commercial
  href: https://artifacts.apis.io/got/data-license/got-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/got-data-license.yml
coverage:
  checked: '2026-12-22'
  detail: Got is a client library, not a software service offering an API.
  evidence:
  - status: 200
    url: https://github.com/sindresorhus/got
  reason: not-a-software-company
  state: none
created: '2026-03-27'
description: Got is a human‑friendly and powerful HTTP request library for Node.js, offering features such as streaming support, automatic retries, pagination handling, cookie management, and advanced timeout control. It simplifies making HTTP calls with a clean API, works in both CommonJS and ESM environments, and includes built‑in support for proxies, redirects, and request/response hooks, making it suitable for a wide range of applications from simple scripts to complex services.
finops:
- has_sources: false
  method: generated
  name: Got Finops
  primary_unit: request
  service_category: API
  slug: got-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/got.png
layout: provider
modified: '2026-04-28'
name: Got
nav: Providers
network: true
overview: 'Got is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Clients, HTTP Client, Node.js, HTTP, and Request.


  Got''s developer surface includes documentation, GitHub presence, getting-started guide, support, and 11 more developer resources.'
plans:
- name: Got Plans Pricing
  plan_count: 3
  slug: got-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Got Rate Limits
  slug: got-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.76
      facet: regulatory
      mean: 18.4
      score: 0.0
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.44
  coverage:
    artifact_dirs: 13
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.7
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 10.7
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/got/got-2026-06-20T182254.png
slug: got
tags:
- Clients
- HTTP Client
- Node.js
- HTTP
- Request
- Library
---
