---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful API v5 for managing surveys, responses, contacts, campaigns, and account resources within the Alchemer enterprise survey platform.
  name: Alchemer REST API
  slug: alchemer-rest-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/alchemer/security/alchemer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alchemer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alchemer.com
- group: docs
  title: ''
  type: Documentation
  url: https://apihelp.alchemer.com/help
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.alchemer.com/help
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/apptentive
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alchemer
- group: company
  title: ''
  type: Blog
  url: https://www.alchemer.com/resources/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alchemer.com/plans-pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://alchemer.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/AlchemerHQ
- group: commercial
  href: https://artifacts.apis.io/alchemer/plans/alchemer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alchemer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alchemer/rate-limits/alchemer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alchemer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alchemer/finops/alchemer-finops.yml
  title: ''
  type: FinOps
  url: finops/alchemer-finops.yml
created: '2026-06-13'
description: Enterprise survey and experience management platform with a REST API for managing surveys, accessing response data, managing contacts, and automating survey workflows. The Alchemer REST API v5 supports multi-region deployments across US, EU, Canada, and Australia, with API key and OAuth 1.0 authentication. API access is available exclusively on Business Platform accounts.
finops:
- has_sources: false
  method: generated
  name: Alchemer Finops
  primary_unit: ''
  service_category: ''
  slug: alchemer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alchemer.png
layout: provider
modified: '2026-06-13'
name: Alchemer
nav: Providers
network: true
overview: 'Alchemer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Surveys, Experience Management, Feedback, Data Collection, and Enterprise.


  Alchemer''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Alchemer Plans Pricing
  plan_count: 4
  slug: alchemer-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 6
  name: Alchemer Rate Limits
  slug: alchemer-rate-limits
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 20.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alchemer/alchemer-2026-06-20T171513.png
security:
- kind: domain-security
  name: Alchemer Domain Security
  slug: alchemer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alchemer
tags:
- Surveys
- Experience Management
- Feedback
- Data Collection
- Enterprise
- Forms
website: https://www.alchemer.com
---
