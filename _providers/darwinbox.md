---
access_model:
  confidence: low
  label: Enterprise (free trial) · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Darwinbox HRMS covering employee management, attendance, recruitment, organizational management, payroll, background verification, project management, and travel. Authentication uses toke
  name: Darwinbox API
  slug: darwinbox-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/darwinbox/security/darwinbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/darwinbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://darwinbox.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.darwinbox.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/darwinbox
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thedarwinbox
- group: company
  title: ''
  type: Blog
  url: https://darwinbox.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://explore.darwinbox.com/lp/request-a-quote
- group: operate
  title: ''
  type: StatusPage
  url: https://darwinbox.com
- group: other
  title: ''
  type: X
  url: https://x.com/thedarwinbox
- group: commercial
  href: https://artifacts.apis.io/darwinbox/plans/darwinbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/darwinbox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/darwinbox/rate-limits/darwinbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/darwinbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/darwinbox/finops/darwinbox-finops.yml
  title: ''
  type: FinOps
  url: finops/darwinbox-finops.yml
created: '2026-06-13'
description: Darwinbox is a cloud-based HRMS platform offering a REST API for managing employee records, recruitment, performance, payroll, attendance, travel, and workforce analytics in enterprise organizations. The API supports programmatic access to data stored in Darwinbox instances and enables importing data into the platform. Access is provided on a request-only basis to privileged users and supports token-based authentication using SHA512 hashing.
finops:
- has_sources: false
  method: generated
  name: Darwinbox Finops
  primary_unit: ''
  service_category: ''
  slug: darwinbox-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/darwinbox.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.darwinbox.com over HTTP.
  name: Darwinbox MCP Server
  slug: darwinbox
modified: '2026-06-13'
name: Darwinbox
nav: Providers
network: true
overview: 'Darwinbox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include HRMS, Human Resources, Payroll, Recruiting, and Performance Management.


  Darwinbox''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Darwinbox Plans Pricing
  plan_count: 1
  slug: darwinbox-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Darwinbox Rate Limits
  slug: darwinbox-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.32
      facet: regulatory
      mean: 18.8
      score: 3.3
      weight: 0.15
    base: 14.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 11.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/darwinbox/darwinbox-2026-06-20T175524.png
security:
- kind: domain-security
  name: Darwinbox Domain Security
  slug: darwinbox-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: darwinbox
tags:
- HRMS
- Human Resources
- Payroll
- Recruiting
- Performance Management
- Attendance
- Workforce Analytics
- Enterprise
- HCM
website: https://darwinbox.com
---
