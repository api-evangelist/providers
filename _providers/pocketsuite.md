---
access_model:
  confidence: high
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OAuth 2.0 secured gateway API that powers the PocketSuite Zapier integration: webhook triggers fire when clients, bookings, payments and subaccounts are created or updated, and actions create or updat'
  name: PocketSuite Zapier API
  slug: pocketsuite-zapier-api
artifact_total: 7
asyncapis:
- description: ''
  name: Pocketsuite Webhooks
  slug: pocketsuite-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/pocketsuite/rate-limits/pocketsuite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pocketsuite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pocketsuite/plans/pocketsuite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pocketsuite-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pocketsuite/asyncapi/pocketsuite-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pocketsuite-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pocketsuite/conventions/pocketsuite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pocketsuite-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pocketsuite/authentication/pocketsuite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pocketsuite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pocketsuite/scopes/pocketsuite-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pocketsuite-scopes.yml
- group: design
  href: https://artifacts.apis.io/pocketsuite/errors/pocketsuite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pocketsuite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pocketsuite/conformance/pocketsuite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pocketsuite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pocketsuite/well-known/pocketsuite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pocketsuite-well-known.yml
- group: other
  href: https://artifacts.apis.io/pocketsuite/hosts/pocketsuite-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pocketsuite-hosts.yml
- group: build
  href: https://artifacts.apis.io/pocketsuite/integrations/pocketsuite-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pocketsuite-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pocketsuite/vendors/pocketsuite-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pocketsuite-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://pocketsuite.io
- group: auth
  href: https://artifacts.apis.io/pocketsuite/security/pocketsuite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocketsuite-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://support.pocketsuite.io/hc/en-us/articles/41955941230605-Zapier-API-Documentation
- group: operate
  title: ''
  type: Support
  url: https://support.pocketsuite.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://pocketsuite.io/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://pocketsuite.io/press/
- group: commercial
  title: ''
  type: Pricing
  url: https://pocketsuite.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pocketsuite.io/terms-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pocketsuite.io/privacy/
- group: company
  title: ''
  type: About
  url: https://pocketsuite.io/about-us/
- group: build
  title: ''
  type: Integrations
  url: https://pocketsuite.io/feature/zapier/
- group: auth
  title: ''
  type: Compliance
  url: https://pocketsuite.io/hipaa/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/pocketsuite
created: '2026-12-23'
description: PocketSuite is an all-in-one business app for independent service professionals and small teams - dog trainers, pet groomers, pet sitters, beauty, health and wellness and home-service businesses - that lets clients book, pay and chat in one app. It covers online booking, payments and POS card readers, invoices, contracts and digital forms, packages and subscriptions, two-way business texting and team scheduling. PocketSuite publishes an OAuth 2.0 secured gateway API that powers its Zapier integration, with webhook triggers for clients, bookings, payments and subaccounts and actions to create or update clients and add client notes. Backed by Y Combinator.
image: https://pocketsuite.io/wp-content/uploads/2026/10/Homepage-Social-Media-Preview-Header.png
layout: provider
modified: '2026-12-23'
name: PocketSuite
nav: Providers
network: true
overview: 'PocketSuite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Scheduling, Booking, Payments, and Small Business.


  The PocketSuite catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  PocketSuite''s developer surface includes authentication, documentation, support, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: PocketSuite Plans Pricing
  plan_count: 4
  slug: pocketsuite-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: PocketSuite Rate Limits
  slug: pocketsuite-rate-limits
scopes:
- name: PocketSuite Scopes
  scope_count: 5
  slug: pocketsuite-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 19.5
      score: 32.9
      weight: 0.15
    base: 39.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.2
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 26.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PocketSuite Authentication
  slug: pocketsuite-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PocketSuite Domain Security
  slug: pocketsuite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pocketsuite
tags:
- Company
- Scheduling
- Booking
- Payments
- Small Business
- CRM
- Zapier
- Webhook
- OAuth
website: https://pocketsuite.io
---
