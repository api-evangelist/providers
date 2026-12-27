---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: The BetterWorks REST API enables programmatic access to goals, milestones, employee data, feedback, recognition, calibration data, and performance ratings. Developers can retrieve complete goal detail
  name: BetterWorks API
  slug: betterworks-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/betterworks/security/betterworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betterworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.betterworks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.betterworks.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/BetterWorks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/betterworks
- group: company
  title: ''
  type: Blog
  url: https://www.betterworks.com/magazine/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.betterworks.com/plans
- group: operate
  title: ''
  type: StatusPage
  url: https://www.betterworks.com/system-uptime-metrics/
- group: other
  title: ''
  type: X
  url: https://x.com/betterworks
- group: commercial
  href: https://artifacts.apis.io/betterworks/plans/betterworks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/betterworks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/betterworks/rate-limits/betterworks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/betterworks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/betterworks/finops/betterworks-finops.yml
  title: ''
  type: FinOps
  url: finops/betterworks-finops.yml
- group: company
  href: https://artifacts.apis.io/betterworks/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/betterworks/json-ld/betterworks-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/betterworks-context.jsonld
created: 2026-06-13
description: BetterWorks is an enterprise continuous performance management platform that enables organizations to align, develop, and engage their workforce through OKR-based goal setting, check-ins, feedback, and calibration. The platform provides a REST API allowing developers to programmatically access and update goals, employee data, feedback, recognition, and performance ratings. API access supports integration with business-critical applications to automate progress tracking and synchronize workforce data across enterprise systems. BetterWorks serves mid-market and enterprise organizations starting at 500 employees, with robust API and integration capabilities included across all plans.
finops:
- has_sources: false
  method: generated
  name: BetterWorks Finops
  primary_unit: ''
  service_category: ''
  slug: betterworks-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betterworks.png
jsonld:
- class_count: 3
  name: Betterworks Context
  property_count: 16
  slug: betterworks-context
layout: provider
modified: '2026-06-13'
name: BetterWorks
nav: Providers
network: true
overview: 'BetterWorks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include OKRs, Performance Management, Goals, Employee Data, and Human Resources.


  The BetterWorks catalog on APIs.io includes 1 JSON-LD context.


  BetterWorks'' developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: BetterWorks Plans Pricing
  plan_count: 3
  slug: betterworks-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: BetterWorks Rate Limits
  slug: betterworks-rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 18.8
      score: 8.0
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/betterworks/betterworks-2026-06-20T173210.png
security:
- kind: domain-security
  name: BetterWorks Domain Security
  slug: betterworks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: betterworks
tags:
- OKRs
- Performance Management
- Goals
- Employee Data
- Human Resources
- Enterprise
- Feedback
- Check-in
- Continuous Performance
- People Analytics
website: https://www.betterworks.com/
---
