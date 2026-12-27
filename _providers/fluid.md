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
- description: Fluid is a CSS framework that provides a responsive grid system, UI components, and utility classes for building flexible and adaptive web layouts. It uses ITCSS architecture for its file and folder s
  name: Fluid CSS Framework
  slug: fluid-css-framework
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/fluid/hosts/fluid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluid-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluid/vendors/fluid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluid-vendors.yml
- group: build
  href: https://artifacts.apis.io/fluid/packages/fluid-packages.yml
  title: ''
  type: Packages
  url: packages/fluid-packages.yml
- group: commercial
  href: https://artifacts.apis.io/fluid/plans/fluid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fluid/rate-limits/fluid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fluid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fluid/finops/fluid-finops.yml
  title: ''
  type: FinOps
  url: finops/fluid-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/fluid-framework/Fluid/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/fluid-framework/Fluid/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/fluid-framework/Fluid/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/fluid-framework/Fluid/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://github.com/fluid-framework/Fluid
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fluid-framework
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/fluid-framework/Fluid-docs
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/fluid-css
coverage:
  checked: '2026-11-12'
  detail: Fluid is an open-source CSS framework (npm fluid-css 0.20.2, 2020-07-09) hosted only on GitHub with no web API, and its candidate site fluid-framework.com does not resolve.
  evidence:
  - status: 200
    url: https://github.com/fluid-framework/Fluid
  - status: 0
    url: https://fluid-framework.com
  reason: no-developer-program
  state: none
created: '2025-01-01'
description: A responsive front-end framework for building flexible and adaptive web layouts.
finops:
- has_sources: false
  method: generated
  name: Fluid Finops
  primary_unit: request
  service_category: API
  slug: fluid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fluid.png
layout: provider
modified: '2026-04-28'
name: Fluid
nav: Providers
network: true
overview: 'Fluid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CSS Framework, Frontend, and Responsive Design.


  Fluid''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: Fluid Plans Pricing
  plan_count: 3
  slug: fluid-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Fluid Rate Limits
  slug: fluid-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: base
      contribution: 2.74
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 12.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 40.0
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fluid/fluid-2026-06-20T181340.png
slug: fluid
tags:
- CSS Framework
- Frontend
- Responsive Design
---
