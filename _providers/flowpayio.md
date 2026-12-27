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
- description: Flowpay's REST partner API for the Fully Embedded (Native) lending flow - customer onboarding and service activation, open-banking account and transaction ingestion, offer request/recalculation/retrie
  name: Flowpay Partner API
  slug: flowpay-partner-api
- description: Partner-implemented endpoint (GET /v1/sales) that supplies Flowpay with a merchant's paginated sales/order history (status, delivery, payment, currency, totals, line items) so Flowpay can score and pe
  name: Flowpay Sales Transactions API
  slug: flowpay-sales-transactions-api
artifact_total: 5
asyncapis:
- description: 'Flowpay notifies partner applications of asynchronous events via HTTPS POST webhooks. Each delivery is signed with an HMAC-SHA256 signature in the `x-flowpay-sig` header and carries an `x-flowpay-ts` '
  name: Flowpay Webhooks
  slug: flowpayio-webhooks-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/flowpayio/security/flowpayio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowpayio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowpay.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.flowpay.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.flowpay.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.flowpay.io/specifications/fully-embedded-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.flowpay.io/
- group: company
  title: ''
  type: Blog
  url: https://www.flowpay.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.flowpay.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://my.flowpay.io/signup
- group: start
  title: ''
  type: Login
  url: https://my.flowpay.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flowpay.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flowpay.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flowpay-io
- group: auth
  href: https://artifacts.apis.io/flowpayio/authentication/flowpayio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowpayio-authentication.yml
- group: design
  href: https://artifacts.apis.io/flowpayio/conventions/flowpayio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flowpayio-conventions.yml
- group: design
  href: https://artifacts.apis.io/flowpayio/errors/flowpayio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flowpayio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flowpayio/lifecycle/flowpayio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flowpayio-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/flowpayio/sandbox/flowpayio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flowpayio-sandbox.yml
- group: docs
  href: https://artifacts.apis.io/flowpayio/asyncapi/flowpayio-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/flowpayio-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/flowpayio/asyncapi/flowpayio-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/flowpayio-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/flowpayio/data-model/flowpayio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowpayio-data-model.yml
- group: design
  href: https://artifacts.apis.io/flowpayio/conformance/flowpayio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowpayio-conformance.yml
- group: build
  href: https://artifacts.apis.io/flowpayio/packages/flowpayio-packages.yml
  title: ''
  type: Packages
  url: packages/flowpayio-packages.yml
- group: build
  href: https://artifacts.apis.io/flowpayio/packages/flowpayio-packages.yml
  title: ''
  type: SDKs
  url: packages/flowpayio-packages.yml
- group: design
  href: https://artifacts.apis.io/flowpayio/components/flowpayio-components.yml
  title: ''
  type: Components
  url: components/flowpayio-components.yml
- group: agent
  href: https://artifacts.apis.io/flowpayio/mcp/flowpayio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/flowpayio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flowpayio/llms/flowpayio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowpayio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/flowpayio/terms/flowpayio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flowpayio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flowpayio/privacy/flowpayio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flowpayio-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/flowpayio/ai-preferences/flowpayio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flowpayio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flowpayio/data-license/flowpayio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flowpayio-data-license.yml
created: '2026-07-17'
description: Flowpay is an embedded-lending fintech that provides fast, flexible, non-purpose financing of up to EUR 100,000 to small and medium-sized businesses across the Czech Republic, Slovakia, and the Netherlands. Its AI-driven platform lets e-commerce, point-of-sale, accounting, and banking partners embed an end-to-end lending journey - customer onboarding and identity verification, open-banking and sales-transaction data ingestion, personalized offer generation, and financing origination, document signing, and repayment - directly into their own products via a REST partner API, hosted iframe/linkout surfaces, and a modular JavaScript/React embed SDK. Authentication is OAuth 2.0 client-credentials (Auth0), with HMAC-SHA256 signed webhooks for customer-scoring and financing-state events. Flowpay is a Techstars-backed company.
image: https://cdn.prod.website-files.com/67f67c483b46bf33a3c28b20/688a66eddaf45373ea01c930_OG%20(2).png
layout: provider
modified: '2026-07-19'
name: flowpay.io
nav: Providers
network: true
overview: 'flowpay.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financing, Lending, Embedded Finance, and Fintech.


  The flowpay.io catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  flowpay.io''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 24 more developer resources.'
random_paper: 26
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 20.4
      score: 16.1
      weight: 0.15
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.49
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 35.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 39.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowpayio/flowpayio-2026-07-25T214838.png
security:
- kind: authentication
  name: flowpay.io Authentication
  slug: flowpayio-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: flowpay.io Domain Security
  slug: flowpayio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flowpayio
tags:
- Company
- Financing
- Lending
- Embedded Finance
- Fintech
- Small Business
- Open Banking
- Payments
website: https://flowpay.io/
---
