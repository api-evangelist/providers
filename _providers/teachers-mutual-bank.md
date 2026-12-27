---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Teachers Mutual Bank Agentic Access
  operation_count: 19
  slug: teachers-mutual-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://ob.tmbl.com.au/tmbank/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Teachers Mutual Bank Banking Account Balances API
  slug: teachers-mutual-bank-banking-account-balances-api
- baseURL: https://ob.tmbl.com.au/tmbank/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Teachers Mutual Bank Banking Account Direct Debits API
  slug: teachers-mutual-bank-banking-account-direct-debits-api
- baseURL: https://ob.tmbl.com.au/tmbank/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Teachers Mutual Bank Banking Account Scheduled Payments API
  slug: teachers-mutual-bank-banking-account-scheduled-payments-api
- baseURL: https://ob.tmbl.com.au/tmbank/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Teachers Mutual Bank Banking Account Transactions API
  slug: teachers-mutual-bank-banking-account-transactions-api
- baseURL: https://ob.tmbl.com.au/tmbank/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Teachers Mutual Bank Banking Accounts API
  slug: teachers-mutual-bank-banking-accounts-api
- baseURL: https://ob.tmbl.com.au/tmbank/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Teachers Mutual Bank Banking Payees API
  slug: teachers-mutual-bank-banking-payees-api
- baseURL: https://ob.tmbl.com.au/tmbank/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Teachers Mutual Bank Banking Products API
  slug: teachers-mutual-bank-banking-products-api
artifact_total: 35
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-teachers-mutual-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-teachers-mutual-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-teachers-mutual-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-teachers-mutual-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-teachers-mutual-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-teachers-mutual-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-teachers-mutual-bank-banking-products-api
common:
- group: agent
  href: https://artifacts.apis.io/teachers-mutual-bank/agentic-access/teachers-mutual-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teachers-mutual-bank-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/teachers-mutual-bank/rules/teachers-mutual-bank-rules.yml
  title: ''
  type: Spectral
  url: rules/teachers-mutual-bank-rules.yml
- group: design
  href: https://artifacts.apis.io/teachers-mutual-bank/json-ld/teachers-mutual-bank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teachers-mutual-bank-context.jsonld
- group: design
  href: https://artifacts.apis.io/teachers-mutual-bank/vocabulary/teachers-mutual-bank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teachers-mutual-bank-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/teachers-mutual-bank/hosts/teachers-mutual-bank-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teachers-mutual-bank-hosts.yml
- group: build
  href: https://artifacts.apis.io/teachers-mutual-bank/integrations/teachers-mutual-bank-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/teachers-mutual-bank-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/teachers-mutual-bank/vendors/teachers-mutual-bank-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teachers-mutual-bank-vendors.yml
- group: other
  href: https://artifacts.apis.io/teachers-mutual-bank/capabilities/teachers-mutual-bank-capability-edges.yml
  title: Teachers Mutual Bank Business Capability Map
  type: X-CapabilityMap
  url: capabilities/teachers-mutual-bank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/teachers-mutual-bank/security/teachers-mutual-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teachers-mutual-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/teachers-mutual-bank/authentication/teachers-mutual-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teachers-mutual-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/teachers-mutual-bank/conventions/teachers-mutual-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teachers-mutual-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/teachers-mutual-bank/errors/teachers-mutual-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teachers-mutual-bank-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/teachers-mutual-bank/rate-limits/teachers-mutual-bank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teachers-mutual-bank-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/teachers-mutual-bank/lifecycle/teachers-mutual-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/teachers-mutual-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/teachers-mutual-bank/conformance/teachers-mutual-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teachers-mutual-bank-conformance.yml
- group: auth
  href: https://artifacts.apis.io/teachers-mutual-bank/scopes/teachers-mutual-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/teachers-mutual-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/teachers-mutual-bank/data-model/teachers-mutual-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teachers-mutual-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/teachers-mutual-bank/mcp/teachers-mutual-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/teachers-mutual-bank-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.tmbank.com.au
- group: other
  href: https://artifacts.apis.io/teachers-mutual-bank/overlays/teachers-mutual-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/teachers-mutual-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/teachers-mutual-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#banking-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tmbank.com.au/open-banking
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tmbank.com.au/important-information
- group: company
  title: ''
  type: Website
  url: https://www.tmbank.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tmbank.com.au/open-banking
- group: docs
  title: ''
  type: Documentation
  url: https://www.tmbank.com.au/open-banking
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teachers-mutual-bank
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tmbank.com.au/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.tmbank.com.au/security
- group: operate
  title: ''
  type: Support
  url: https://www.tmbank.com.au/contact
