---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Commercial REST API over the Tastewise food and beverage intelligence graph. Publicly documented operations span recipes (popular/trending), ingredients, dishes and side dishes, restaurants (search, d
  name: Tastewise API
  slug: tastewise-api
artifact_total: 8
asyncapis:
- description: ''
  name: Tastewise Webhooks
  slug: tastewise-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://tastewise.io/blog/feed
- group: auth
  href: https://artifacts.apis.io/tastewise/security/tastewise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tastewise-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tastewise/security/tastewise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tastewise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tastewise.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tastewise.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tastewise.io/
- group: operate
  title: ''
  type: Support
  url: https://help.tastewise.io/knowledge
- group: company
  title: ''
  type: Blog
  url: https://tastewise.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tastewise
- group: commercial
  title: ''
  type: Pricing
  url: https://tastewise.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.tastewise.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tastewise.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tastewise.io/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://tastewise.io/trust
- group: agent
  href: https://artifacts.apis.io/tastewise/llms/tastewise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tastewise-llms.txt
- group: operate
  href: https://artifacts.apis.io/tastewise/rate-limits/tastewise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tastewise-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/tastewise/authentication/tastewise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tastewise-authentication.yml
- group: design
  href: https://artifacts.apis.io/tastewise/errors/tastewise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tastewise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tastewise/conventions/tastewise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tastewise-conventions.yml
- group: design
  href: https://artifacts.apis.io/tastewise/asyncapi/tastewise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tastewise-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tastewise/lifecycle/tastewise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tastewise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tastewise/conformance/tastewise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tastewise-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/tastewise/plans/tastewise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tastewise-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/tastewise/packages/tastewise-packages.yml
  title: ''
  type: Packages
  url: packages/tastewise-packages.yml
- group: other
  href: https://artifacts.apis.io/tastewise/privacy/tastewise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tastewise-privacy-policy.yml
created: '2026-08-29'
description: 'Tastewise is a food and beverage consumer-intelligence platform that reads live demand across social posts, recipes, restaurant menus and retail data, and exposes it to product-innovation, marketing, foodservice and retail-sales teams at CPG brands. The platform is built on menus from 1.4M+ restaurants, 12K+ retail brands, social signals from 90M+ consumers and a proprietary consumer panel. Tastewise sells a commercial REST API — documented publicly at docs.tastewise.io and served from api.tastewise.io — covering recipes, ingredients, dishes, restaurants, menus, consumer motivations, content discovery, trend validation and trend performance, plus an embedded widgets surface and bulk product-list operations with webhook callbacks. Access is per-customer: a bearer API key plus an X-Customer-Id header, with per-route permissions granted per contract. Customers include Nestle and Mars.'
finops:
- has_sources: true
  method: derived
  name: Tastewise Finops
  primary_unit: ''
  service_category: ''
  slug: tastewise-finops
  template: true
image: https://tastewise.io/wp-content/uploads/2024/01/favicon-150x150.png
layout: provider
modified: '2026-10-06'
name: Tastewise
nav: Providers
network: true
overview: 'Tastewise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Insights, Market Intelligence, and Restaurant.


  The Tastewise catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Tastewise''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 18 more developer resources.'
plans:
- name: Tastewise Plans Pricing
  plan_count: 1
  slug: tastewise-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Tastewise Rate Limits
  slug: tastewise-rate-limits
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 40.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.93
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 40.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tastewise/tastewise-2026-09-02T162604.png
security:
- kind: authentication
  name: Tastewise Authentication
  slug: tastewise-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tastewise Domain Security
  slug: tastewise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tastewise Trust Center
  slug: tastewise-trust-center
  summary_line: ISO 27001, ISO 27017, GDPR
slug: tastewise
tags:
- Company
- Food and Beverage
- Consumer Insights
- Market Intelligence
- Restaurant
- Menus
- Recipes
- Trends
- Consumer Packaged Goods
- Artificial Intelligence
- Data
- Analytics
website: https://tastewise.io/
---
