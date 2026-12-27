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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: REST payment gateway API to initiate transactions, verify transaction status, and process refunds across 150+ payment options (cards, UPI, net banking, wallets, EMI). Requests are authenticated with a
  name: Easebuzz Payment Gateway API
  slug: easebuzz-payment-gateway-api
- description: REST payouts API (Wire) to disburse funds over NEFT, RTGS, IMPS and UPI, manage beneficiaries, run vendor and tax payments, and check payout/balance status, authenticated with a merchant key, salt and
  name: Easebuzz Wire Payouts API
  slug: easebuzz-wire-payouts-api
- description: API documentation portal for Easebuzz services, providing reference and guides. No public OpenAPI spec is available without authentication.
  name: Easebuzz API Documentation
  slug: easebuzz-docs-api
- description: Easebuzz API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Easebuzz API
  slug: easebuzz-api
artifact_total: 13
asyncapis:
- description: ''
  name: Easebuzz Webhooks
  slug: easebuzz-webhooks
common:
- group: design
  href: https://artifacts.apis.io/easebuzz/rules/easebuzz-rules.yml
  title: ''
  type: Spectral
  url: rules/easebuzz-rules.yml
- group: design
  href: https://artifacts.apis.io/easebuzz/json-ld/easebuzz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/easebuzz-context.jsonld
- group: design
  href: https://artifacts.apis.io/easebuzz/vocabulary/easebuzz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/easebuzz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/easebuzz/asyncapi/easebuzz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/easebuzz-webhooks.yml
- group: design
  href: https://artifacts.apis.io/easebuzz/data-model/easebuzz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/easebuzz-data-model.yml
- group: other
  href: https://artifacts.apis.io/easebuzz/hosts/easebuzz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/easebuzz-hosts.yml
- group: build
  href: https://artifacts.apis.io/easebuzz/integrations/easebuzz-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/easebuzz-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/easebuzz/vendors/easebuzz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/easebuzz-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://easebuzz.in/security
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.easebuzz.in/docs/get-started/6v6i0r0x14zly-kyc-documents
- group: auth
  href: https://artifacts.apis.io/easebuzz/security/easebuzz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easebuzz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easebuzz.in/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.easebuzz.in/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.easebuzz.in/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.easebuzz.in/
- group: start
  title: ''
  type: SignUp
  url: https://easebuzz.in/merchant/signup/
- group: start
  title: ''
  type: Login
  url: https://easebuzz.in/merchant/login/
- group: operate
  title: ''
  type: Support
  url: https://support.easebuzz.in/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpdesk.easebuzz.in/
- group: company
  title: ''
  type: Blog
  url: https://easebuzz.in/explainers/
- group: commercial
  title: ''
  type: Pricing
  url: https://easebuzz.in/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easebuzz.in/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easebuzz.in/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/easebuzz
- group: build
  href: https://artifacts.apis.io/easebuzz/packages/easebuzz-packages.yml
  title: ''
  type: Packages
  url: packages/easebuzz-packages.yml
- group: build
  href: https://artifacts.apis.io/easebuzz/packages/easebuzz-packages.yml
  title: ''
  type: SDKs
  url: packages/easebuzz-packages.yml
- group: auth
  href: https://artifacts.apis.io/easebuzz/authentication/easebuzz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easebuzz-authentication.yml
- group: start
  href: https://artifacts.apis.io/easebuzz/sandbox/easebuzz-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/easebuzz-sandbox.yml
- group: design
  href: https://artifacts.apis.io/easebuzz/conformance/easebuzz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easebuzz-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.easebuzz.in/docs/payment-gateway/i849ghebwytej-payment-gateway
- group: agent
  href: https://artifacts.apis.io/easebuzz/llms/easebuzz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easebuzz-llms.txt
- group: commercial
  href: https://artifacts.apis.io/easebuzz/terms/easebuzz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/easebuzz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/easebuzz/privacy/easebuzz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/easebuzz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/easebuzz/compliance/easebuzz-compliance.yml
  title: ''
  type: Attestations
  url: compliance/easebuzz-compliance.yml
- group: other
  href: https://artifacts.apis.io/easebuzz/eligibility/easebuzz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/easebuzz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/easebuzz/ai-preferences/easebuzz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/easebuzz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/easebuzz/data-license/easebuzz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/easebuzz-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: OpenAPI spec at https://docs.easebuzz.in/openapi.json returns 403, indicating authentication is required.
  evidence:
  - status: 403
    url: https://docs.easebuzz.in/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Easebuzz is an Indian payments and financial-technology platform providing Software-as-a-Service embedded with payments infrastructure for businesses across India. Its products include a payment gateway supporting 150+ payment options (cards, UPI, net banking, wallets, EMI, BNPL), payment links, and in-store POS; collections products such as EasyCollect subscriptions, InstaCollect virtual accounts, Slices payment splitting and FeesBuzz fee collection; Wire payouts over NEFT, RTGS, IMPS and UPI with vendor and tax payments; sub-merchant management for platforms and marketplaces; Easebuzz Neo connected banking APIs; and SaaS tools including SmartBilling, Teller, Forms and Webstore. Developers integrate through REST APIs authenticated with a merchant key, salt and SHA-512 request hash, backed by official SDKs and e-commerce plugins across web and mobile platforms.
image: https://ebz-static.s3.ap-south-1.amazonaws.com/easebuzz-static/easebuzz_technology_solutions.png
json_schemas:
- name: PostApiAuthLoginRequest
  property_count: 2
  slug: easebuzz-post-api-auth-login-request
- name: PostApiAuthLoginResponse
  property_count: 6
  slug: easebuzz-post-api-auth-login-response
- name: PostApiV1MerchantCaseUpdateStatusRequest
  property_count: 4
  slug: easebuzz-post-api-v1-merchant-case-update-status-request
jsonld:
- class_count: 3
  name: Easebuzz Context
  property_count: 12
  slug: easebuzz-context
layout: provider
modified: '2026-07-18'
name: Easebuzz
nav: Providers
network: true
overview: 'Easebuzz is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Payment Gateway, and Payouts.


  The Easebuzz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Easebuzz''s developer surface includes getting-started guide, documentation, API reference, signup flow, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Easebuzz Plans Pricing
  plan_count: 0
  slug: easebuzz-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Easebuzz API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: easebuzz-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 19.5
      score: 34.7
      weight: 0.15
    base: 47.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.19
  coverage:
    artifact_dirs: 33
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 30.4
    developer_ergonomics: 69.8
    discoverability: 69.6
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 50.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/easebuzz/easebuzz-2026-07-25T212713.png
security:
- kind: authentication
  name: Easebuzz Authentication
  slug: easebuzz-authentication
  summary_line: apiKey/customHash · 2 schemes
- kind: domain-security
  name: Easebuzz Domain Security
  slug: easebuzz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: easebuzz
tags:
- Company
- Fintech
- Payments
- Payment Gateway
- Payouts
- Banking
- India
- UPI
- Subscription
- SDK
website: https://easebuzz.in/
---
