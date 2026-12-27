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
  - '{''url'': ''https://outpostnow.com'', ''status'': 301, ''note'': ''declared website redirects to https://outpost.ai/ — a different registrable domain (outpostnow.com -> outpost.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    idempotency: documented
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
  score: 25.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API that automates tax registration, calculation, and filing while the merchant keeps their own checkout and PSP. Server-to-server, OAuth2 client-credentials. Covers tax calculations, tax transac
  name: Outpost Tax of Record API
  slug: outpost-tax-of-record-api
- description: REST API to issue proforma invoices for B2B customers paying by bank transfer, receive settlement webhooks, and retrieve tax invoices for payments and refunds processed through Outpost. Server-to-serv
  name: Outpost Merchant of Record API
  slug: outpost-merchant-of-record-api
- description: Partner REST API to onboard existing merchants onto Outpost services with a hosted onboarding UI and asynchronous review workflow. JWT bearer auth, /partner/api prefix, staging and production environm
  name: Outpost Hosted Onboarding (Partner) API
  slug: outpost-hosted-onboarding-partner-api
artifact_total: 6
asyncapis:
- description: ''
  name: Outpost Merchant Of Record Webhooks
  slug: outpost-merchant-of-record-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://outpostnow.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://outpostnow.com/docs/api/tax-of-record/
- group: docs
  title: ''
  type: Documentation
  url: https://outpostnow.com/docs/api/tax-of-record/
- group: docs
  title: ''
  type: APIReference
  url: https://outpostnow.com/docs/api/tax-of-record/
- group: company
  title: ''
  type: Blog
  url: https://outpostnow.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://outpostnow.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outpostnow.com/mor-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outpostnow.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/outpost/authentication/outpost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outpost-authentication.yml
- group: design
  href: https://artifacts.apis.io/outpost/conventions/outpost-conventions.yml
  title: ''
  type: Conventions
  url: conventions/outpost-conventions.yml
- group: design
  href: https://artifacts.apis.io/outpost/conventions/outpost-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/outpost-conventions.yml
- group: design
  href: https://artifacts.apis.io/outpost/errors/outpost-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/outpost-problem-types.yml
- group: design
  href: https://artifacts.apis.io/outpost/asyncapi/outpost-merchant-of-record-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/outpost-merchant-of-record-webhooks.yml
- group: design
  href: https://artifacts.apis.io/outpost/lifecycle/outpost-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/outpost-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/outpost/sandbox/outpost-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/outpost-sandbox.yml
- group: design
  href: https://artifacts.apis.io/outpost/data-model/outpost-data-model.yml
  title: ''
  type: DataModel
  url: data-model/outpost-data-model.yml
- group: design
  href: https://artifacts.apis.io/outpost/conformance/outpost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outpost-conformance.yml
- group: agent
  href: https://artifacts.apis.io/outpost/mcp/outpost-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/outpost-mcp.yml
- group: agent
  href: https://artifacts.apis.io/outpost/llms/outpost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outpost-llms.txt
- group: auth
  href: https://artifacts.apis.io/outpost/security/outpost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outpost-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/outpost/terms/outpost-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/outpost-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/outpost/privacy/outpost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/outpost-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/outpost/eligibility/outpost-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/outpost-eligibility.yml
created: '2026-07-17'
description: Outpost is a Merchant of Record and Tax of Record platform for cross-border commerce, letting retailers sell into new markets while Outpost takes on the legal and tax liability — local payments, VAT/GST/sales-tax registration, calculation and filing, proforma invoicing for B2B bank transfers, and hosted merchant onboarding. Its server-to-server REST APIs (Tax of Record, Merchant of Record, and Hosted Onboarding) use OAuth2 client-credentials and JWT bearer authentication so merchants keep their own checkout and payment service providers (Stripe, Adyen) while Outpost handles compliance across jurisdictions. Founded by ex-Revolut operator Will Mahon-Heap and backed by Ribbit Capital and Better Tomorrow Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/outpost.png
layout: provider
modified: '2026-07-20'
name: Outpost
nav: Providers
network: true
overview: 'Outpost is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Merchant of Record, Tax of Record, Cross-Border Commerce, and Payments.


  The Outpost catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Outpost''s developer surface includes documentation, API reference, engineering blog, support, authentication, sandbox, and 17 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 36.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 78.6
    operational_transparency: 7.1
  previous_composite: 36.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/outpost/outpost-2026-08-07T191059.png
security:
- kind: authentication
  name: Outpost Authentication
  slug: outpost-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Outpost Domain Security
  slug: outpost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: outpost
tags:
- Company
- Merchant of Record
- Tax of Record
- Cross-Border Commerce
- Payments
- Tax Compliance
- E-Commerce
- VAT
- Fintech
- Invoicing
- Onboarding
website: https://outpostnow.com
---