- group: other
  title: ''
  type: ParentOrganization
  url: https://www.tmbl.com.au/
coverage:
  checked: '2026-12-24'
  detail: OpenAPI spec endpoint returned 406 Unsupported Version, no machine-readable contract found.
  evidence:
  - status: 406
    url: https://ob.tmbl.com.au/tmbank/cds-au/v1/banking/products/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-20'
description: Teachers Mutual Bank is an Australian customer-owned mutual bank and a brand of Teachers Mutual Bank Limited (TMBL), an authorised deposit-taking institution (ADI) regulated by APRA that also operates UniBank, Firefighters Mutual Bank, Health Professionals Bank and Hiver. As a member-owned bank it returns value to members rather than external shareholders and serves teachers, education staff and the wider community. Under Australia's Consumer Data Right (CDR / Open Banking), Teachers Mutual Bank exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Data Standards Body (DSB) Consumer Data Standards, letting anyone retrieve its banking product catalogue. Consumer (account and transaction) data sharing is available to accredited data recipients through the authenticated CDR channel using the OAuth2 / OpenID Connect FAPI security profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teachers-mutual-bank.png
json_schemas:
- name: ResponseBankingAccountByIdV5
  property_count: 3
  slug: teachers-mutual-bank-response-banking-account-by-id-v5
- name: ResponseBankingAccountListV3
  property_count: 3
  slug: teachers-mutual-bank-response-banking-account-list-v3
- name: ResponseBankingAccountsBalanceById
  property_count: 3
  slug: teachers-mutual-bank-response-banking-accounts-balance-by-id
- name: ResponseBankingAccountsBalanceList
  property_count: 3
  slug: teachers-mutual-bank-response-banking-accounts-balance-list
- name: ResponseBankingDirectDebitAuthorisationList
  property_count: 3
  slug: teachers-mutual-bank-response-banking-direct-debit-authorisation-list
- name: ResponseBankingInstalmentPlanList
  property_count: 3
  slug: teachers-mutual-bank-response-banking-instalment-plan-list
- name: ResponseBankingPayeeByIdV2
  property_count: 3
  slug: teachers-mutual-bank-response-banking-payee-by-id-v2
- name: ResponseBankingPayeeListV2
  property_count: 3
  slug: teachers-mutual-bank-response-banking-payee-list-v2
- name: ResponseBankingProductByIdV7
  property_count: 3
  slug: teachers-mutual-bank-response-banking-product-by-id-v7
- name: ResponseBankingProductListV4
  property_count: 3
  slug: teachers-mutual-bank-response-banking-product-list-v4
- name: ResponseBankingScheduledPaymentsListV2
  property_count: 3
  slug: teachers-mutual-bank-response-banking-scheduled-payments-list-v2
- name: ResponseBankingTransactionByIdV3
  property_count: 3
  slug: teachers-mutual-bank-response-banking-transaction-by-id-v3
- name: ResponseBankingTransactionListV2
  property_count: 3
  slug: teachers-mutual-bank-response-banking-transaction-list-v2
jsonld:
- class_count: 95
  name: Teachers Mutual Bank Context
  property_count: 280
  slug: teachers-mutual-bank-context
layout: provider
modified: '2026-07-21'
name: Teachers Mutual Bank
nav: Providers
network: true
overview: 'Teachers Mutual Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Teachers Mutual Bank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Teachers Mutual Bank''s developer surface includes authentication, API reference, getting-started guide, documentation, support, and 28 more developer resources.'
random_paper: 13
rate_limits:
- limit_count: 2
  name: Teachers Mutual Bank Rate Limits
  slug: teachers-mutual-bank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Teachers Mutual Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: teachers-mutual-bank-rules
scopes:
- name: Teachers Mutual Bank Scopes
  scope_count: 5
  slug: teachers-mutual-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.87
      facet: regulatory
      mean: 20.4
      score: 39.5
      weight: 0.15
    base: 45.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.98
  coverage:
    artifact_dirs: 33
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.2
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/teachers-mutual-bank/teachers-mutual-bank-2026-07-21T114753.png
security:
- kind: authentication
  name: Teachers Mutual Bank Authentication
  slug: teachers-mutual-bank-authentication
  summary_line: none/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Teachers Mutual Bank Domain Security
  slug: teachers-mutual-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Retrieve Teachers Mutual Bank product catalogue
  slug: teachers-mutual-bank-product-catalogue
  url: https://artifacts.apis.io/teachers-mutual-bank/skills/teachers-mutual-bank-product-catalogue.md
slug: teachers-mutual-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Mutual Bank
- Product Reference Data
website: https://www.tmbank.com.au
---
