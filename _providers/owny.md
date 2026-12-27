---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.external.owny.com/v1
  baseurl_source: declared
  description: The OWNY External API is a REST/JSON API for banks and financial institutions using OWNY for USD clearing. It provides OAuth-style bearer-token authorization, account and balance access, client and be
  name: OWNY External API
  slug: owny-external-api
- description: 'OWNY ISO 20022 Messaging lets banks send and receive payment messages natively in ISO 20022: pacs.008 customer credit transfers, pacs.009 financial institution credit transfers, pacs.002 payment statu'
  name: OWNY ISO 20022 Messaging
  slug: owny-iso-20022-messaging
artifact_total: 21
asyncapis:
- description: ''
  name: Owny Webhooks
  slug: owny-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/owny/rate-limits/owny-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/owny-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/owny/rules/owny-rules.yml
  title: ''
  type: Spectral
  url: rules/owny-rules.yml
- group: design
  href: https://artifacts.apis.io/owny/json-ld/owny-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/owny-context.jsonld
- group: design
  href: https://artifacts.apis.io/owny/vocabulary/owny-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/owny-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/owny/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/owny/asyncapi/owny-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/owny-webhooks.yml
- group: design
  href: https://artifacts.apis.io/owny/data-model/owny-data-model.yml
  title: ''
  type: DataModel
  url: data-model/owny-data-model.yml
- group: design
  href: https://artifacts.apis.io/owny/conventions/owny-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/owny-conventions.yml
- group: design
  href: https://artifacts.apis.io/owny/conventions/owny-conventions.yml
  title: ''
  type: Conventions
  url: conventions/owny-conventions.yml
- group: start
  href: https://artifacts.apis.io/owny/sandbox/owny-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/owny-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/owny/authentication/owny-authentication.yml
  title: ''
  type: Authentication
  url: authentication/owny-authentication.yml
- group: auth
  href: https://artifacts.apis.io/owny/scopes/owny-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/owny-scopes.yml
- group: operate
  href: https://artifacts.apis.io/owny/lifecycle/owny-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/owny-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/owny/lifecycle/owny-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/owny-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/owny/errors/owny-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/owny-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/owny/errors/owny-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/owny-error-codes.yml
- group: design
  href: https://artifacts.apis.io/owny/conformance/owny-conformance.yml
  title: ''
  type: Conformance
  url: conformance/owny-conformance.yml
- group: other
  href: https://artifacts.apis.io/owny/hosts/owny-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/owny-hosts.yml
- group: other
  href: https://artifacts.apis.io/owny/vendors/owny-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/owny-vendors.yml
- group: auth
  href: https://artifacts.apis.io/owny/security/owny-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owny-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.owny.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.owny.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.owny.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.owny.com/get-started/quickstart/
- group: start
  title: ''
  type: Login
  url: https://global.owny.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.owny.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.owny.com/legal/privacy.html
- group: operate
  title: ''
  type: Contact
  url: https://www.owny.com/contact.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.owny.com/legal/privacy.html
created: '2026-12-23'
description: OWNY provides USD clearing for banks in emerging markets that lack a direct USD correspondent, connecting them to large U.S. banks for USD clearing, multi-currency accounts and foreign exchange. Payments are screened at the sending bank and independently by OWNY before release, and are sent via Fedwire, CHIPS and SWIFT. Owny Inc. is a FinCEN-registered MSB based in Miami, Florida; it is not a bank, and banking and clearing services are provided through licensed U.S.-based partner banks. Integrators use the OWNY External API, a REST/JSON API for accounts, balances, clients, beneficiaries, USD/EUR wire payments, transactions, screening cases, compliance requests and webhooks, or native ISO 20022 messaging (pacs.008, pacs.009, pacs.002, camt.054).
json_schemas:
- name: GetV1BeneficiariesIdResponse
  property_count: 13
  slug: owny-get-v1-beneficiaries-id-response
- name: GetV1BeneficiariesResponse
  property_count: 13
  slug: owny-get-v1-beneficiaries-response
- name: GetV1TransactionsIdResponse
  property_count: 15
  slug: owny-get-v1-transactions-id-response
- name: PatchV1BeneficiariesIdResponse
  property_count: 13
  slug: owny-patch-v1-beneficiaries-id-response
- name: PostV1PaymentsWiresIdConfirmResponse
  property_count: 16
  slug: owny-post-v1-payments-wires-id-confirm-response
- name: PostV1ScreeningCasesCodeRfiRequestsRequest
  property_count: 5
  slug: owny-post-v1-screening-cases-code-rfi-requests-request
jsonld:
- class_count: 46
  name: Owny Context
  property_count: 81
  slug: owny-context
layout: provider
modified: '2026-12-23'
name: OWNY
nav: Providers
network: true
overview: 'OWNY is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including External API, and 1 more. Tagged areas include Company, Banking, Payments, Cross-Border Payments, and USD Clearing.


  The OWNY catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OWNY''s developer surface includes sandbox, authentication, documentation, getting-started guide, and 25 more developer resources.'
plans:
- name: OWNY Plans Pricing
  plan_count: 0
  slug: owny-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: OWNY Rate Limits
  slug: owny-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: OWNY API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: owny-rules
scopes:
- name: OWNY Scopes
  scope_count: 14
  slug: owny-scopes
  summary_line: 14 scopes
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    base: 39.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.54
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 57.6
    discoverability: 62.5
    operational_transparency: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OWNY Authentication
  slug: owny-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OWNY Domain Security
  slug: owny-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: owny-auth-token-management
  slug: owny-auth-token-management
  url: https://artifacts.apis.io/owny/skills/owny-auth-token-management.md
- name: owny-client-lifecycle
  slug: owny-client-lifecycle
  url: https://artifacts.apis.io/owny/skills/owny-client-lifecycle.md
- name: owny-create-and-test-webhook
  slug: owny-create-and-test-webhook
  url: https://artifacts.apis.io/owny/skills/owny-create-and-test-webhook.md
- name: owny-create-beneficiary
  slug: owny-create-beneficiary
  url: https://artifacts.apis.io/owny/skills/owny-create-beneficiary.md
- name: owny-payments-create-and-confirm-wire
  slug: owny-payments-create-and-confirm-wire
  url: https://artifacts.apis.io/owny/skills/owny-payments-create-and-confirm-wire.md
slug: owny
tags:
- Company
- Banking
- Payments
- Cross-Border Payments
- USD Clearing
- Wire Transfers
- ISO 20022
- Foreign Exchange
- Compliance
- Fintech
website: https://www.owny.com
---
