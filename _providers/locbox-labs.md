---
access_model:
  confidence: medium
  label: Partner-gated
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://github.com/LocBoxLabs/hownd-examples
  - https://hownd.com/pricing/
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
    dynamic_client_registration: true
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A secured REST API that lets an approved Hownd partner manage Subscribers on behalf of Hownd customers (merchants and businesses). Partners are issued OAuth 2.0 client credentials and retrieve a beare
  name: Hownd Partner API
  slug: hownd-partner-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/locbox-labs/security/locbox-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locbox-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hownd.com
- group: docs
  title: ''
  type: Documentation
  url: https://hownd.com/knowledge-base/
- group: start
  title: ''
  type: GettingStarted
  url: https://hownd.com/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LocBoxLabs
- group: commercial
  title: ''
  type: Pricing
  url: https://hownd.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/locbox-labs/plans/locbox-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/locbox-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/locbox-labs/rate-limits/locbox-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/locbox-labs-rate-limits.yml
- group: start
  title: ''
  type: Login
  url: https://hownd.app/sign-in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hownd.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hownd.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://hownd.com/data-protection-addendum/
- group: company
  title: ''
  type: Blog
  url: https://hownd.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://hownd.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://hownd.com/contact/
- group: build
  href: https://artifacts.apis.io/locbox-labs/packages/locbox-labs-packages.yml
  title: ''
  type: Packages
  url: packages/locbox-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/locbox-labs/well-known/locbox-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/locbox-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/locbox-labs/authentication/locbox-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/locbox-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/locbox-labs/conventions/locbox-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/locbox-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/locbox-labs/conformance/locbox-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/locbox-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/locbox-labs/lifecycle/locbox-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/locbox-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/locbox-labs/components/locbox-labs-components.yml
  title: ''
  type: Components
  url: components/locbox-labs-components.yml
- group: agent
  href: https://artifacts.apis.io/locbox-labs/llms/locbox-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/locbox-labs-llms.txt
created: '2026-07-17'
description: LocBox Labs is the engineering identity behind Hownd, Inc. (formerly FetchRev, originally LocBox), a Tempe, Arizona automated promotions and local-merchant marketing platform that helps restaurants, health and beauty businesses, family entertainment centers, attractions and retail merchants generate new and repeat customers. The platform runs automated marketing across website popups, email drip and birthday campaigns, social media, buy-now promos, gift cards, a promo discovery portal, the MyHownd consumer mobile app, and guest-WiFi capture, billed at a flat monthly fee plus a share of each transaction. Merchants work in the Hownd app at hownd.app, with the legacy FetchRev merchant application still served at app.locbox.com. Hownd operates a partner-gated REST API at partner-api.hownd.com that lets approved partners manage subscribers on behalf of Hownd merchants; it is authenticated with OAuth 2.0 client-credentials against the company's Auth0 tenant and scoped per merchant
  with an X-Tenant-Id header. No OpenAPI, public API reference, or developer portal is published for it — the only public documentation is the first-party example repository in the company's LocBoxLabs GitHub org.
image: https://s21429.pcdn.co/wp-content/uploads/2020/05/hownd-logo-blue.svg
layout: provider
modified: '2026-08-13'
name: LocBox Labs
nav: Providers
network: true
overview: 'LocBox Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Promotions, Local Marketing, and Small Business.


  LocBox Labs'' developer surface includes documentation, getting-started guide, pricing, engineering blog, support, authentication, and 17 more developer resources.'
plans:
- name: LocBox Labs Plans Pricing
  plan_count: 1
  slug: locbox-labs-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: LocBox Labs Rate Limits
  slug: locbox-labs-rate-limits
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 29.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.34
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 31.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/locbox-labs/locbox-labs-2026-07-25T225435.png
security:
- kind: authentication
  name: LocBox Labs Authentication
  slug: locbox-labs-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: LocBox Labs Domain Security
  slug: locbox-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: locbox-labs
tags:
- Company
- Marketing
- Promotions
- Local Marketing
- Small Business
- Automation
- Coupons
- Email Marketing
- Loyalty
- Guest WiFi
- Family Entertainment
- Restaurant
website: https://hownd.com
---
