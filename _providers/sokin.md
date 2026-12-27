---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Sokin Agentic Access
  operation_count: 84
  slug: sokin-agentic-access
  summary_line: 84 operations · 48 acting
api_count: 4
apis:
- baseURL: https://api.uat.sokin.net
  baseurl_source: declared
  description: 'The **Beneficiaries** category includes APIs that help corporate users manage both internal and external beneficiaries. These APIs allow you to: - Add new beneficiaries by submitting required details '
  name: Sokin Beneficiaries API
  slug: sokin-beneficiaries-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Beneficiaries/v2025-12-01 API from Sokin, for beneficiaries/v2025-12-01.
  name: Sokin Beneficiaries/v2025 12 01 API
  slug: sokin-beneficiaries-v2025-12-01-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Boost/2026-07-01/Boost Deposit Requests API from Sokin, for boost/2026-07-01/boost deposit requests.
  name: Sokin Boost/2026-07-01/Boost Deposit Requests API
  slug: sokin-boost-2026-07-01-boost-deposit-requests-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Boost/2026-07-01/Boost Maturities API from Sokin, for boost/2026-07-01/boost maturities.
  name: Sokin Boost/2026-07-01/Boost Maturities API
  slug: sokin-boost-2026-07-01-boost-maturities-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Boost/2026-07-01/Boost Products API from Sokin, for boost/2026-07-01/boost products.
  name: Sokin Boost/2026-07-01/Boost Products API
  slug: sokin-boost-2026-07-01-boost-products-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Boost/2026-07-01/Sokin Boost Accounts API from Sokin, for boost/2026-07-01/sokin boost accounts.
  name: Sokin Boost/2026-07-01/Sokin Boost Accounts API
  slug: sokin-boost-2026-07-01-sokin-boost-accounts-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Corporate Currency Accounts/v2025-12-01 API from Sokin, for corporate currency accounts/v2025-12-01.
  name: Sokin Corporate Currency Accounts/v2025-12-01 API
  slug: sokin-corporate-currency-accounts-v2025-12-01-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Corporates/v2025-12-01 API from Sokin, for corporates/v2025-12-01.
  name: Sokin Corporates/v2025 12 01 API
  slug: sokin-corporates-v2025-12-01-api
- baseURL: https://api.uat.sokin.net
  baseurl_source: declared
  description: The **Currency Exchange API** enables users to view real-time FX rates between supported currencies and to perform currency conversions as part of their daily operations.
  name: Sokin Currency Exchange API
  slug: sokin-currency-exchange-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Foreign Exchange/v2025-12-01 API from Sokin, for foreign exchange/v2025-12-01.
  name: Sokin Foreign Exchange/v2025-12-01 API
  slug: sokin-foreign-exchange-v2025-12-01-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Foreign Exchange/v2026-08-01 API from Sokin, for foreign exchange/v2026-08-01.
  name: Sokin Foreign Exchange/v2026-08-01 API
  slug: sokin-foreign-exchange-v2026-08-01-api
- baseURL: https://api.uat.sokin.net
  baseurl_source: declared
  description: 'The **General Enquiry API**, a part of the Core Platform, allows corporate users to retrieve wallet balances and account details across multiple currencies. By providing the required input, customers '
  name: Sokin General Enquiry API
  slug: sokin-general-enquiry-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Instruction Requests/v2025-12-01 API from Sokin, for instruction requests/v2025-12-01.
  name: Sokin Instruction Requests/v2025-12-01 API
  slug: sokin-instruction-requests-v2025-12-01-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Instructions/v2025-12-01 API from Sokin, for instructions/v2025-12-01.
  name: Sokin Instructions/v2025 12 01 API
  slug: sokin-instructions-v2025-12-01-api
- baseURL: https://api.uat.sokin.net
  baseurl_source: declared
  description: The no_encryption API from Sokin, for no_encryption.
  name: Sokin No Encryption API
  slug: sokin-no-encryption-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Oauth API from Sokin, for oauth.
  name: Sokin OAuth API
  slug: sokin-oauth-api
- baseURL: https://api.uat.sokin.net
  baseurl_source: declared
  description: This section covers all the APIs involved in the onboarding of a new corporate entity to Sokin. These APIs support the full onboarding process, from registering the company to uploading the required d
  name: Sokin Onboarding and Account Creation API
  slug: sokin-onboarding-and-account-creation-api
- baseURL: https://api.uat.sokin.net
  baseurl_source: declared
  description: 'This section includes two APIs: **External Payment (Same and Cross Currency)** and **Sokin to Sokin Payment (Same currency)**. These APIs enable customers to process both internal (within Sokin) and e'
  name: Sokin Payments API
  slug: sokin-payments-api
