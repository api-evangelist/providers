---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Laundryheap's primary product API. A single GraphQL endpoint serving the consumer web and mobile apps, covering ordering, recurring orders, addresses, timeslots, services, hotels, subscriptions, bundl
  name: Laundryheap GraphQL API
  slug: laundryheap-graphql-api
- description: A live, spec-clean OAuth 2.0 and OpenID Connect provider on Laundryheap's root host, discovered only by probing /.well-known/. It advertises the authorization_code (with PKCE) and client_credentials g
  name: Laundryheap OAuth 2.0 / OpenID Connect Authorization Server
  slug: laundryheap-oauth-20-openid-connect-authorization-server
- description: A small unauthenticated JSON endpoint under /api/v1 that returns the laundry and dry-cleaning services available at a given address, with each service's short code, description, minimum service durati
  name: Laundryheap Service Catalogue API
  slug: laundryheap-service-catalogue-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/laundryheap/security/laundryheap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laundryheap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.laundryheap.com/
- group: agent
  href: https://artifacts.apis.io/laundryheap/well-known/laundryheap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laundryheap-well-known.yml
- group: design
  href: https://artifacts.apis.io/laundryheap/conventions/laundryheap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/laundryheap-conventions.yml
- group: design
  href: https://artifacts.apis.io/laundryheap/conformance/laundryheap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laundryheap-conformance.yml
- group: design
  href: https://artifacts.apis.io/laundryheap/lifecycle/laundryheap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/laundryheap-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/laundryheap/rate-limits/laundryheap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/laundryheap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/laundryheap/plans/laundryheap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/laundryheap-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/laundryheap/packages/laundryheap-packages.yml
  title: ''
  type: Packages
  url: packages/laundryheap-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.laundryheap.com/en-gb/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.laundryheap.com/en-us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.laundryheap.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://help.laundryheap.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.laundryheap.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/laundryheap
- group: start
  title: ''
  type: SignUp
  url: https://app.laundryheap.com/
- group: auth
  href: https://artifacts.apis.io/laundryheap/authentication/laundryheap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/laundryheap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/laundryheap/scopes/laundryheap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/laundryheap-scopes.yml
- group: other
  href: https://artifacts.apis.io/laundryheap/well-known/laundryheap-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/laundryheap-openid-configuration.json
- group: docs
  href: https://artifacts.apis.io/laundryheap/graphql/laundryheap-graphql.yml
  title: ''
  type: GraphQL
  url: graphql/laundryheap-graphql.yml
- group: design
  href: https://artifacts.apis.io/laundryheap/errors/laundryheap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/laundryheap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/laundryheap/data-model/laundryheap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/laundryheap-data-model.yml
- group: build
  href: https://artifacts.apis.io/laundryheap/examples/laundryheap-services-response.json
  title: ''
  type: Examples
  url: examples/laundryheap-services-response.json
- group: agent
  href: https://artifacts.apis.io/laundryheap/llms/laundryheap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laundryheap-llms.txt
- group: agent
  href: https://artifacts.apis.io/laundryheap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/laundryheap/terms/laundryheap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/laundryheap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/laundryheap/privacy/laundryheap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/laundryheap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/laundryheap/eligibility/laundryheap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/laundryheap-eligibility.yml
created: '2026-08-23'
description: Laundryheap is a London-founded on-demand laundry and dry-cleaning company that collects, cleans and returns clothing within 24 hours, operating across the United Kingdom, United States, Ireland, the Netherlands, Sweden, Denmark, the UAE, Qatar, Kuwait, Bahrain and Singapore. It serves consumers directly through iOS, Android and web apps, and businesses through hotel-affiliate, commercial laundry and dry-cleaning partner programmes. Laundryheap operates no developer portal and publishes no API documentation, but it does run a real, live, standards-clean OAuth 2.0 and OpenID Connect authorization server on its own root host — complete with PKCE, token introspection, token revocation and open dynamic client registration — advertising an `orders.create` scope, alongside a production GraphQL API of 69 fields and a small unauthenticated JSON endpoint that returns its service catalogue. The API surface is real and substantial; what is missing is any documentation of it.
image: https://prod-cdn.laundryheap.com/images/static/og_image.jpg
layout: provider
modified: '2026-08-23'
name: Laundryheap
nav: Providers
network: true
overview: 'Laundryheap is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laundry, Dry Cleaning, On-Demand Services, and Logistics.


  Laundryheap''s developer surface includes pricing, support, engineering blog, signup flow, authentication, code examples, and 22 more developer resources.'
plans:
- name: Laundryheap Plans Pricing
  plan_count: 0
  slug: laundryheap-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Laundryheap Rate Limits
  slug: laundryheap-rate-limits
scopes:
- name: Laundryheap Scopes
  scope_count: 2
  slug: laundryheap-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    base: 23.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.63
  coverage:
    artifact_dirs: 24
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 20.3
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 25.6
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laundryheap/laundryheap-2026-09-02T150223.png
security:
- kind: authentication
  name: Laundryheap Authentication
  slug: laundryheap-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Laundryheap Domain Security
  slug: laundryheap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: laundryheap-book-order
  slug: laundryheap-book-order
  url: https://artifacts.apis.io/laundryheap/skills/laundryheap-book-order.md
- name: laundryheap-manage-order
  slug: laundryheap-manage-order
  url: https://artifacts.apis.io/laundryheap/skills/laundryheap-manage-order.md
slug: laundryheap
tags:
- Company
- Laundry
- Dry Cleaning
- On-Demand Services
- Logistics
- Last Mile Delivery
- Consumer Services
- Hospitality
- Ordering
- GraphQL
- OAuth
- Authentication
website: https://www.laundryheap.com/
---
