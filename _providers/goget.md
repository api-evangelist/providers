---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Automate on-demand deliveries with GoGet — create, update, and cancel jobs, estimate fees, check coverage and availability, track GoGetters live, and receive job-status webhooks. Authenticated with an
  name: GoGet Delivery API
  slug: goget-delivery-api
artifact_total: 4
asyncapis:
- description: ''
  name: Goget Jobs Webhooks
  slug: goget-jobs-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://goget.my
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.goget.my/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.goget.my/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.goget.my/
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.goget.my/
- group: start
  title: ''
  type: SignUp
  url: https://app.goget.my/
- group: operate
  title: ''
  type: Support
  url: https://support.goget.my/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://goget.my/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://goget.my/business/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goget.my/terms_conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goget.my/privacy_policy
- group: operate
  title: ''
  type: StatusPage
  url: https://gogetmy.instatus.com/
- group: auth
  href: https://artifacts.apis.io/goget/authentication/goget-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goget-authentication.yml
- group: design
  href: https://artifacts.apis.io/goget/errors/goget-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goget-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goget/lifecycle/goget-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goget-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goget/asyncapi/goget-jobs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/goget-jobs-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/goget/mcp/goget-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/goget-mcp.yml
- group: design
  href: https://artifacts.apis.io/goget/conventions/goget-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goget-conventions.yml
- group: design
  href: https://artifacts.apis.io/goget/data-model/goget-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goget-data-model.yml
- group: agent
  href: https://artifacts.apis.io/goget/llms/goget-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goget-llms.txt
- group: auth
  href: https://artifacts.apis.io/goget/security/goget-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goget-domain-security.yml
- group: other
  href: https://artifacts.apis.io/goget/privacy/goget-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goget-privacy-policy.yml
created: '2026-07-17'
description: GoGet is a Malaysian on-demand workforce and delivery technology company whose network of verified workers, called GoGetters, powers same-day delivery, dispatch, and blended-workforce staffing for more than 10,000 businesses across Klang Valley, Penang, Negeri Sembilan and Johor Bahru. Beyond its consumer and business apps, GoGet exposes the GoGet Delivery API so merchants can automate on-demand deliveries end to end — create and manage jobs, estimate delivery fees, verify coverage and availability, track GoGetters live, and receive job lifecycle events via webhooks. Integration is free and typically completed in one to two weeks. GoGet is backed by 500 Global.
image: https://web.goget.my/assets/images/og/logo_1200_630.png
layout: provider
modified: '2026-07-19'
name: GoGet
nav: Providers
network: true
overview: 'GoGet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Delivery, Logistics, On-Demand, and Gig Economy.


  The GoGet catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  GoGet''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, pricing, and 15 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 35.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.59
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 35.6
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
screenshot: https://apis.io/screenshots/goget/goget-2026-07-25T220015.png
security:
- kind: authentication
  name: GoGet Authentication
  slug: goget-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: GoGet Domain Security
  slug: goget-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goget
tags:
- Company
- Delivery
- Logistics
- On-Demand
- Gig Economy
- Workforce
- Dispatch
- Malaysia
- Webhook
website: https://goget.my
---
