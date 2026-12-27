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
api_count: 2
apis:
- description: REST API for subscription management and recurring billing — accounts, subscriptions, campaigns, tokens/virtual currency, and payment operations.
  name: Vindicia Subscribe REST API
  slug: vindicia-subscribe-rest-api
- description: REST API for machine-learning-driven recovery of failed recurring payments.
  name: Vindicia Retain REST API
  slug: vindicia-retain-rest-api
artifact_total: 5
asyncapis:
- description: ''
  name: Vindicia Webhooks
  slug: vindicia-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://vindicia.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.vindicia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.vindicia.com/category/developerhub
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vindicia.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vindicia.com/bundle/b_Subscribe_REST_API_Guide/page/topics/Overview.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vindicia.com/bundle/b_restApiQuickStartGuide
- group: operate
  title: ''
  type: Support
  url: https://docs.vindicia.com/category/contactSupport
- group: start
  title: ''
  type: SignUp
  url: https://portal.vindicia.com/portal/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vindicia.com/
- group: auth
  href: https://artifacts.apis.io/vindicia/authentication/vindicia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vindicia-authentication.yml
- group: design
  href: https://artifacts.apis.io/vindicia/asyncapi/vindicia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vindicia-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vindicia/errors/vindicia-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vindicia-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/vindicia/changelog/vindicia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vindicia-changelog.yml
- group: design
  href: https://artifacts.apis.io/vindicia/lifecycle/vindicia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vindicia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vindicia/conventions/vindicia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vindicia-conventions.yml
- group: build
  href: https://artifacts.apis.io/vindicia/packages/vindicia-packages.yml
  title: ''
  type: Packages
  url: packages/vindicia-packages.yml
- group: build
  href: https://artifacts.apis.io/vindicia/packages/vindicia-packages.yml
  title: ''
  type: SDKs
  url: packages/vindicia-packages.yml
- group: auth
  href: https://artifacts.apis.io/vindicia/security/vindicia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vindicia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vindicia/llms/vindicia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vindicia-llms.txt
created: '2026-07-17'
description: Vindicia (an Amdocs company) is a subscription-billing and payment-recovery platform for subscription businesses. Its flagship products are Vindicia Subscribe, a subscription-management and recurring-billing system, and Vindicia Retain, which uses payments intelligence and machine learning trained on billions of transactions to recover failed recurring payments and reduce involuntary churn. Vindicia Connect adds OAuth2/OpenID Connect identity for end-user authentication. The platform exposes REST APIs (Subscribe and Retain), a legacy CashBox SOAP API, documented webhooks, API-key and OAuth2 authentication, a React SDK, error-code references, dated per-product release notes, and an Atlassian status page. It integrates with major payment processors including Stripe, Adyen, Braintree, PayPal, Chase, CyberSource and ACI Worldwide.
image: https://vindicia.com/sites/default/files/vindicia-default-og-image.png
layout: provider
modified: '2026-10-06'
name: Vindicia
nav: Providers
network: true
overview: 'Vindicia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Subscription Billing, Recurring Payments, and Payment Recovery.


  The Vindicia catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Vindicia''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, authentication, and 12 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    base: 27.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.04
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 26.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vindicia/vindicia-2026-09-02T165924.png
security:
- kind: authentication
  name: Vindicia Authentication
  slug: vindicia-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Vindicia Domain Security
  slug: vindicia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vindicia
tags:
- Company
- Fintech
- Subscription Billing
- Recurring Payments
- Payment Recovery
- Subscription Management
- Payments
- Churn
website: https://www.vindicia.com/
---
