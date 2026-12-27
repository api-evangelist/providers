---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing access to historical subscription pricing data and upcoming price changes.
  name: PricingArchive API
  slug: pricingarchive-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/pricingarchive-com/rate-limits/pricingarchive-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pricingarchive-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pricingarchive-com/plans/pricingarchive-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pricingarchive-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pricingarchive-com/changelog/pricingarchive-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pricingarchive-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pricingarchive-com/authentication/pricingarchive-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pricingarchive-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/pricingarchive-com/hosts/pricingarchive-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pricingarchive-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pricingarchive.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pricingarchive.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/pricingarchive-com/security/pricingarchive-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricingarchive-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pricingarchive.com
- group: docs
  title: ''
  type: Documentation
  url: https://pricingarchive.com/changes/api/docs/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://pricingarchive.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: PricingArchive provides a free public API that tracks software and subscription price changes over time from popular providers. It aggregates historical pricing data, offering endpoints to query past and upcoming price adjustments for services such as streaming, productivity suites, and cloud platforms. The service aims to help consumers and developers monitor subscription cost trends and receive alerts about upcoming changes.
image: https://pricingarchive.com/wp-content/uploads/2026/08/pricingarchive-banner-small.jpg
layout: provider
modified: '2026-12-10'
name: PricingArchive
nav: Providers
network: true
overview: 'PricingArchive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pricing, Subscription, and Data.


  PricingArchive''s developer surface includes changelog, authentication, documentation, and 7 more developer resources.'
plans:
- name: PricingArchive Plans Pricing
  plan_count: 1
  slug: pricingarchive-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: PricingArchive Rate Limits
  slug: pricingarchive-com-rate-limits
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 43.0
    catalog_earned_first_party: 16.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PricingArchive Authentication
  slug: pricingarchive-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PricingArchive Domain Security
  slug: pricingarchive-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pricingarchive-com
tags:
- Company
- Pricing
- Subscription
- Data
website: https://pricingarchive.com
---
