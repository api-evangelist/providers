---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The live EatStreet API, served under https://eatstreet.com/api/v2 and protected by OAuth 2.0 authorization code with PKCE. EatStreet publishes no reference, no OpenAPI and no developer portal for it; '
  name: EatStreet API v2
  slug: eatstreet-api-v2
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://eatstreet.com/blog/
- group: auth
  href: https://artifacts.apis.io/eatstreet/security/eatstreet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eatstreet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eatstreet.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/eatstreet_stock/
- group: operate
  title: ''
  type: Support
  url: https://help.eatstreet.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.eatstreet.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eatstreet.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eatstreet.com/app/Legal.jsp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eatstreet
- group: agent
  href: https://artifacts.apis.io/eatstreet/well-known/eatstreet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eatstreet-well-known.yml
- group: auth
  href: https://artifacts.apis.io/eatstreet/authentication/eatstreet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eatstreet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eatstreet/scopes/eatstreet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eatstreet-scopes.yml
- group: design
  href: https://artifacts.apis.io/eatstreet/conformance/eatstreet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eatstreet-conformance.yml
- group: design
  href: https://artifacts.apis.io/eatstreet/conventions/eatstreet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eatstreet-conventions.yml
- group: design
  href: https://artifacts.apis.io/eatstreet/errors/eatstreet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eatstreet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eatstreet/lifecycle/eatstreet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eatstreet-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/eatstreet/packages/eatstreet-packages.yml
  title: ''
  type: Packages
  url: packages/eatstreet-packages.yml
- group: commercial
  href: https://artifacts.apis.io/eatstreet/plans/eatstreet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eatstreet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eatstreet/rate-limits/eatstreet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eatstreet-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/eatstreet/llms/eatstreet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eatstreet-llms.txt
- group: commercial
  href: https://artifacts.apis.io/eatstreet/terms/eatstreet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eatstreet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eatstreet/privacy/eatstreet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eatstreet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eatstreet/eligibility/eatstreet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eatstreet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eatstreet/ai-preferences/eatstreet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eatstreet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eatstreet/data-license/eatstreet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eatstreet-data-license.yml
created: '2026-08-12'
description: 'EatStreet is a Madison, Wisconsin online food ordering and delivery marketplace, founded in 2010, that connects diners with local restaurants for takeout and delivery across US college towns and midsize metros, and sells restaurants an ordering, menu and point-of-sale integration platform on the merchant side. It once ran a documented public API — restaurant search, menus, order placement and tracking, and user management — at api.eatstreet.com/publicapi/v1, documented at developers.eatstreet.com. That surface is retired: the documentation host and every documented v1 path now return 404, though the company GitHub organization still points developers at the dead portal. What remains live is an OAuth 2.0 protected v2 API on the consumer host, whose only public, machine-readable contract is the RFC 8414 authorization server metadata EatStreet serves at /.well-known/oauth-authorization-server, advertising merchant_integration and customer scopes with PKCE.'
image: https://eatstreet.com/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: EatStreet
nav: Providers
network: true
overview: 'EatStreet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Restaurant, Online Ordering, and Marketplace.


  EatStreet''s developer surface includes engineering blog, support, authentication, and 22 more developer resources.'
plans:
- name: EatStreet Plans Pricing
  plan_count: 0
  slug: eatstreet-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: EatStreet Rate Limits
  slug: eatstreet-rate-limits
scopes:
- name: EatStreet Scopes
  scope_count: 3
  slug: eatstreet-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 18.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.7
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 20.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eatstreet/eatstreet-2026-09-02T145324.png
security:
- kind: authentication
  name: EatStreet Authentication
  slug: eatstreet-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EatStreet Domain Security
  slug: eatstreet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eatstreet
tags:
- Company
- Food Delivery
- Restaurant
- Online Ordering
- Marketplace
- Local Commerce
- Consumer
- Point-of-Sale
- OAuth
- Authentication
website: https://eatstreet.com/
---
