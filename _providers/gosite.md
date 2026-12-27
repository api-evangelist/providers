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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    error_semantics: false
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The GoSite developer API, marketed at developers.gosite.com in two families — Business Growth APIs (online presence, listings, lead generation) and Business Management APIs (scheduling, invoicing, pay
  name: GoSite API
  slug: gosite-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.gosite.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.gosite.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.gosite.com/api-access
- group: docs
  title: ''
  type: Documentation
  url: https://help.gosite.com/en/knowledge-base
- group: operate
  title: ''
  type: Support
  url: https://help.gosite.com/en/knowledge-base
- group: company
  title: ''
  type: Blog
  url: https://www.gosite.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gosite.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.gosite.com/signup
- group: start
  title: ''
  type: Login
  url: https://cloud.gosite.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gosite.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gosite.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/gosite/plans/gosite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gosite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gosite/rate-limits/gosite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gosite-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/gosite/authentication/gosite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gosite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gosite/security/gosite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gosite-domain-security.yml
- group: design
  href: https://artifacts.apis.io/gosite/lifecycle/gosite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gosite-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/gosite/llms/gosite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gosite-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gosite/terms/gosite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gosite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gosite/privacy/gosite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gosite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gosite/eligibility/gosite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gosite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gosite/ai-preferences/gosite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gosite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gosite/data-license/gosite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gosite-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: GoSite's developer portal requires a paid GoSite customer account plus an approved "request API access" form before it will issue the API key needed to view its Swagger reference, and the reference host that form points at (https://api.developers.gosite.com/docs/) has additionally gone to nginx 502 Bad Gateway on every path, so no contract is reachable even to a would-be applicant.
  evidence:
  - status: 200
    url: https://developers.gosite.com/api-access
  - status: 502
    url: https://api.developers.gosite.com/docs/
  - status: 401
    url: https://api.gosite.com/openapi.json
  - status: 200
    url: https://developer.gosite.com/
  reason: sales-gate
  state: gated
created: '2026-08-22'
description: 'GoSite is a San Diego, California software company that sells an all-in-one digital presence and business-management platform to local service businesses — HVAC, plumbing, electrical, handyman, home cleaning, locksmith, moving, auto detailing, landscaping and pest control operators. The platform bundles a done-for-you website and domain, online directory and Google Business Profile listing management, review generation, a unified Messenger inbox, appointment booking and scheduling, contactless payments, invoicing, and a Contact Hub CRM, delivered through a web app and iOS/Android mobile apps. GoSite markets a developer program at developers.gosite.com covering "Business Growth" and "Business Management" APIs, with Contact Hub (CRUD over contacts) listed as the available surface and Sites, Placements, Invoices and Emails listed as coming soon. Access to the API is approval-gated: a prospective integrator must create a GoSite customer account, submit a request-access form, and
  be issued an API key before the Swagger reference can be used. The company has raised roughly $60M from Left Lane Capital and Longley Capital and remains privately held and independently operated.'
image: https://dufzo4epsnvlh.cloudfront.net/image/gosite_logo.png
layout: provider
modified: '2026-08-22'
name: GoSite
nav: Providers
network: true
overview: 'GoSite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Small Business, Local Services, Website Builder, and Reputation Management.


  GoSite''s developer surface includes getting-started guide, documentation, support, engineering blog, pricing, signup flow, authentication, and 15 more developer resources.'
plans:
- name: GoSite Plans Pricing
  plan_count: 2
  slug: gosite-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: GoSite Rate Limits
  slug: gosite-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 27.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 27.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gosite/gosite-2026-09-02T145626.png
security:
- kind: authentication
  name: GoSite Authentication
  slug: gosite-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GoSite Domain Security
  slug: gosite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gosite
tags:
- Company
- Small Business
- Local Services
- Website Builder
- Reputation Management
- Reviews
- Messaging
- Scheduling
- Appointments
- Payments
- Invoicing
- CRM
- Contact Management
- Local SEO
- Home Services
- Field Service Management
website: https://www.gosite.com/
---
