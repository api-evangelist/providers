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
- description: The KeyRunner platform provides a local-first toolset for testing, monitoring, mocking, and running APIs with secrets kept on-device. Available as desktop apps, a VS Code extension, and a CLI distribu
  name: KeyRunner Platform
  slug: keyrunner-platform
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/keyrunner/plans/keyrunner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keyrunner-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keyrunner/rate-limits/keyrunner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keyrunner-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keyrunner/finops/keyrunner-finops.yml
  title: ''
  type: FinOps
  url: finops/keyrunner-finops.yml
- group: auth
  href: https://artifacts.apis.io/keyrunner/security/keyrunner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keyrunner-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/launchiam
- group: company
  title: ''
  type: Website
  url: https://keyrunner.app/
- group: build
  title: ''
  type: Integrations
  url: https://keyrunner.app/integrations
- group: company
  title: ''
  type: Blog
  url: https://keyrunner.app/blog
created: '2025-01-08'
description: KeyRunner is a local-first API platform combining a desktop API client, request monitor, mock server, and secret manager. It is delivered as desktop applications (Windows, macOS Intel, macOS Apple Silicon), a VS Code extension, and a CLI, with all requests and secrets kept inside the developer environment.
finops:
- has_sources: false
  method: generated
  name: KeyRunner Finops
  primary_unit: request
  service_category: API
  slug: keyrunner-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keyrunner.png
layout: provider
modified: '2026-04-28'
name: KeyRunner
nav: Providers
network: true
overview: 'KeyRunner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Client, API Testing, Developer Tools, Local-First, and Mock Servers.


  KeyRunner''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: KeyRunner Plans Pricing
  plan_count: 3
  slug: keyrunner-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: KeyRunner Rate Limits
  slug: keyrunner-rate-limits
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 8.7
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
screenshot: https://apis.io/screenshots/keyrunner/keyrunner-2026-06-20T184014.png
security:
- kind: domain-security
  name: KeyRunner Domain Security
  slug: keyrunner-domain-security
  summary_line: TLSv1.3 · DMARC
slug: keyrunner
tags:
- API Client
- API Testing
- Developer Tools
- Local-First
- Mock Servers
- Secret Management
website: https://keyrunner.app/
---
