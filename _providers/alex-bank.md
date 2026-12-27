---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Alex Bank Agentic Access
  operation_count: 19
  slug: alex-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public.cdr.alex.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Alex Bank Banking Account Balances API
  slug: alex-bank-banking-account-balances-api
- baseURL: https://public.cdr.alex.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Alex Bank Banking Account Direct Debits API
  slug: alex-bank-banking-account-direct-debits-api
- baseURL: https://public.cdr.alex.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Alex Bank Banking Account Scheduled Payments API
  slug: alex-bank-banking-account-scheduled-payments-api
- baseURL: https://public.cdr.alex.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Alex Bank Banking Account Transactions API
  slug: alex-bank-banking-account-transactions-api
- baseURL: https://public.cdr.alex.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Alex Bank Banking Accounts API
  slug: alex-bank-banking-accounts-api
- baseURL: https://public.cdr.alex.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Alex Bank Banking Payees API
  slug: alex-bank-banking-payees-api
- baseURL: https://public.cdr.alex.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Alex Bank Banking Products API
  slug: alex-bank-banking-products-api
arazzos:
- description: List Alex Bank's public CDR banking products, then retrieve the full detail of the first product. Runs against the public unauthenticated PRD endpoint - no credentials.
  name: Browse Alex Bank products and fetch one product's detail
  slug: alex-bank-browse-products
artifact_total: 35
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-alex-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-alex-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-alex-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-alex-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-alex-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-alex-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-alex-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/alex-bank/vendors/alex-bank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alex-bank-vendors.yml
- group: design
  href: https://artifacts.apis.io/alex-bank/rules/alex-bank-rules.yml
  title: ''
  type: Spectral
  url: rules/alex-bank-rules.yml
- group: design
  href: https://artifacts.apis.io/alex-bank/json-ld/alex-bank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alex-bank-context.jsonld
- group: design
  href: https://artifacts.apis.io/alex-bank/vocabulary/alex-bank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alex-bank-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/alex-bank/hosts/alex-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alex-bank-hosts.yml
- group: build
  href: https://artifacts.apis.io/alex-bank/integrations/alex-bank-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alex-bank-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://alexbank.statuspage.io/
- group: company
  title: ''
  type: Newsroom
  url: https://www.alex.bank/media/Alex_Corporation_Limited_CPS_511_Remuneration_Disclosure_FY_26_d52f1ed026.pdf
- group: other
  href: https://artifacts.apis.io/alex-bank/capabilities/alex-bank-capability-edges.yml
  title: Alex Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/alex-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/alex-bank/agentic-access/alex-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alex-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alex-bank/security/alex-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alex-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alex.bank/
- group: docs
  title: ''
  type: Documentation
  url: https://www.alex.bank/legal/open-banking/
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#get-products
- group: company
  title: ''
  type: Blog
  url: https://www.alex.bank/blog/
- group: operate
  title: ''
  type: Support
  url: https://consent.cdr.alex.com.au
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alex.bank/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alex.bank/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alex.bank/legal/consumer-data-right-cdr-policy/
- group: auth
  href: https://artifacts.apis.io/alex-bank/authentication/alex-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alex-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alex-bank/scopes/alex-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alex-bank-scopes.yml
- group: agent
  href: https://artifacts.apis.io/alex-bank/well-known/alex-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alex-bank-well-known.yml
- group: design
  href: https://artifacts.apis.io/alex-bank/conformance/alex-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alex-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/alex-bank/errors/alex-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alex-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alex-bank/conventions/alex-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alex-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/alex-bank/lifecycle/alex-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alex-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/alex-bank/data-model/alex-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alex-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/alex-bank/mcp/alex-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alex-bank-mcp.yml
- group: other
  href: https://artifacts.apis.io/alex-bank/overlays/alex-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alex-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/alex-bank/skills/alex-bank-lookup-products.md
  title: ''
  type: AgentSkill
  url: skills/alex-bank-lookup-products.md
- group: design
  href: https://artifacts.apis.io/alex-bank/arazzo/alex-bank-browse-products.yml
  title: Browse Alex Bank products and fetch one product's detail
  type: Arazzo
  url: arazzo/alex-bank-browse-products.yml
