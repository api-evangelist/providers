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
- description: Internal REST API for managing Strikingly website content, sections, blog posts, store products, form submissions, and membership settings. Access is provided through the Strikingly platform using OAu
  name: Strikingly Site Management API
  slug: strikingly-site-management-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/strikingly/security/strikingly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strikingly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.strikingly.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.strikingly.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/strikingly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/striking-ly
- group: company
  title: ''
  type: Blog
  url: https://www.strikingly.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.strikingly.com/s/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://x.com/strikinglystat
- group: other
  title: ''
  type: X
  url: https://x.com/strikingly
- group: commercial
  href: https://artifacts.apis.io/strikingly/plans/strikingly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strikingly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/strikingly/rate-limits/strikingly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/strikingly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/strikingly/finops/strikingly-finops.yml
  title: ''
  type: FinOps
  url: finops/strikingly-finops.yml
created: '2026-06-13'
description: Strikingly is a mobile-first website builder platform that enables users to create gorgeous, mobile-optimized websites without coding. The platform provides tools for managing site content, sections, blog posts, store products, form submissions, and membership settings through its web interface and internal REST APIs.
finops:
- has_sources: false
  method: generated
  name: Strikingly Finops
  primary_unit: ''
  service_category: ''
  slug: strikingly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/strikingly.png
layout: provider
modified: '2026-06-13'
name: Strikingly
nav: Providers
network: true
overview: 'Strikingly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Website Builder, CMS, Blogging, E-Commerce, and Membership.


  Strikingly''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Strikingly Plans Pricing
  plan_count: 4
  slug: strikingly-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 15
  name: Strikingly Rate Limits
  slug: strikingly-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 14.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 12.6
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
screenshot: https://apis.io/screenshots/strikingly/strikingly-2026-06-20T194620.png
security:
- kind: domain-security
  name: Strikingly Domain Security
  slug: strikingly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: strikingly
tags:
- Website Builder
- CMS
- Blogging
- E-Commerce
- Membership
- No-Code
website: https://www.strikingly.com
---
