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
    auth_clarity: bearer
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Clutch API provides programmatic access to Clutch's B2B ratings and reviews platform, covering IT services, marketing agencies, and business service providers. Approved vendors and partners can re
  name: Clutch API
  slug: clutch-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/clutch/plans/clutch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clutch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clutch/rate-limits/clutch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clutch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clutch/finops/clutch-finops.yml
  title: ''
  type: FinOps
  url: finops/clutch-finops.yml
- group: auth
  href: https://artifacts.apis.io/clutch/security/clutch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clutch-domain-security.yml
- group: company
  title: Clutch Website
  type: Website
  url: https://clutch.co/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://clutch.co/developers
- group: start
  title: Claim Your Profile
  type: Portal
  url: https://clutch.co/profile/claim
- group: start
  title: Sign Up
  type: Signup
  url: https://clutch.co/register
- group: start
  title: Login
  type: Login
  url: https://clutch.co/login
- group: commercial
  title: Pricing
  type: Pricing
  url: https://clutch.co/pricing
- group: auth
  title: Authentication
  type: Authentication
  url: https://clutch.co/developers#authentication
- group: company
  title: About Clutch
  type: About
  url: https://clutch.co/about-clutch
- group: operate
  title: Contact Us
  type: Support
  url: https://clutch.co/contact-us
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://clutch.co/legal/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://clutch.co/legal/privacy-policy
- group: company
  title: Clutch Blog
  type: Blog
  url: https://clutch.co/blog
- group: other
  title: Clutch on X (Twitter)
  type: X
  url: https://twitter.com/clutch_co
- group: company
  title: Clutch on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/clutch-co
- group: company
  title: Clutch on Facebook
  type: Facebook
  url: https://www.facebook.com/clutch.co
- group: company
  title: Clutch on Instagram
  type: Instagram
  url: https://www.instagram.com/clutch.co
created: '2026-03-24'
description: Clutch is a B2B ratings and reviews platform that helps businesses identify and connect with service providers, including IT services, marketing agencies, and software developers. Clutch (acquired by Twilio's parent ecosystem and operating at clutch.co) publishes verified client reviews and rankings for software development, digital marketing, IT services, design, and consulting firms. Clutch makes verified review and ratings data available to approved partners and verified vendors through a partner API for integration into vendor websites, CRM systems, and marketing tools.
finops:
- has_sources: false
  method: generated
  name: Clutch Finops
  primary_unit: request
  service_category: API
  slug: clutch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clutch.png
layout: provider
modified: '2026-04-23'
name: Clutch
nav: Providers
network: true
overview: 'Clutch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B Reviews, Business Services, IT Services, and Ratings.


  Clutch''s developer surface includes documentation, developer portal, signup flow, pricing, authentication, support, engineering blog, and 13 more developer resources.'
plans:
- name: Clutch Plans Pricing
  plan_count: 3
  slug: clutch-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Clutch Rate Limits
  slug: clutch-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 22.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clutch/clutch-2026-06-20T174626.png
security:
- kind: domain-security
  name: Clutch Domain Security
  slug: clutch-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: clutch
tags:
- B2B Reviews
- Business Services
- IT Services
- Ratings
website: https://clutch.co/
---
