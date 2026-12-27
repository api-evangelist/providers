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
    agent_skills: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: 'The Hotmart authorization server. Exchanges a developer credential (client_id/client_secret, presented with HTTP Basic) for a short-lived OAuth 2.0 client_credentials access token, which is then sent '
  name: Hotmart Authentication (OAuth 2.0)
  slug: hotmart-authentication-oauth-20
- description: 'Read and manage recurring subscriptions on a Hotmart product — list subscribers with status, plan and date filters, pull a subscriber''s purchase history, list subscription transactions and summaries, '
  name: Hotmart Subscriptions API
  slug: hotmart-subscriptions-api
- description: Sales reporting and post-sale actions for a Hotmart producer — sales history, sales summary, per-transaction price breakdown, commission split across producer, co-producer and affiliate, buyer records
  name: Hotmart Sales API
  slug: hotmart-sales-api
- description: Create and list Hotmart payment links, attach additional offers and plans to a link, and charge a saved payment token by offer or by arbitrary value — the programmatic equivalent of Hotmart's hosted c
  name: Hotmart Payment Link API
  slug: hotmart-payment-link-api
- description: The product catalog surface — list products, read a product's offers and plans by ucode, update product configuration, and create, read and delete discount coupons for a product.
  name: Hotmart Products API
  slug: hotmart-products-api
- description: The members-area / LMS surface. Lists Club modules and pages for a subdomain, lists enrolled users, and reads a user's lesson-by-lesson progress — the content-consumption side of a Hotmart product, di
  name: Hotmart Club (Members Area) API
  slug: hotmart-club-members-area-api
- description: The logistics/fulfillment partner surface for physical products sold through Hotmart. Manages partner credentials, creates and updates products and variants, posts shipment status and tracking updates
  name: Hotmart Physical Products API
  slug: hotmart-physical-products-api
- description: The smaller documented surfaces — event ticket information and participant lists (/events/api/v1), account information (/accounts/api/v1/info), the authenticated user profile (/user/api/v1/me), and in
  name: Hotmart Events, Account and User API
  slug: hotmart-events-account-and-user-api
artifact_total: 20
asyncapis:
- description: ''
  name: Hotmart Webhooks
  slug: hotmart-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/hotmart/plans/hotmart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hotmart-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hotmart/mcp/hotmart-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hotmart-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hotmart/security/hotmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotmart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotmart.com/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.hotmart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.hotmart.com/docs/en/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.hotmart.com/docs/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.hotmart.com/docs/en/start/
- group: operate
  title: ''
  type: Support
  url: https://help.hotmart.com/en
- group: company
  title: ''
  type: Blog
  url: https://hotmart.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hotmart-Org
- group: commercial
  title: ''
  type: Pricing
  url: https://hotmart.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hotmart.com/en/signup
- group: start
  title: ''
  type: Login
  url: https://app-vlc.hotmart.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hotmart.com/en/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hotmart.com/en/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hotmart.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.hotmart.com/docs/en/changelog
- group: operate
  href: https://artifacts.apis.io/hotmart/changelog/hotmart-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hotmart-changelog.yml
- group: operate
  title: ''
  type: FAQ
  url: https://developers.hotmart.com/docs/en/faq
- group: auth
  href: https://artifacts.apis.io/hotmart/authentication/hotmart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotmart-authentication.yml
- group: design
  href: https://artifacts.apis.io/hotmart/conventions/hotmart-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hotmart-conventions.yml
- group: design
  href: https://artifacts.apis.io/hotmart/errors/hotmart-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hotmart-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hotmart/lifecycle/hotmart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hotmart-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hotmart/conformance/hotmart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hotmart-conformance.yml
- group: operate
  href: https://artifacts.apis.io/hotmart/rate-limits/hotmart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hotmart-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/hotmart/sandbox/hotmart-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hotmart-sandbox.yml
- group: build
  href: https://artifacts.apis.io/hotmart/examples/hotmart-code-samples.yml
  title: ''
  type: Examples
  url: examples/hotmart-code-samples.yml
- group: design
  href: https://artifacts.apis.io/hotmart/data-model/hotmart-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hotmart-data-model.yml
