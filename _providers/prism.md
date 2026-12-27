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
- description: Prism is an open source HTTP mock and validation server from Stoplight that generates dynamic mock responses and validates requests against OpenAPI specifications.
  name: Prism
  slug: prism
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/prism/plans/prism-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prism-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prism/rate-limits/prism-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prism-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prism/finops/prism-finops.yml
  title: ''
  type: FinOps
  url: finops/prism-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/stoplightio/prism/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/stoplightio/prism/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/stoplightio/prism/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/stoplightio/prism/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/stoplightio/prism/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/prism/security/prism-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prism-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.stoplight.io/feed
- group: company
  title: ''
  type: Website
  url: https://stoplight.io/open-source/prism
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stoplight.io/docs/prism
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stoplightio/prism
- group: build
  title: ''
  type: Integrations
  url: https://stoplight.io/integrations
created: '2026-03-25'
description: Prism is an open source HTTP mock and validation server from Stoplight that generates dynamic mock responses and validates requests against OpenAPI specifications.
finops:
- has_sources: false
  method: generated
  name: Prism Finops
  primary_unit: request
  service_category: API
  slug: prism-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prism.png
layout: provider
modified: '2026-04-28'
name: Prism
nav: Providers
network: true
overview: 'Prism is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mocking and Testing.


  Prism''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
plans:
- name: Prism Plans Pricing
  plan_count: 3
  slug: prism-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Prism Rate Limits
  slug: prism-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: base
      contribution: 5.59
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prism/prism-2026-06-20T192107.png
security:
- kind: domain-security
  name: Prism Domain Security
  slug: prism-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prism
tags:
- Mocking
- Testing
website: https://stoplight.io/open-source/prism
---
