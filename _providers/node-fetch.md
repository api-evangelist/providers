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
- description: node-fetch is a lightweight module that brings the Fetch API to Node.js for making HTTP requests.
  name: Node-Fetch
  slug: node-fetch
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/node-fetch/plans/node-fetch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/node-fetch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/node-fetch/rate-limits/node-fetch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/node-fetch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/node-fetch/finops/node-fetch-finops.yml
  title: ''
  type: FinOps
  url: finops/node-fetch-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/node-fetch/node-fetch/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/node-fetch/node-fetch/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/node-fetch/node-fetch/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/node-fetch/node-fetch/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/node-fetch/node-fetch/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/node-fetch/node-fetch/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://github.com/node-fetch/node-fetch
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/node-fetch/node-fetch#readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/node-fetch
created: '2026-03-27'
description: node-fetch is a lightweight module that brings the Fetch API to Node.js for making HTTP requests. It is a client library, not an API service, and provides a window.fetch-compatible interface for server-side JavaScript.
finops:
- has_sources: false
  method: generated
  name: Node-Fetch Finops
  primary_unit: request
  service_category: API
  slug: node-fetch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/node-fetch.png
layout: provider
modified: '2026-04-28'
name: Node-Fetch
nav: Providers
network: true
overview: 'Node-Fetch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Clients, Fetch API, HTTP Client, and Node.js.


  Node-Fetch''s developer surface includes documentation and 11 more developer resources.'
plans:
- name: Node-Fetch Plans Pricing
  plan_count: 3
  slug: node-fetch-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Node-Fetch Rate Limits
  slug: node-fetch-rate-limits
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: base
      contribution: 8.44
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.7
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 22.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/node-fetch/node-fetch-2026-06-20T190351.png
slug: node-fetch
tags:
- Clients
- Fetch API
- HTTP Client
- Node.js
---
