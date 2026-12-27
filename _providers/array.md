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
  - sandbox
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
- description: Array's REST API for embedded consumer-credit, identity and background-data products. Confirmed live at https://array.io/api — the /api/user/v2 and /api/report/v2 routes answer with structured JSON va
  name: Array API
  slug: array-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.array.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/array/security/array-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/array-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://array.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://array.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.array.com
- group: other
  title: ''
  type: Deployment
  url: https://array.com/deployment
- group: commercial
  title: ''
  type: Pricing
  url: https://array.com/product-pricing/all-features
- group: operate
  title: ''
  type: Support
  url: https://array.com/help
- group: company
  title: ''
  type: Blog
  url: https://array.com/company/newsroom
- group: company
  title: ''
  type: About
  url: https://array.com/company/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://array.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://array.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.array.com
- group: design
  href: https://artifacts.apis.io/array/lifecycle/array-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/array-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/array/llms/array-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/array-llms.txt
- group: design
  href: https://artifacts.apis.io/array/components/array-components.yml
  title: ''
  type: Components
  url: components/array-components.yml
- group: auth
  href: https://artifacts.apis.io/array/authentication/array-authentication.yml
  title: ''
  type: Authentication
  url: authentication/array-authentication.yml
- group: start
  href: https://artifacts.apis.io/array/sandbox/array-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/array-sandbox.yml
- group: design
  href: https://artifacts.apis.io/array/conventions/array-conventions.yml
  title: ''
  type: Conventions
  url: conventions/array-conventions.yml
- group: design
  href: https://artifacts.apis.io/array/errors/array-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/array-problem-types.yml
- group: build
  href: https://artifacts.apis.io/array/packages/array-packages.yml
  title: ''
  type: Packages
  url: packages/array-packages.yml
- group: build
  href: https://artifacts.apis.io/array/packages/array-packages.yml
  title: ''
  type: SDKs
  url: packages/array-packages.yml
- group: operate
  href: https://artifacts.apis.io/array/rate-limits/array-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/array-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/array/plans/array-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/array-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/array/terms/array-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/array-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/array/eligibility/array-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/array-eligibility.yml
created: '2026-07-17'
description: Array is an embedded fintech products platform that lets financial institutions, fintechs, credit-service companies, and consumer brands seamlessly integrate consumer credit, identity, and background data into their own user experiences and marketing funnels. Array packages products such as credit scores and monitoring (My Credit Manager), identity and privacy protection, background checks, credit building (BuildCredit), debt management and navigation, an offers engine, property and home-value data, and a subscription manager, delivered as embeddable white-label components, private- label experiences, and APIs so clients can drive engagement, conversion, revenue, and consumer financial progress. Headquartered in New York City and led by CEO Martin Toha, Array is backed by investors including General Catalyst. Array's production API is served from https://array.io/api with a mirrored sandbox at https://sandbox.array.io/api, and its embeddable web components load from https://embed.array.io.
  This profile was seeded from a VC portfolio lead and enriched from Array's public website, its live API error responses, its Statuspage API and its public embed loader; its developer documentation (docs.array.com, on ReadMe) is password-protected at every path, so the OpenAPI specification and Postman collection Array advertises there could not be harvested.
image: https://array.com/assets/array-featured-image.png
layout: provider
modified: '2026-10-06'
name: Array
nav: Providers
network: true
overview: 'Array is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Embedded Finance, Credit Data, and Identity.


  Array''s developer surface includes documentation, pricing, support, engineering blog, authentication, sandbox, and 20 more developer resources.'
plans:
- name: Array Plans Pricing
  plan_count: 0
  slug: array-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Array Rate Limits
  slug: array-rate-limits
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 23.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.1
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
screenshot: https://apis.io/screenshots/array/array-2026-07-25T201251.png
security:
- kind: authentication
  name: Array Authentication
  slug: array-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Array Domain Security
  slug: array-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: array
tags:
- Company
- Fintech
- Embedded Finance
- Credit Data
- Identity
- Background Checks
- Credit Monitoring
- Consumer Data
- Financial Services
website: https://array.com
---
