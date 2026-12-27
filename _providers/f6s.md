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
- description: The F6S API provides programmatic access to the F6S platform, the world's largest startup and founder community. It enables developers to integrate with F6S's core capabilities including application m
  name: F6S API
  slug: f6s-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/f6s/plans/f6s-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/f6s-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/f6s/rate-limits/f6s-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/f6s-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/f6s/finops/f6s-finops.yml
  title: ''
  type: FinOps
  url: finops/f6s-finops.yml
- group: auth
  href: https://artifacts.apis.io/f6s/security/f6s-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/f6s-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/f6s
- group: company
  title: F6S Website
  type: Website
  url: https://www.f6s.com/
- group: company
  title: About F6S
  type: About
  url: https://www.f6s.com/about
- group: docs
  title: API Documentation
  type: Documentation
  url: https://developers.f6s.com/
- group: start
  title: Programs
  type: Portal
  url: https://www.f6s.com/programs
- group: start
  title: Jobs
  type: Portal
  url: https://www.f6s.com/jobs
- group: start
  title: Deals
  type: Portal
  url: https://www.f6s.com/deals
- group: start
  title: Sign Up
  type: Signup
  url: https://www.f6s.com/register
- group: start
  title: Login
  type: Login
  url: https://www.f6s.com/login
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.f6s.com/terms-of-service
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.f6s.com/privacy-policy
- group: company
  title: F6S Blog
  type: Blog
  url: https://www.f6s.com/blog
- group: other
  title: F6S on X (Twitter)
  type: X
  url: https://twitter.com/f6s
- group: company
  title: F6S on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/f6s
- group: company
  title: F6S on Facebook
  type: Facebook
  url: https://www.facebook.com/p/F6S-100063671786141/
- group: other
  href: https://artifacts.apis.io/f6s/privacy/f6s-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/f6s-privacy-policy.yml
created: '2026-03-24'
description: The API Design Management Platform powering the world's leading API first companies.
finops:
- has_sources: false
  method: generated
  name: F6S Finops
  primary_unit: request
  service_category: API
  slug: f6s-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/f6s.png
layout: provider
modified: '2026-04-28'
name: F6S
nav: Providers
network: true
overview: 'F6S is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accelerator, Funding, Job, and Startups.


  F6S''s developer surface includes documentation, developer portal, signup flow, engineering blog, and 16 more developer resources.'
plans:
- name: F6S Plans Pricing
  plan_count: 3
  slug: f6s-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: F6S Rate Limits
  slug: f6s-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 33.9
    operational_transparency: 11.9
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/f6s/f6s-2026-06-20T181009.png
security:
- kind: domain-security
  name: F6S Domain Security
  slug: f6s-domain-security
  summary_line: TLSv1.3 · DMARC
slug: f6s
tags:
- Accelerator
- Funding
- Job
- Startups
website: https://www.f6s.com/
---
