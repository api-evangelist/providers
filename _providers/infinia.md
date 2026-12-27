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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Infinia Agentic Access
  operation_count: 47
  slug: infinia-agentic-access
  summary_line: 47 operations · 18 acting
api_count: 11
apis:
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/accounts
  baseurl_source: declared
  description: Manage virtual accounts and movements
  name: Accounts API
  slug: accounts-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/accounts
  baseurl_source: declared
  description: The Account Owners API from Infinia, for account owners.
  name: Infinia Account Owners API
  slug: infinia-account-owners-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/audits
  baseurl_source: declared
  description: The Audits API from Infinia, for audits.
  name: Infinia Audits API
  slug: infinia-audits-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/bank-account-validation
  baseurl_source: declared
  description: The Bank Account Validation API from Infinia, for bank account validation.
  name: Infinia Bank Account Validation API
  slug: infinia-bank-account-validation-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/cases
  baseurl_source: declared
  description: The Cases API from Infinia, for cases.
  name: Infinia Cases API
  slug: infinia-cases-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/claims
  baseurl_source: declared
  description: The Claims API from Infinia, for claims.
  name: Infinia Claims API
  slug: infinia-claims-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/accounts
  baseurl_source: declared
  description: The Internal Transfer & FX API from Infinia, for internal transfer & fx.
  name: Infinia Internal Transfer & FX API
  slug: infinia-internal-transfer-fx-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/onboarding
  baseurl_source: declared
  description: The Onboarding API from Infinia, for onboarding.
  name: Infinia Onboarding API
  slug: infinia-onboarding-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/payments
  baseurl_source: declared
  description: The Payins API from Infinia, for payins.
  name: Infinia Payins API
  slug: infinia-payins-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v2/payouts
  baseurl_source: declared
  description: The Payouts API from Infinia, for payouts.
  name: Infinia Payouts API
  slug: infinia-payouts-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/troubleshooting
  baseurl_source: declared
  description: The Troubleshooting API from Infinia, for troubleshooting.
  name: Infinia Troubleshooting API
  slug: infinia-troubleshooting-api
- baseURL: https://app2test.infiniaweb.com/infinia_api/v1/accounts
  baseurl_source: declared
  description: The Webhooks API from Infinia, for webhooks.
  name: Infinia Webhooks API
  slug: infinia-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Infinia Webhooks
  slug: infinia-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/infinia/agentic-access/infinia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infinia-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/infinia/rules/infinia-rules.yml
  title: ''
  type: Spectral
  url: rules/infinia-rules.yml
- group: design
  href: https://artifacts.apis.io/infinia/json-ld/infinia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infinia-context.jsonld
- group: design
  href: https://artifacts.apis.io/infinia/vocabulary/infinia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infinia-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/infinia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infinia/asyncapi/infinia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/infinia-webhooks.yml
- group: design
  href: https://artifacts.apis.io/infinia/data-model/infinia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infinia-data-model.yml
- group: design
  href: https://artifacts.apis.io/infinia/conventions/infinia-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/infinia-conventions.yml
- group: design
  href: https://artifacts.apis.io/infinia/conventions/infinia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infinia-conventions.yml
- group: start
  href: https://artifacts.apis.io/infinia/sandbox/infinia-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/infinia-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/infinia/authentication/infinia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infinia-authentication.yml
- group: design
  href: https://artifacts.apis.io/infinia/errors/infinia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infinia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infinia/conformance/infinia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infinia/llms/infinia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinia-llms.txt
- group: agent
  href: https://artifacts.apis.io/infinia/well-known/infinia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infinia-well-known.yml
- group: other
  href: https://artifacts.apis.io/infinia/hosts/infinia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infinia-hosts.yml
- group: other
  href: https://artifacts.apis.io/infinia/vendors/infinia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infinia-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infinia.xyz:443/legal/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infinia.xyz:443/legal/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.infiniaweb.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.infiniaweb.com/docs/onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infiniaweb.com/
- group: auth
  href: https://artifacts.apis.io/infinia/security/infinia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infinia.xyz/
created: '2026-12-17'
description: Infinia provides a unified API that connects traditional clearing rails with digital ledger technology to enable real‑time cross‑border payouts, collections and multi‑currency virtual accounts. It offers virtual account issuance, disbursement (payouts), pay‑in collection, open issuance and stablecoin support for fintechs, neobanks, marketplaces and digital wallets operating in emerging markets. The platform handles local KYC/KYB, regulatory compliance and on‑off‑chain FX netting on behalf of enterprises.
image: https://infinia.xyz/assets/images/avatar.jpg
json_schemas:
- name: AccountOwnerRequest
  property_count: 7
  slug: infinia-account-owner-request
- name: InternalTransferRequest
  property_count: 7
  slug: infinia-internal-transfer-request
- name: PostFxQuoteRequest
  property_count: 7
  slug: infinia-post-fx-quote-request
- name: RefundMovementRequest
  property_count: 4
  slug: infinia-refund-movement-request
- name: RequestCreateAccount
  property_count: 8
  slug: infinia-request-create-account
- name: RequestUpdateAccount
  property_count: 5
  slug: infinia-request-update-account
jsonld:
- class_count: 120
  name: Infinia Context
  property_count: 193
  slug: infinia-context
layout: provider
modified: '2026-12-17'
name: Infinia
nav: Providers
network: true
overview: 'Infinia publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, Account Owners API, Audits API, and 9 more. Tagged areas include Payments, Banking as a Service, Virtual Accounts, Cross-Border Payments, and Fintech Infrastructure.


  The Infinia catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Infinia''s developer surface includes sandbox, authentication, getting-started guide, documentation, and 20 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Infinia API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 6
  slug: infinia-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 19.5
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.95
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 50.6
    discoverability: 78.6
    operational_transparency: 7.1
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Infinia Authentication
  slug: infinia-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Infinia Domain Security
  slug: infinia-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 3
skills:
- name: infinia-internal-transfer-fx
  slug: infinia-internal-transfer-fx
  url: https://artifacts.apis.io/infinia/skills/infinia-internal-transfer-fx.md
- name: infinia-onboarding-create-company-enable-product
  slug: infinia-onboarding-create-company-enable-product
  url: https://artifacts.apis.io/infinia/skills/infinia-onboarding-create-company-enable-product.md
- name: infinia-payouts-create-and-retrieve
  slug: infinia-payouts-create-and-retrieve
  url: https://artifacts.apis.io/infinia/skills/infinia-payouts-create-and-retrieve.md
slug: infinia
tags:
- Payments
- Banking as a Service
- Virtual Accounts
- Cross-Border Payments
- Fintech Infrastructure
- Stablecoins
- Real-Time Payments
website: https://www.infinia.xyz/
---
