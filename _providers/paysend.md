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
api_count: 1
apis:
- description: Paysend Enterprise's single Payout API disburses funds worldwide to cards and bank accounts through the Paysend payments network. A multi-task POST /processing endpoint carries operations including pa
  name: Paysend Enterprise Payout API
  slug: paysend-enterprise-payout-api
artifact_total: 4
asyncapis:
- description: ''
  name: Paysend Webhooks
  slug: paysend-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/paysend/security/paysend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paysend-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paysend.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.paysend.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.paysend.com/product-overview/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.paysend.com/endpoints/get-processing-status/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.paysend.com/authentication-and-idempotency/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paysend
- group: company
  title: ''
  type: Blog
  url: https://paysend.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloud.paysend.com/web/docs/Global_Privacy_Policy_Paysend.pdf
- group: other
  title: ''
  type: Product
  url: https://paysend.com/enterprise
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.paysend.com/
- group: operate
  title: ''
  type: Support
  url: https://help.paysend.com/hc/en-us
- group: auth
  title: ''
  type: Compliance
  url: https://paysend.com/en/blog/paysend-compliance-security-digital-money-transfers
- group: design
  href: https://artifacts.apis.io/paysend/conventions/paysend-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paysend-conventions.yml
- group: design
  href: https://artifacts.apis.io/paysend/conventions/paysend-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paysend-conventions.yml
- group: design
  href: https://artifacts.apis.io/paysend/errors/paysend-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/paysend-error-codes.yml
- group: start
  href: https://artifacts.apis.io/paysend/sandbox/paysend-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paysend-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paysend/asyncapi/paysend-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paysend-webhooks.yml
- group: design
  href: https://artifacts.apis.io/paysend/conformance/paysend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paysend-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paysend/mcp/paysend-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/paysend-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paysend/llms/paysend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paysend-llms.txt
- group: other
  href: https://artifacts.apis.io/paysend/privacy/paysend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paysend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paysend/compliance/paysend-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paysend-compliance.yml
created: '2026-07-24'
description: 'Paysend is a London-headquartered global fintech, founded in 2017, building a cross-border digital payments network that moves money to bank accounts, cards, and wallets across 170+ countries in 40+ currencies for more than 11 million consumers and a growing base of enterprise clients. Alongside its consumer money-transfer app, Paysend operates Paysend Enterprise, a business-facing payments platform whose developer surface is a single Payout API: one integration disburses funds worldwide to cards and accounts, with FX rate lookups, bank and card tokenization utilities, partner statements, and balance queries. The API is a partner-provisioned, enterprise integration (United Kingdom home market) rather than a fully public self-serve product — authentication is API key plus HMAC digital signature (X-OPP-Signature), requests are idempotent via a request id and date, and payout status is delivered through configurable webhook notifications. Paysend documents this surface openly
  on a Docusaurus developer portal with a sandbox mock service, but does not publish a downloadable OpenAPI/Swagger definition or a public base URL.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Paysend
nav: Providers
network: true
overview: 'Paysend is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, United Kingdom, Cross-Border, Money Transfer, and Payouts.


  The Paysend catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Paysend''s developer surface includes documentation, API reference, authentication, engineering blog, getting-started guide, support, sandbox, and 16 more developer resources.'
random_paper: 36
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    base: 37.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.1
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 64.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 38.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paysend/paysend-2026-08-07T191655.png
security:
- kind: authentication
  name: Paysend Authentication
  slug: paysend-authentication
  summary_line: apiKey/hmac-signature · 2 schemes
- kind: domain-security
  name: Paysend Domain Security
  slug: paysend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paysend
tags:
- Payments
- United Kingdom
- Cross-Border
- Money Transfer
- Payouts
- Payment Processing
- Foreign Exchange
- Remittances
- Fintech
- Cross-Border Payments
website: https://paysend.com/
---
