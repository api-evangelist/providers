---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'REST API for travel agencies and booking partners of an airline running Farel OS -- flight search, bookings, refunds and exchanges under /v1/agency-api, authenticated with an API key generated in the '
  name: Farel Agency API
  slug: agency-api
- description: Airline kiosk self-service API -- search bookings, view seat maps, assign seats, check in and generate boarding passes (/v1/kiosk/passenger/*). Hosted on each airline's admin domain. No machine-readab
  name: Farel Kiosk API
  slug: kiosk-api
- description: Partner-facing channel for pool-based flight distribution (/distribution/v1) -- search and price flights, hold seats, create, pay (partner wallet), exchange and refund orders, add infants, seats, anci
  name: Farel Distribution API
  slug: distribution-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/farel/rate-limits/farel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/farel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/farel/plans/farel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/farel/conventions/farel-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/farel-conventions.yml
- group: design
  href: https://artifacts.apis.io/farel/conventions/farel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/farel-conventions.yml
- group: auth
  href: https://artifacts.apis.io/farel/authentication/farel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/farel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/farel/scopes/farel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/farel-scopes.yml
- group: operate
  href: https://artifacts.apis.io/farel/lifecycle/farel-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/farel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/farel/lifecycle/farel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/farel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/farel/errors/farel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/farel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/farel/conformance/farel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/farel/llms/farel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farel-llms.txt
- group: agent
  href: https://artifacts.apis.io/farel/well-known/farel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/farel-well-known.yml
- group: other
  href: https://artifacts.apis.io/farel/hosts/farel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farel-hosts.yml
- group: other
  href: https://artifacts.apis.io/farel/vendors/farel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farel-vendors.yml
- group: auth
  href: https://artifacts.apis.io/farel/security/farel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farel.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.farel.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.farel.io/agency-api.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.farel.io/kiosk-api.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.farel.io/distribution-api.html
- group: company
  title: ''
  type: Blog
  url: https://farel.io/company/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://farel.io/pricing/
- group: auth
  title: ''
  type: Security
  url: https://farel.io/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://farel.io/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farel.io/legal/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://farel.io/company/about/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flyfarel/
created: '2026-12-16'
description: Farel, Inc. (San Francisco, Y Combinator-backed) builds Farel OS, an airline operating system and passenger service system (PSS) for regional, emerging and growing airlines. It runs reservations, direct sales, inventory, revenue management, check-in and departure control, weight and balance, payments and finance reporting on one passenger record. Its public APIs include an Agency API for travel agencies and booking partners (flight search, bookings, refunds and exchanges), a Kiosk API for airport self-service check-in and boarding passes, and a Distribution API for partner pool-based flight distribution, each hosted on the operating airline's own domain.
image: https://farel.io/og/home.jpg
layout: provider
modified: '2026-12-16'
name: Farel
nav: Providers
network: true
overview: 'Farel is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Airlines, Aviation, Passenger Service System, and Reservations.


  Farel''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Farel Plans Pricing
  plan_count: 1
  slug: farel-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Farel Rate Limits
  slug: farel-rate-limits
scopes:
- name: Farel Scopes
  scope_count: 9
  slug: farel-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 19.5
      score: 40.3
      weight: 0.15
    base: 27.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.65
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.0
    catalog_earned_first_party: 16.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.8
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 78.6
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 40.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Farel Authentication
  slug: farel-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Farel Domain Security
  slug: farel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: farel
tags:
- Company
- Airlines
- Aviation
- Passenger Service System
- Reservations
- Travel
- Check-in
- Distribution
- Payments
website: https://farel.io/
---