- baseURL: https://api.uat.sokin.net
  baseurl_source: declared
  description: The Payments/Orders API from Sokin, for payments/orders.
  name: Sokin Payments/Orders API
  slug: sokin-payments-orders-api
- baseURL: https://api.uat.sokin.net
  baseurl_source: declared
  description: The Recon API from Sokin, for recon.
  name: Sokin Recon API
  slug: sokin-recon-api
- baseURL: https://api.uat.sokin.net
  baseurl_source: declared
  description: The Sokin Pay API from Sokin, for sokin pay.
  name: Sokin Sokin Pay API
  slug: sokin-sokin-pay-api
- baseURL: https://api.uat.sokin.net
  baseurl_source: declared
  description: The **Transaction Enquiry APIs** support key financial operations such as pre-transaction checks and transaction history retrieval. They help clients maintain visibility, ensure accuracy, and manage t
  name: Sokin Transaction Enquiry API
  slug: sokin-transaction-enquiry-api
- baseURL: https://api.sokin.com
  baseurl_source: declared
  description: The Webhooks/v2025-12-01 API from Sokin, for webhooks/v2025-12-01.
  name: Sokin Webhooks/v2025 12 01 API
  slug: sokin-webhooks-v2025-12-01-api
artifact_total: 50
asyncapis:
- description: ''
  name: Sokin Webhooks
  slug: sokin-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/sokin/agentic-access/sokin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sokin-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sokin/plans/sokin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sokin-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sokin/rules/sokin-rules.yml
  title: ''
  type: Spectral
  url: rules/sokin-rules.yml
- group: design
  href: https://artifacts.apis.io/sokin/json-ld/sokin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sokin-context.jsonld
- group: design
  href: https://artifacts.apis.io/sokin/vocabulary/sokin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sokin-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sokin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sokin/asyncapi/sokin-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sokin-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sokin/data-model/sokin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sokin-data-model.yml
- group: design
  href: https://artifacts.apis.io/sokin/conventions/sokin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sokin-conventions.yml
- group: design
  href: https://artifacts.apis.io/sokin/conventions/sokin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sokin-conventions.yml
- group: start
  href: https://artifacts.apis.io/sokin/sandbox/sokin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sokin-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sokin/authentication/sokin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sokin-authentication.yml
- group: design
  href: https://artifacts.apis.io/sokin/lifecycle/sokin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sokin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sokin/errors/sokin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sokin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sokin/conformance/sokin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sokin-conformance.yml
- group: other
  href: https://artifacts.apis.io/sokin/overlays/sokin-embedded-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sokin-embedded-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sokin/llms/sokin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sokin-llms.txt
- group: build
  href: https://artifacts.apis.io/sokin/mcp/sokin-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sokin-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sokin/mcp/sokin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sokin-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sokin/well-known/sokin-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sokin-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/sokin/well-known/sokin-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sokin-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sokin/well-known/sokin-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sokin-portal-security.txt
- group: auth
  href: https://artifacts.apis.io/sokin/well-known/sokin-onboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sokin-onboard-security.txt
- group: auth
  href: https://artifacts.apis.io/sokin/well-known/sokin-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sokin-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/sokin/well-known/sokin-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sokin-api-security.txt
- group: auth
  href: https://artifacts.apis.io/sokin/well-known/sokin-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sokin-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/sokin/well-known/sokin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sokin-well-known.yml
- group: other
  href: https://artifacts.apis.io/sokin/hosts/sokin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sokin-hosts.yml
- group: build
  href: https://artifacts.apis.io/sokin/integrations/sokin-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sokin-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sokin/vendors/sokin-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sokin-vendors.yml
- group: build
  href: https://artifacts.apis.io/sokin/packages/sokin-packages.yml
  title: ''
  type: SDKs
  url: packages/sokin-packages.yml
- group: build
  href: https://artifacts.apis.io/sokin/packages/sokin-packages.yml
  title: ''
  type: Packages
  url: packages/sokin-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sokin.com/corporate_onboarding
- group: company
  title: ''
  type: Website
  url: https://sokin.com
- group: auth
  href: https://artifacts.apis.io/sokin/security/sokin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sokin-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sokin.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sokin.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.sokin.com/
- group: operate
  title: ''
  type: Support
  url: https://support.sokin.com/
- group: company
  title: ''
  type: Blog
  url: https://sokin.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://sokin.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://sokin.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://onboard.sokin.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://portal.sokin.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sokin.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sokin.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sokin.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sokin.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sokin/
