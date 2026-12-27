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
    markdown_negotiation: true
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The eGifter API is a powerful tool that allows developers to integrate digital gifting capabilities into their applications and websites. With this API, users can easily send personalized gift cards f
  name: eGifter API
  slug: egifter
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/egifter/plans/egifter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/egifter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/egifter/rate-limits/egifter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/egifter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/egifter/finops/egifter-finops.yml
  title: ''
  type: FinOps
  url: finops/egifter-finops.yml
- group: company
  title: ''
  type: Website
  url: https://egifter.com
- group: auth
  href: https://artifacts.apis.io/egifter/security/egifter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/egifter-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eGifter
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/egifter
- group: company
  title: Powered by eGifter Blog - eGifter For Business
  type: Blog
  url: https://corporate.egifter.com/powered-by-egifter/
- group: operate
  title: eGifter Support
  type: FAQ
  url: https://support.egifter.com/hc/en-us
- group: commercial
  title: Privacy Policy | eGifter
  type: PrivacyPolicy
  url: https://www.egifter.com/privacy/
- group: other
  href: https://artifacts.apis.io/egifter/privacy/egifter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/egifter-privacy-policy.yml
created: '2025-02-08'
description: eGifter is a digital gift card platform that allows people to easily send and receive gift cards for a wide variety of retailers and brands. Users can choose from hundreds of options including popular stores, restaurants, and entertainment venues. Whether it's for a birthday, holiday, or just to show appreciation, eGifter makes it simple to find the perfect gift for any occasion.
finops:
- has_sources: false
  method: generated
  name: eGifter Finops
  primary_unit: request
  service_category: API
  slug: egifter-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/egifter.png
layout: provider
modified: '2026-09-16'
name: eGifter
nav: Providers
network: true
overview: 'eGifter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gift Cards.


  eGifter''s developer surface includes engineering blog, FAQ, and 9 more developer resources.'
plans:
- name: eGifter Plans Pricing
  plan_count: 3
  slug: egifter-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: eGifter Rate Limits
  slug: egifter-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 14.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/egifter/egifter-2026-07-25T212954.png
security:
- kind: domain-security
  name: eGifter Domain Security
  slug: egifter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: egifter
tags:
- Gift Cards
website: https://egifter.com
---
