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
- description: Hurl is an open source command-line tool for running HTTP requests defined in a simple plain text format, with built-in assertions for API testing, response capturing, and request chaining. As a CLI u
  name: Hurl
  slug: hurl
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/hurl/plans/hurl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hurl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hurl/rate-limits/hurl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hurl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hurl/finops/hurl-finops.yml
  title: ''
  type: FinOps
  url: finops/hurl-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Orange-OpenSource/hurl/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Orange-OpenSource/hurl/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Orange-OpenSource/hurl/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Orange-OpenSource/hurl/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/hurl/security/hurl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hurl-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hurl
- group: company
  title: ''
  type: Website
  url: https://hurl.dev
- group: docs
  title: ''
  type: Documentation
  url: https://hurl.dev/docs/manual.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Orange-OpenSource/hurl
- group: agent
  title: ''
  type: LlmsText
  url: https://hurl.dev/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://hurl.dev/blog/
- group: commercial
  href: https://artifacts.apis.io/hurl/terms/hurl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hurl-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/hurl/data-license/hurl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hurl-data-license.yml
created: '2026-03-25'
description: Hurl is an open source command-line tool for running HTTP requests defined in a simple plain text format with built-in assertions for API testing.
finops:
- has_sources: false
  method: generated
  name: Hurl Finops
  primary_unit: request
  service_category: API
  slug: hurl-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hurl.png
layout: provider
modified: '2026-04-28'
name: Hurl
nav: Providers
network: true
overview: 'Hurl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Command Line Interface and HTTP Client.


  Hurl''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Hurl Plans Pricing
  plan_count: 3
  slug: hurl-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Hurl Rate Limits
  slug: hurl-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 3.71
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 12.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hurl/hurl-2026-06-20T182953.png
security:
- kind: domain-security
  name: Hurl Domain Security
  slug: hurl-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hurl
tags:
- Command Line Interface
- HTTP Client
website: https://hurl.dev
---
