---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Ship.com shipping management platform.
  name: Ship API
  slug: ship-api
artifact_total: 5
asyncapis:
- description: ''
  name: Ship Com Webhooks
  slug: ship-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/ship-com/plans/ship-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ship-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ship-com/asyncapi/ship-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ship-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/ship-com/changelog/ship-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ship-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ship-com/authentication/ship-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ship-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ship-com/well-known/ship-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ship-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ship-com/hosts/ship-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ship-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ship-com/vendors/ship-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ship-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.ship.com/knowledge
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ship.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.ship.com/press
- group: start
  title: ''
  type: Login
  url: https://app.ship.com/login
- group: auth
  href: https://artifacts.apis.io/ship-com/security/ship-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ship-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ship.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ship.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.ship.com/api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ship.com/sign-up
- group: company
  title: ''
  type: Blog
  url: https://www.ship.com/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ship.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ship.com/privacy-policy
coverage:
  checked: '2026-11-24'
  detail: Documentation is provided as HTML pages without a downloadable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specification.
  evidence:
  - status: 200
    url: https://www.ship.com/api/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Ship.com provides an AI‑powered shipping management platform that simplifies fulfillment for modern sellers and brands. It offers deep carrier discounts, automated label creation, tracking, and integrations with major e‑commerce platforms. The service aims to turn shipping data into growth insights, delivering a seamless experience from order to delivery while supporting international shipping to over 190 countries.
image: https://cdn.prod.website-files.com/63d31af91b63e95aeff555ad/6b04761306e664ee3ac5d3c9_ship-com-share-card.jpg
layout: provider
modified: '2026-11-24'
name: Ship.com
nav: Providers
network: true
overview: 'Ship.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shipping, Artificial Intelligence, E-Commerce, Logistics, and Software-as-a-Service.


  The Ship.com catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Ship.com''s developer surface includes changelog, authentication, support, pricing, documentation, API reference, getting-started guide, and 12 more developer resources.'
plans:
- name: Ship.com Plans Pricing
  plan_count: 4
  slug: ship-com-plans-pricing
random_paper: 0
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 40.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 58.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ship.com Authentication
  slug: ship-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ship.com Domain Security
  slug: ship-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ship-com
tags:
- Shipping
- Artificial Intelligence
- E-Commerce
- Logistics
- Software-as-a-Service
website: https://ship.com/
---
