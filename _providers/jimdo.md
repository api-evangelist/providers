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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing Jimdo website content, blog posts, online store products, orders, and customer data for small business websites built on the Jimdo platform.
  name: Jimdo API
  slug: jimdo-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.jimdo.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.jimdo.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/jimdo/security/jimdo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jimdo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jimdo/security/jimdo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jimdo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jimdo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.jimdoweb.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Jimdo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jimdo/
- group: company
  title: ''
  type: Blog
  url: https://dev.jimdoweb.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jimdo.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jimdo.com/
- group: other
  title: ''
  type: X
  url: https://x.com/jimdo
- group: commercial
  href: https://artifacts.apis.io/jimdo/plans/jimdo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jimdo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jimdo/rate-limits/jimdo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jimdo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jimdo/finops/jimdo-finops.yml
  title: ''
  type: FinOps
  url: finops/jimdo-finops.yml
created: '2026-06-13'
description: Jimdo is a website builder platform that provides REST APIs for managing website content, blog posts, online store products, and customer data for small business websites. The platform offers AI-powered website creation tools, ecommerce capabilities, and developer integrations enabling businesses to build and manage their online presence programmatically.
finops:
- has_sources: false
  method: generated
  name: Jimdo Finops
  primary_unit: ''
  service_category: ''
  slug: jimdo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jimdo.png
layout: provider
modified: '2026-10-06'
name: Jimdo
nav: Providers
network: true
overview: 'Jimdo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Website Builder, E-Commerce, CMS, Small Business, and Online Store.


  Jimdo''s developer surface includes engineering blog, documentation, pricing, and 12 more developer resources.'
plans:
- name: Jimdo Plans Pricing
  plan_count: 12
  slug: jimdo-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Jimdo Rate Limits
  slug: jimdo-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.45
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
    contract_quality: 28.6
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 22.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jimdo/jimdo-2026-06-20T183734.png
security:
- kind: domain-security
  name: Jimdo Domain Security
  slug: jimdo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jimdo Vulnerability Disclosure
  slug: jimdo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jimdo
tags:
- Website Builder
- E-Commerce
- CMS
- Small Business
- Online Store
- Blog
website: https://www.jimdo.com/
---