created: '2026-12-22'
description: Sokin is a London-headquartered global business payments platform (legal entity Plata Capital Ltd) offering multi-currency accounts, international payments and payouts, foreign exchange and treasury tools for businesses scaling internationally. It exposes a payments API and the Sokin Embedded API so platforms can automate FX, collections and cross-border payments, alongside a web client portal, onboarding app, support centre, trust center and public status page.
image: https://cdn.prod.website-files.com/674de7cdc1bb866d62d8f683/67b482d87c314f1eb9fefe49_OG%20image%201.png
json_schemas:
- name: AddAssociate
  property_count: 23
  slug: sokin-add-associate
- name: AddCorporateAssociate
  property_count: 15
  slug: sokin-add-corporate-associate
- name: AddIndividualAssociateRequest
  property_count: 23
  slug: sokin-add-individual-associate-request
- name: AddParentEntityRequest
  property_count: 15
  slug: sokin-add-parent-entity-request
- name: CreateBeneficiaryRequest
  property_count: 16
  slug: sokin-create-beneficiary-request
- name: CreateCorporateRequest
  property_count: 53
  slug: sokin-create-corporate-request
- name: CreateExternalBeneficiary
  property_count: 28
  slug: sokin-create-external-beneficiary
- name: CreateFxPaymentInstructionRequest
  property_count: 7
  slug: sokin-create-fx-payment-instruction-request
- name: CreateOrder
  property_count: 18
  slug: sokin-create-order
- name: CreatePaymentInstructionRequest
  property_count: 8
  slug: sokin-create-payment-instruction-request
- name: RtCreateCorporate
  property_count: 55
  slug: sokin-rt-create-corporate
- name: TransferRequest
  property_count: 11
  slug: sokin-transfer-request
jsonld:
- class_count: 120
  name: Sokin Context
  property_count: 365
  slug: sokin-context
layout: provider
mcp_servers:
- description: Sokin hosts a remote MCP server over Streamable HTTP that serves live data from real corporate accounts; some tools move real money (payments, FX settlement) behind human-in-the-loop review cards or e
  name: Sokin MCP Server
  slug: sokin-mcp-server
modified: '2026-12-24'
name: Sokin
nav: Providers
network: true
overview: 'Sokin publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Beneficiaries API, Beneficiaries/v2025 12 01 API, Boost/2026-07-01/Boost Deposit Requests API, and 20 more. Tagged areas include Company, Payments, Cross-Border Payments, Foreign Exchange, and Fintech.


  The Sokin catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sokin''s developer surface includes sandbox, authentication, getting-started guide, documentation, API reference, support, engineering blog, and 42 more developer resources.'
plans:
- name: Sokin Plans Pricing
  plan_count: 14
  slug: sokin-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Sokin Rate Limits
  slug: sokin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Sokin API Rules
  rule_count: 52
  severity_counts:
    error: 36
    hint: 0
    info: 5
    warn: 11
  slug: sokin-rules
score:
  band: exemplar
  composite: 66.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 19.5
      score: 28.5
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 63.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.84
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 72.1
    developer_ergonomics: 71.5
    discoverability: 91.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 43.5
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Sokin Authentication
  slug: sokin-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sokin Domain Security
  slug: sokin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: sokin-export-corporate-currency-ledgers
  slug: sokin-export-corporate-currency-ledgers
  url: https://artifacts.apis.io/sokin/skills/sokin-export-corporate-currency-ledgers.md
- name: sokin-fx-conversion
  slug: sokin-fx-conversion
  url: https://artifacts.apis.io/sokin/skills/sokin-fx-conversion.md
- name: sokin-manage-webhooks
  slug: sokin-manage-webhooks
  url: https://artifacts.apis.io/sokin/skills/sokin-manage-webhooks.md
- name: sokin-onboard-corporate
  slug: sokin-onboard-corporate
  url: https://artifacts.apis.io/sokin/skills/sokin-onboard-corporate.md
- name: sokin-onboarding-and-account-creation
  slug: sokin-onboarding-and-account-creation
  url: https://artifacts.apis.io/sokin/skills/sokin-onboarding-and-account-creation.md
- name: sokin-pay-beneficiary
  slug: sokin-pay-beneficiary
  url: https://artifacts.apis.io/sokin/skills/sokin-pay-beneficiary.md
slug: sokin
tags:
- Company
- Payments
- Cross-Border Payments
- Foreign Exchange
- Fintech
- Treasury
- Multi-Currency Accounts
- Embedded Finance
website: https://sokin.com
---