- group: design
  href: https://artifacts.apis.io/hotmart/components/hotmart-components.yml
  title: ''
  type: Components
  url: components/hotmart-components.yml
- group: build
  href: https://artifacts.apis.io/hotmart/packages/hotmart-packages.yml
  title: ''
  type: Packages
  url: packages/hotmart-packages.yml
- group: design
  href: https://artifacts.apis.io/hotmart/asyncapi/hotmart-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hotmart-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hotmart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hotmart/llms/hotmart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotmart-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://hotmart.com/en/legal/cybersecurity-policy
- group: auth
  href: https://artifacts.apis.io/hotmart/security/hotmart-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hotmart-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/hotmart/terms/hotmart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hotmart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hotmart/privacy/hotmart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hotmart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hotmart/eligibility/hotmart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hotmart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hotmart/ai-preferences/hotmart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hotmart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hotmart/data-license/hotmart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hotmart-data-license.yml
created: '2026-08-04'
description: 'Hotmart is a Brazilian creator-economy platform for producing, selling and delivering digital products — online courses, ebooks, mentorships, paid communities, events and, more recently, physical products. It bundles a hosted checkout, a marketplace, an affiliate network, a members-area LMS (Hotmart Club) and payment processing as merchant of record (HotPay), and sells into more than 180 countries. Hotmart Developers is the public REST API over that platform: OAuth 2.0 client-credentials authentication, product-area path prefixes (/payments, /club, /products, /physicalproducts, /events, /accounts, /user), cursor pagination, a sparse-fieldset `select` parameter, a 500-request-per-minute rate limit, a full-parity sandbox host, and a per-product webhook (postback) event surface carrying purchase, subscription, members-area and logistics events on two independently versioned payload schemas. Hotmart publishes no OpenAPI, no SDK and no CLI — the contract an integrator works from
  is prose documentation plus per-endpoint cURL, Node and Java request samples.'
finops:
- has_sources: true
  method: derived
  name: Hotmart Finops
  primary_unit: ''
  service_category: ''
  slug: hotmart-finops
  template: true
image: https://hotmart.com/static/app-hotmart-next/images/share--general.jpg
layout: provider
mcp_servers:
- description: Hotmart operates NO MCP server. No hosted endpoint, no published package, no entry in the official MCP registry, and nothing in the Hotmart-Org GitHub organization. Two community projects wrap the Hot
  name: Hotmart MCP Server
  slug: hotmart-mcp-yml
modified: '2026-08-04'
name: Hotmart
nav: Providers
network: true
overview: 'Hotmart is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, Digital Products, Online Courses, and E-Commerce.


  The Hotmart catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Hotmart''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Hotmart Plans Pricing
  plan_count: 0
  slug: hotmart-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Hotmart Rate Limits
  slug: hotmart-rate-limits
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    base: 50.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.07
  coverage:
    artifact_dirs: 34
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 45.3
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 52.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hotmart/hotmart-2026-08-07T170326.png
security:
- kind: authentication
  name: Hotmart Authentication
  slug: hotmart-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Hotmart Domain Security
  slug: hotmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hotmart Vulnerability Disclosure
  slug: hotmart-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: Authenticate against the Hotmart Developers API
  slug: hotmart-authenticate
  url: https://artifacts.apis.io/hotmart/skills/hotmart-authenticate.md
- name: Receive and validate Hotmart webhook events
  slug: hotmart-consume-webhooks
  url: https://artifacts.apis.io/hotmart/skills/hotmart-consume-webhooks.md
- name: Reconcile Hotmart sales, commissions and refunds
  slug: hotmart-reconcile-sales
  url: https://artifacts.apis.io/hotmart/skills/hotmart-reconcile-sales.md
- name: Find overdue or cancelled subscriptions and reach their subscribers
  slug: hotmart-recover-overdue-subscriptions
  url: https://artifacts.apis.io/hotmart/skills/hotmart-recover-overdue-subscriptions.md
slug: hotmart
tags:
- Company
- Creator Economy
- Digital Products
- Online Courses
- E-Commerce
- Payments
- Subscription
- Affiliate Marketing
- Webhook
- LMS
- Brazil
website: https://hotmart.com/en
---
