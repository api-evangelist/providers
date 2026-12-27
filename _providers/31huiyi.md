---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://31api.31huiyi.com
  baseurl_source: declared
  description: The 31huiyi (31会议) OpenAPI — an OAuth 2.0 bearer-protected REST surface documented in the public developer center at api-help.31huiyi.com. It exposes attendee registration and lifecycle, check-in, sch
  name: 31 OpenAPI
  slug: 31huiyi-openapi
artifact_total: 9
asyncapis:
- description: ''
  name: 31Huiyi Webhooks
  slug: 31huiyi-webhooks
collections:
- collection_type: postman
  name: OpenAPI
  slug: postman-31huiyi-openapi
common:
- group: auth
  href: https://artifacts.apis.io/31huiyi/security/31huiyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/31huiyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.31huiyi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-help.31huiyi.com/zh/home
- group: docs
  title: ''
  type: Documentation
  url: https://api-help.31huiyi.com/zh/home
- group: docs
  title: ''
  type: APIReference
  url: https://api-help.31huiyi.com/zh/home
- group: start
  title: ''
  type: GettingStarted
  url: https://api-help.31huiyi.com/zh/oauth
- group: operate
  title: ''
  type: HelpCenter
  url: https://lite-help.31huiyi.com
- group: operate
  title: ''
  type: Support
  url: https://www.31huiyi.com/home/about#concat
- group: company
  title: ''
  type: Blog
  url: https://www.31huiyi.com/article/newslist_hy/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.31huiyi.com/price
- group: start
  title: ''
  type: SignUp
  url: https://lite.31huiyi.com/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.31huiyi.com/special/termsofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.31huiyi.com/special/privacyclause
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.31huiyi.com/article/newslist_hy/update
- group: build
  href: https://artifacts.apis.io/31huiyi/postman/31huiyi-openapi.postman_collection.json
  title: ''
  type: Postman
  url: postman/31huiyi-openapi.postman_collection.json
- group: commercial
  href: https://artifacts.apis.io/31huiyi/plans/31huiyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/31huiyi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/31huiyi/rate-limits/31huiyi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/31huiyi-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/31huiyi/authentication/31huiyi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/31huiyi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/31huiyi/scopes/31huiyi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/31huiyi-scopes.yml
- group: design
  href: https://artifacts.apis.io/31huiyi/conventions/31huiyi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/31huiyi-conventions.yml
- group: design
  href: https://artifacts.apis.io/31huiyi/errors/31huiyi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/31huiyi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/31huiyi/lifecycle/31huiyi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/31huiyi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/31huiyi/conformance/31huiyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/31huiyi-conformance.yml
- group: design
  href: https://artifacts.apis.io/31huiyi/asyncapi/31huiyi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/31huiyi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/31huiyi/well-known/31huiyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/31huiyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/31huiyi/well-known/31huiyi-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/31huiyi-openid-configuration.json
- group: start
  href: https://artifacts.apis.io/31huiyi/sandbox/31huiyi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/31huiyi-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/31huiyi/changelog/31huiyi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/31huiyi-changelog.yml
- group: agent
  href: https://artifacts.apis.io/31huiyi/mcp/31huiyi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/31huiyi-mcp.yml
- group: design
  href: https://artifacts.apis.io/31huiyi/data-model/31huiyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/31huiyi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/31huiyi/llms/31huiyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/31huiyi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/31huiyi/terms/31huiyi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/31huiyi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/31huiyi/privacy/31huiyi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/31huiyi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/31huiyi/eligibility/31huiyi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/31huiyi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/31huiyi/data-license/31huiyi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/31huiyi-data-license.yml
created: '2026-09-05'
description: 31huiyi (31会议 / 31Event) is the digital event and exhibition SaaS platform operated by Shanghai Bayantu Information Technology Co., Ltd. (上海八彦图信息科技有限公司), founded 2010 and headquartered in Shanghai, China. It runs a product family covering conference management (31大会易), lightweight event management (31轻会), exhibition management (31展览云), on-site smart check-in and reception (31智慧现场), virtual events and an event AI assistant. It publishes a public developer center at api-help.31huiyi.com documenting an OAuth 2.0 / OpenID Connect protected REST OpenAPI at 31api.31huiyi.com, covering attendee registration, check-in, schedules, speakers, exhibitors, tickets, reception and CMS, plus a set of outbound push (webhook) callbacks a customer implements to receive check-in, attendee and exhibitor data.
finops:
- has_sources: true
  method: derived
  name: 31huiyi Finops
  primary_unit: subscription
  service_category: ''
  slug: 31huiyi-finops
  template: false
image: https://api-help.31huiyi.com/system-image/logo.png
layout: provider
modified: '2026-09-05'
name: 31huiyi
nav: Providers
network: true
overview: '31huiyi is listed with 1 API on the [APIs.io](https://apis.io/) network: 31 OpenAPI. Tagged areas include Company, Event, Event Management, Conferences, and Exhibitions.


  The 31huiyi catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  31huiyi''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: 31huiyi Plans Pricing
  plan_count: 5
  slug: 31huiyi-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: 31huiyi Rate Limits
  slug: 31huiyi-rate-limits
scopes:
- name: 31huiyi Scopes
  scope_count: 9
  slug: 31huiyi-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 42.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.5
  coverage:
    artifact_dirs: 30
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 64.7
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 44.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/31huiyi/31huiyi-2026-10-11T092038.png
security:
- kind: authentication
  name: 31huiyi Authentication
  slug: 31huiyi-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: 31huiyi Domain Security
  slug: 31huiyi-domain-security
  summary_line: TLSv1.2
slug: 31huiyi
tags:
- Company
- Event
- Event Management
- Conferences
- Exhibitions
- Registration
- Check-in
- Scheduling
- Ticketing
- Software-as-a-Service
- China
website: https://www.31huiyi.com/
---
