---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 27.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Merchant-facing payment API for GCash mini programs — cashier payment, payment inquiry, refund and refund inquiry, plus OAuth2 user authorization (authCode -> applyToken). Signed requests (Client-Id +
  name: GCash Mini Program Open API
  slug: gcash-mini-program-open-api
- description: GCash API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: GCash API
  slug: gcash-api
artifact_total: 16
asyncapis:
- description: ''
  name: Gcash Payments Webhooks
  slug: gcash-payments-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gcash/capabilities/gcash-capability-edges.yml
  title: GCash Business Capability Map
  type: CapabilityMap
  url: capabilities/gcash-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/gcash/rules/gcash-rules.yml
  title: ''
  type: Spectral
  url: rules/gcash-rules.yml
- group: design
  href: https://artifacts.apis.io/gcash/json-ld/gcash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gcash-context.jsonld
- group: design
  href: https://artifacts.apis.io/gcash/vocabulary/gcash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gcash-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gcash/data-model/gcash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gcash-data-model.yml
- group: other
  href: https://artifacts.apis.io/gcash/hosts/gcash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gcash-hosts.yml
- group: other
  href: https://artifacts.apis.io/gcash/vendors/gcash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gcash-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://gcash.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apiportal.gcash.com
- group: docs
  title: ''
  type: Documentation
  url: https://miniprogram.gcash.com/docs/miniprogram_gcash/mpdev/openapi_overview
- group: docs
  title: ''
  type: APIReference
  url: https://miniprogram.gcash.com/docs/miniprogram_gcash/mpdev/api_api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://miniprogram.gcash.com/docs/miniprogram_gcash/mpdev/developer-guide
- group: operate
  title: ''
  type: Support
  url: https://gcash.com/business/api-portal-faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gcash.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gcash.com/privacy-notice
- group: auth
  href: https://artifacts.apis.io/gcash/authentication/gcash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gcash-authentication.yml
- group: design
  href: https://artifacts.apis.io/gcash/conventions/gcash-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gcash-conventions.yml
- group: design
  href: https://artifacts.apis.io/gcash/conventions/gcash-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gcash-conventions.yml
- group: design
  href: https://artifacts.apis.io/gcash/errors/gcash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gcash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gcash/asyncapi/gcash-payments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gcash-payments-webhooks.yml
- group: start
  href: https://artifacts.apis.io/gcash/sandbox/gcash-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gcash-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/gcash/mcp/gcash-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gcash-mcp.yml
- group: design
  href: https://artifacts.apis.io/gcash/lifecycle/gcash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gcash-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gcash/conformance/gcash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gcash-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gcash/well-known/gcash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gcash-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gcash/well-known/gcash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gcash-security.txt
- group: auth
  title: ''
  type: Security
  url: https://gcash.com/vulnerability-disclosure-program/policy
- group: auth
  href: https://artifacts.apis.io/gcash/security/gcash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gcash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gcash/security/gcash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gcash-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gcash/terms/gcash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gcash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gcash/privacy/gcash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gcash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gcash/eligibility/gcash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gcash-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gcash/ai-preferences/gcash-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gcash-ai-preferences.yml
coverage:
  checked: '2026-12-09'
  detail: API documentation requires partner onboarding and OAuth2 credentials, preventing public access.
  evidence:
  - status: 200
    url: https://apiportal.gcash.com
  reason: auth-required
  state: gated
created: '2026-07-17'
description: 'GCash (operated by Mynt / G-Xchange, Inc.) is the Philippines'' largest mobile wallet and e-money platform, offering payments, transfers, QR checkout, bills payment, savings, lending and insurance to tens of millions of users. For developers and businesses it exposes a partner-gated API surface: the GCash API Portal (discover and subscribe to API products such as In-Store QR, Webpay, GLife and Funds Disbursement) and the GCash Mini Program Open API, which lets merchants build in-app mini programs with cashier payments, refunds and user authorization. API requests are secured with per-request RSA256/ECC224 signatures plus an OAuth2 authorization-code user flow, with idempotent payment operations and asynchronous webhook notifications. This profile was seeded as a portfolio lead and enriched from GCash''s public developer documentation.'
image: https://logo.clearbit.com/gcash.com
json_schemas:
- name: PostV1AuthorizationsApplytokenRequest
  property_count: 5
  slug: gcash-post-v1-authorizations-applytoken-request
- name: PostV1AuthorizationsApplytokenResponse
  property_count: 7
  slug: gcash-post-v1-authorizations-applytoken-response
- name: PostV1PaymentsPayRequest
  property_count: 16
  slug: gcash-post-v1-payments-pay-request
- name: PostV1PaymentsPayResponse
  property_count: 11
  slug: gcash-post-v1-payments-pay-response
- name: PostV1PaymentsRefundRequest
  property_count: 7
  slug: gcash-post-v1-payments-refund-request
- name: PostV1PaymentsRefundResponse
  property_count: 4
  slug: gcash-post-v1-payments-refund-response
jsonld:
- class_count: 8
  name: Gcash Context
  property_count: 40
  slug: gcash-context
layout: provider
modified: '2026-07-19'
name: GCash
nav: Providers
network: true
overview: 'GCash is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Mobile Wallet, E-Money, and Fintech.


  The GCash catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GCash''s developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, and 27 more developer resources.'
plans:
- name: GCash Plans Pricing
  plan_count: 31
  slug: gcash-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: GCash API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: gcash-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    base: 40.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.52
  coverage:
    artifact_dirs: 33
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 41.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
screenshot: https://apis.io/screenshots/gcash/gcash-2026-07-25T215519.png
security:
- kind: authentication
  name: GCash Authentication
  slug: gcash-authentication
  summary_line: signature/oauth2 · 3 schemes
- kind: domain-security
  name: GCash Domain Security
  slug: gcash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GCash Vulnerability Disclosure
  slug: gcash-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: gcash-payments-pay-and-refund
  slug: gcash-payments-pay-and-refund
  url: https://artifacts.apis.io/gcash/skills/gcash-payments-pay-and-refund.md
slug: gcash
tags:
- Company
- Payments
- Mobile Wallet
- E-Money
- Fintech
- Digital Payments
- Philippines
- QR Payments
website: https://gcash.com/
---
