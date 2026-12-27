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
- description: REST API for managing customer satisfaction surveys, retrieving ratings and comments, tracking CSAT, CES, and NPS scores, and managing users, teams, and customers within the Nicereply platform.
  name: Nicereply API
  slug: nicereply-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/nicereply/security/nicereply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nicereply-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nicereply.com
- group: docs
  title: ''
  type: Documentation
  url: https://cdn.nicereply.com/s/api/latest/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/nicereply
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nicereply
- group: company
  title: ''
  type: Blog
  url: https://www.nicereply.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nicereply.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/M9lQEFqLDv
- group: other
  title: ''
  type: X
  url: https://twitter.com/nice_reply
- group: commercial
  href: https://artifacts.apis.io/nicereply/plans/nicereply-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nicereply-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nicereply/rate-limits/nicereply-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nicereply-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nicereply/finops/nicereply-finops.yml
  title: ''
  type: FinOps
  url: finops/nicereply-finops.yml
created: '2026-06-13'
description: Nicereply is a customer satisfaction and NPS survey platform providing a REST API for managing surveys, accessing ratings and comments, tracking CSAT, CES, and NPS scores, and integrating with helpdesks such as Zendesk, Front, and Helpscout.
finops:
- has_sources: false
  method: generated
  name: Nicereply Finops
  primary_unit: ''
  service_category: ''
  slug: nicereply-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nicereply.png
layout: provider
modified: '2026-06-13'
name: Nicereply
nav: Providers
network: true
overview: 'Nicereply is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CSAT, CES, NPS, Surveys, and Help Desk.


  Nicereply''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Nicereply Plans Pricing
  plan_count: 5
  slug: nicereply-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Nicereply Rate Limits
  slug: nicereply-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 14.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nicereply/nicereply-2026-06-20T190319.png
security:
- kind: domain-security
  name: Nicereply Domain Security
  slug: nicereply-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nicereply
tags:
- CSAT
- CES
- NPS
- Surveys
- Help Desk
- Customer Experience
website: https://www.nicereply.com
---