- group: other
  href: https://artifacts.apis.io/alex-bank/privacy/alex-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alex-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alex-bank/eligibility/alex-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alex-bank-eligibility.yml
coverage:
  checked: '2026-12-07'
  detail: OpenAPI spec endpoints on api.alex.bank returned 404 or no response, and no other contract formats were found.
  evidence:
  - status: 0
    url: https://api.alex.bank/openapi.json
  - status: 0
    url: https://api.alex.bank/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-20'
description: Alex Bank (Alex Bank Pty Ltd, ABN 13 627 244 848) is an Australian digital bank headquartered in Brisbane, founded in 2018 by former Suncorp bankers Simon Beitz and Craig Fenwick. It is a shareholder-owned, venture-backed authorised deposit-taking institution (ADI) - not a customer-owned mutual - that received its Restricted ADI licence from APRA in July 2021 and a full banking licence in December 2021, and joined the Reserve Bank of Australia's RITS as an Exchange Settlement Account holder in 2025. Alex offers consumer lending (personal, green, car and EV loans) and deposit products (term deposits and a savings account). As an active ADI, Alex is a Consumer Data Right (CDR) data holder - it publishes an unauthenticated Product Reference Data API under the DSB Consumer Data Standards, runs a CDR consent-management portal, and supports accredited-data-recipient sharing of savings, term deposit and personal loan data.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alex-bank.png
json_schemas:
- name: ResponseBankingAccountByIdV5
  property_count: 3
  slug: alex-bank-response-banking-account-by-id-v5
- name: ResponseBankingAccountListV3
  property_count: 3
  slug: alex-bank-response-banking-account-list-v3
- name: ResponseBankingAccountsBalanceById
  property_count: 3
  slug: alex-bank-response-banking-accounts-balance-by-id
- name: ResponseBankingAccountsBalanceList
  property_count: 3
  slug: alex-bank-response-banking-accounts-balance-list
- name: ResponseBankingDirectDebitAuthorisationList
  property_count: 3
  slug: alex-bank-response-banking-direct-debit-authorisation-list
- name: ResponseBankingInstalmentPlanList
  property_count: 3
  slug: alex-bank-response-banking-instalment-plan-list
- name: ResponseBankingPayeeByIdV2
  property_count: 3
  slug: alex-bank-response-banking-payee-by-id-v2
- name: ResponseBankingPayeeListV2
  property_count: 3
  slug: alex-bank-response-banking-payee-list-v2
- name: ResponseBankingProductByIdV7
  property_count: 3
  slug: alex-bank-response-banking-product-by-id-v7
- name: ResponseBankingProductListV4
  property_count: 3
  slug: alex-bank-response-banking-product-list-v4
- name: ResponseBankingScheduledPaymentsListV2
  property_count: 3
  slug: alex-bank-response-banking-scheduled-payments-list-v2
- name: ResponseBankingTransactionByIdV3
  property_count: 3
  slug: alex-bank-response-banking-transaction-by-id-v3
- name: ResponseBankingTransactionListV2
  property_count: 3
  slug: alex-bank-response-banking-transaction-list-v2
jsonld:
- class_count: 95
  name: Alex Bank Context
  property_count: 280
  slug: alex-bank-context
layout: provider
modified: '2026-07-21'
name: Alex Bank
nav: Providers
network: true
overview: 'Alex Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The Alex Bank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alex Bank''s developer surface includes documentation, API reference, engineering blog, support, authentication, and 29 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Alex Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: alex-bank-rules
scopes:
- name: Alex Bank Scopes
  scope_count: 12
  slug: alex-bank-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 20.4
      score: 35.0
      weight: 0.15
    base: 48.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.07
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.8
    contract_governance: 35.6
    contract_quality: 66.1
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/alex-bank/alex-bank-2026-07-21T114701.png
security:
- kind: authentication
  name: Alex Bank Authentication
  slug: alex-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 2 schemes
- kind: domain-security
  name: Alex Bank Domain Security
  slug: alex-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: look-up-alex-bank-banking-products
  slug: alex-bank-lookup-products
  url: https://artifacts.apis.io/alex-bank/skills/alex-bank-lookup-products.md
slug: alex-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Australia
- Digital Bank
- Product Reference Data
website: https://www.alex.bank/
---
