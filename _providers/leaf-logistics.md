---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    consent_identity: false
    delegated_identity: false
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The API behind the Leaf Logistics platform. api.leaflogistics.com runs Hasura GraphQL Engine v2.35.1 (community edition, pro-lite console) and exposes a GraphQL endpoint at /v1/graphql plus a Hasura R
  name: Leaf Logistics Platform API
  slug: leaf-logistics-platform-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/leaf-logistics/security/leaf-logistics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaf-logistics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leaflogistics.com/
- group: company
  title: ''
  type: Blog
  url: https://www.leaflogistics.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.leaflogistics.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://www.leaflogistics.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://app.leaflogistics.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leaflogistics.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leaflogistics.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leaflogistics/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/leaflogistics
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UClaxTC6MTjb9mfSKrXLwVKw
- group: company
  title: ''
  type: Press
  url: https://www.leaflogistics.com/press.html
- group: agent
  href: https://artifacts.apis.io/leaf-logistics/llms/leaf-logistics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leaf-logistics-llms.txt
- group: design
  href: https://artifacts.apis.io/leaf-logistics/errors/leaf-logistics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leaf-logistics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leaf-logistics/conformance/leaf-logistics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leaf-logistics-conformance.yml
- group: design
  href: https://artifacts.apis.io/leaf-logistics/lifecycle/leaf-logistics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leaf-logistics-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/leaf-logistics/plans/leaf-logistics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leaf-logistics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/leaf-logistics/rate-limits/leaf-logistics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leaf-logistics-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/leaf-logistics/packages/leaf-logistics-packages.yml
  title: ''
  type: Packages
  url: packages/leaf-logistics-packages.yml
- group: commercial
  href: https://artifacts.apis.io/leaf-logistics/terms/leaf-logistics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leaf-logistics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leaf-logistics/privacy/leaf-logistics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leaf-logistics-privacy-policy.yml
coverage:
  checked: '2026-08-25'
  detail: Leaf runs a real Hasura GraphQL Engine v2.35.1 at api.leaflogistics.com, but /v1/graphql refuses anonymous introspection with "Missing 'Authorization' or 'Cookie' header in JWT authentication mode" and there is no developer site of any kind — /developers/, /api/ and /pricing/ do not exist and docs.leaflogistics.com does not resolve — so a "Get Started" contact form is the only route to the contract.
  evidence:
  - status: 200
    url: https://api.leaflogistics.com/v1/graphql
  - status: 403
    url: https://www.leaflogistics.com/developers/
  - status: 0
    url: https://docs.leaflogistics.com/
  - status: 200
    url: https://www.leaflogistics.com/get-started/
  reason: sales-gate
  state: gated
created: '2026-08-25'
description: 'Leaf Logistics Inc. is a New York-based freight coordination platform that lets shippers, carriers and brokers plan, schedule and move truckload freight months in advance instead of one load at a time. Leaf builds multi-shipper circuits and "Flex Fleets" — multi-shipper dedicated capacity — so participants get long-term contracted rates, guaranteed tender acceptance and fewer empty miles, which Leaf positions as both a cost and a Scope 3 emissions reduction. The platform is delivered as a hosted web application at app.leaflogistics.com backed by a Hasura GraphQL Engine API at api.leaflogistics.com. Leaf tells prospective shippers it will integrate with their existing TMS and carrier network "through email, phone, fax, EDI, API — whatever you prefer", but as of this profile it publishes no public developer portal, no API reference and no machine-readable contract: the GraphQL endpoint answers anonymously only with a JWT authentication error, so the schema is reachable only by
  onboarded customers.'
image: https://www.leaflogistics.com/wp-content/themes/leaflog/images/webclip.png
layout: provider
modified: '2026-08-25'
name: Leaf Logistics
nav: Providers
network: true
overview: 'Leaf Logistics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Freight, Transportation, Supply Chain, and Shipping.


  Leaf Logistics'' developer surface includes engineering blog, support, signup flow, YouTube channel, and 17 more developer resources.'
plans:
- name: Leaf Logistics Plans Pricing
  plan_count: 0
  slug: leaf-logistics-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Leaf Logistics Rate Limits
  slug: leaf-logistics-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 19.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.47
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leaf-logistics/leaf-logistics-2026-09-02T150228.png
security:
- kind: authentication
  name: Leaf Logistics Authentication
  slug: leaf-logistics-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Leaf Logistics Domain Security
  slug: leaf-logistics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leaf-logistics
tags:
- Logistics
- Freight
- Transportation
- Supply Chain
- Shipping
- Fleet Management
- Sustainability
- GraphQL
website: https://www.leaflogistics.com/
---
