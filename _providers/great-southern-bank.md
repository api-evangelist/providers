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
    openapi_examples: partial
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
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Great Southern Bank Agentic Access
  operation_count: 19
  slug: great-southern-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://api.open-banking.greatsouthernbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Great Southern Bank Banking Account Balances API
  slug: great-southern-bank-banking-account-balances-api
- baseURL: https://api.open-banking.greatsouthernbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Great Southern Bank Banking Account Direct Debits API
  slug: great-southern-bank-banking-account-direct-debits-api
- baseURL: https://api.open-banking.greatsouthernbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Great Southern Bank Banking Account Scheduled Payments API
  slug: great-southern-bank-banking-account-scheduled-payments-api
- baseURL: https://api.open-banking.greatsouthernbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Great Southern Bank Banking Account Transactions API
  slug: great-southern-bank-banking-account-transactions-api
- baseURL: https://api.open-banking.greatsouthernbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Great Southern Bank Banking Accounts API
  slug: great-southern-bank-banking-accounts-api
- baseURL: https://api.open-banking.greatsouthernbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Great Southern Bank Banking Payees API
  slug: great-southern-bank-banking-payees-api
- baseURL: https://api.open-banking.greatsouthernbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Great Southern Bank Banking Products API
  slug: great-southern-bank-banking-products-api
artifact_total: 34
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-great-southern-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-great-southern-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-great-southern-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-great-southern-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-great-southern-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-great-southern-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-great-southern-bank-banking-products-api
common:
- group: agent
  href: https://artifacts.apis.io/great-southern-bank/agentic-access/great-southern-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/great-southern-bank-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/great-southern-bank/rules/great-southern-bank-rules.yml
  title: ''
  type: Spectral
  url: rules/great-southern-bank-rules.yml
- group: design
  href: https://artifacts.apis.io/great-southern-bank/json-ld/great-southern-bank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/great-southern-bank-context.jsonld
- group: design
  href: https://artifacts.apis.io/great-southern-bank/vocabulary/great-southern-bank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/great-southern-bank-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/great-southern-bank/hosts/great-southern-bank-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/great-southern-bank-hosts.yml
- group: build
  href: https://artifacts.apis.io/great-southern-bank/integrations/great-southern-bank-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/great-southern-bank-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/great-southern-bank/vendors/great-southern-bank-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/great-southern-bank-vendors.yml
- group: other
  title: ''
  type: x-coverage
  url: https://www.greatsouthernbank.com.au/open-banking
- group: other
  href: https://artifacts.apis.io/great-southern-bank/capabilities/great-southern-bank-capability-edges.yml
  title: Great Southern Bank Business Capability Map
  type: X-CapabilityMap
  url: capabilities/great-southern-bank-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.greatsouthernbank.com.au
- group: auth
  href: https://artifacts.apis.io/great-southern-bank/security/great-southern-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/great-southern-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/great-southern-bank/authentication/great-southern-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/great-southern-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/great-southern-bank/scopes/great-southern-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/great-southern-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/great-southern-bank/conventions/great-southern-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/great-southern-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/great-southern-bank/errors/great-southern-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/great-southern-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/great-southern-bank/lifecycle/great-southern-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/great-southern-bank-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/great-southern-bank/lifecycle/great-southern-bank-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/great-southern-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/great-southern-bank/conformance/great-southern-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/great-southern-bank-conformance.yml
- group: auth
  href: https://artifacts.apis.io/great-southern-bank/conformance/great-southern-bank-conformance.yml
  title: ''
  type: Compliance
  url: conformance/great-southern-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/great-southern-bank/data-model/great-southern-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/great-southern-bank-data-model.yml
- group: other
  href: https://artifacts.apis.io/great-southern-bank/overlays/great-southern-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/great-southern-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/great-southern-bank/well-known/great-southern-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/great-southern-bank-well-known.yml
- group: other
  href: https://artifacts.apis.io/great-southern-bank/well-known/great-southern-bank-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/great-southern-bank-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/great-southern-bank/mcp/great-southern-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/great-southern-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/great-southern-bank/skills/great-southern-bank-lookup-products.md
  title: ''
  type: AgentSkill
  url: skills/great-southern-bank-lookup-products.md
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#consumer-data-standards-banking-apis
- group: start
  title: ''
  type: Portal
  url: https://www.greatsouthernbank.com.au/open-banking
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.greatsouthernbank.com.au/open-banking
- group: company
  title: ''
  type: Website
  url: https://www.greatsouthernbank.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.greatsouthernbank.com.au/consumer-data-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/great-southern-bank
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greatsouthernbank.com.au/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greatsouthernbank.com.au/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.greatsouthernbank.com.au/help-and-contact/support
- group: company
  title: ''
  type: Blog
  url: https://www.greatsouthernbank.com.au/about/news
- group: other
  href: https://artifacts.apis.io/great-southern-bank/privacy/great-southern-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/great-southern-bank-privacy-policy.yml
created: '2026-07-20'
description: Great Southern Bank is one of Australia's largest customer-owned (mutual) banks, operating as a business name of Credit Union Australia Ltd (ABN 44 087 650 959, AFSL and Australian Credit Licence 238317). Formerly known as Credit Union Australia (CUA) before rebranding to Great Southern Bank in 2021, it is owned by its customers rather than shareholders and serves retail and small-business members with transaction accounts, savings, term deposits, home loans, credit cards, and insurance. As an Australian authorised deposit-taking institution (ADI) it participates in the Consumer Data Right (CDR / Open Banking) as a data holder, exposing public, unauthenticated Product Reference Data (PRD) APIs for both its retail and Business+ brands that conform to the Data Standards Body (DSB) Consumer Data Standards (CDS). Authenticated consumer data sharing is available only to accredited data recipients (ADRs) via the CDR ecosystem; the bank does not operate a self-serve public developer
  portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/great-southern-bank.png
json_schemas:
- name: ResponseBankingAccountByIdV5
  property_count: 3
  slug: great-southern-bank-response-banking-account-by-id-v5
- name: ResponseBankingAccountListV3
  property_count: 3
  slug: great-southern-bank-response-banking-account-list-v3
- name: ResponseBankingAccountsBalanceById
  property_count: 3
  slug: great-southern-bank-response-banking-accounts-balance-by-id
- name: ResponseBankingAccountsBalanceList
  property_count: 3
  slug: great-southern-bank-response-banking-accounts-balance-list
- name: ResponseBankingDirectDebitAuthorisationList
  property_count: 3
  slug: great-southern-bank-response-banking-direct-debit-authorisation-list
- name: ResponseBankingInstalmentPlanList
  property_count: 3
  slug: great-southern-bank-response-banking-instalment-plan-list
- name: ResponseBankingPayeeByIdV2
  property_count: 3
  slug: great-southern-bank-response-banking-payee-by-id-v2
- name: ResponseBankingPayeeListV2
  property_count: 3
  slug: great-southern-bank-response-banking-payee-list-v2
- name: ResponseBankingProductByIdV7
  property_count: 3
  slug: great-southern-bank-response-banking-product-by-id-v7
- name: ResponseBankingProductListV4
  property_count: 3
  slug: great-southern-bank-response-banking-product-list-v4
- name: ResponseBankingScheduledPaymentsListV2
  property_count: 3
  slug: great-southern-bank-response-banking-scheduled-payments-list-v2
- name: ResponseBankingTransactionByIdV3
  property_count: 3
  slug: great-southern-bank-response-banking-transaction-by-id-v3
- name: ResponseBankingTransactionListV2
  property_count: 3
  slug: great-southern-bank-response-banking-transaction-list-v2
jsonld:
- class_count: 95
  name: Great Southern Bank Context
  property_count: 280
  slug: great-southern-bank-context
layout: provider
modified: '2026-07-22'
name: Great Southern Bank
nav: Providers
network: true
overview: 'Great Southern Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Great Southern Bank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Great Southern Bank''s developer surface includes authentication, API reference, developer portal, documentation, support, engineering blog, and 30 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Great Southern Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: great-southern-bank-rules
scopes:
- name: Great Southern Bank Scopes
  scope_count: 13
  slug: great-southern-bank-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 20.4
      score: 32.8
      weight: 0.15
    base: 49.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.93
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.1
  facets:
    access_clarity: 56.5
    contract_governance: 35.6
    contract_quality: 64.3
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/great-southern-bank/great-southern-bank-2026-07-21T114729.png
security:
- kind: authentication
  name: Great Southern Bank Authentication
  slug: great-southern-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Great Southern Bank Domain Security
  slug: great-southern-bank-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: look-up-great-southern-bank-products
  slug: great-southern-bank-lookup-products
  url: https://artifacts.apis.io/great-southern-bank/skills/great-southern-bank-lookup-products.md
slug: great-southern-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Customer Owned
- Product Reference Data
website: https://www.greatsouthernbank.com.au
---
