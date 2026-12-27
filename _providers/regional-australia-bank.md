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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Regional Australia Bank Agentic Access
  operation_count: 19
  slug: regional-australia-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public-data.cdr.regaustbank.io/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Regional Australia Bank Banking Account Balances API
  slug: regional-australia-bank-banking-account-balances-api
- baseURL: https://public-data.cdr.regaustbank.io/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Regional Australia Bank Banking Account Direct Debits API
  slug: regional-australia-bank-banking-account-direct-debits-api
- baseURL: https://public-data.cdr.regaustbank.io/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Regional Australia Bank Banking Account Scheduled Payments API
  slug: regional-australia-bank-banking-account-scheduled-payments-api
- baseURL: https://public-data.cdr.regaustbank.io/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Regional Australia Bank Banking Account Transactions API
  slug: regional-australia-bank-banking-account-transactions-api
- baseURL: https://public-data.cdr.regaustbank.io/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Regional Australia Bank Banking Accounts API
  slug: regional-australia-bank-banking-accounts-api
- baseURL: https://public-data.cdr.regaustbank.io/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Regional Australia Bank Banking Payees API
  slug: regional-australia-bank-banking-payees-api
- baseURL: https://public-data.cdr.regaustbank.io/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Regional Australia Bank Banking Products API
  slug: regional-australia-bank-banking-products-api
artifact_total: 34
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-regional-australia-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-regional-australia-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-regional-australia-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-regional-australia-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-regional-australia-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-regional-australia-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-regional-australia-bank-banking-products-api
common:
- group: agent
  href: https://artifacts.apis.io/regional-australia-bank/agentic-access/regional-australia-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/regional-australia-bank-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/regional-australia-bank/rules/regional-australia-bank-rules.yml
  title: ''
  type: Spectral
  url: rules/regional-australia-bank-rules.yml
- group: design
  href: https://artifacts.apis.io/regional-australia-bank/json-ld/regional-australia-bank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/regional-australia-bank-context.jsonld
- group: design
  href: https://artifacts.apis.io/regional-australia-bank/vocabulary/regional-australia-bank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/regional-australia-bank-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/regional-australia-bank/hosts/regional-australia-bank-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/regional-australia-bank-hosts.yml
- group: build
  href: https://artifacts.apis.io/regional-australia-bank/integrations/regional-australia-bank-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/regional-australia-bank-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/regional-australia-bank/vendors/regional-australia-bank-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/regional-australia-bank-vendors.yml
- group: other
  href: https://artifacts.apis.io/regional-australia-bank/capabilities/regional-australia-bank-capability-edges.yml
  title: Regional Australia Bank Business Capability Map
  type: X-CapabilityMap
  url: capabilities/regional-australia-bank-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/regional-australia-bank/overlays/regional-australia-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/regional-australia-bank-cds-banking-products-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/regional-australia-bank/security/regional-australia-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regional-australia-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.regionalaustraliabank.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.regionalaustraliabank.com.au/help-and-support/data-sharing
- group: operate
  title: ''
  type: Support
  url: https://www.regionalaustraliabank.com.au/help-and-support
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regional-australia-bank
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#banking-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://www.regionalaustraliabank.com.au/help-and-support/tools-and-resources/what-is-the-consumer-data-right
- group: start
  title: ''
  type: Portal
  url: https://dashboard.cdr.regionalaustraliabank.com.au/
- group: auth
  href: https://artifacts.apis.io/regional-australia-bank/authentication/regional-australia-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/regional-australia-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/regional-australia-bank/scopes/regional-australia-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/regional-australia-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/regional-australia-bank/conformance/regional-australia-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/regional-australia-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/regional-australia-bank/errors/regional-australia-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/regional-australia-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/regional-australia-bank/lifecycle/regional-australia-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/regional-australia-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/regional-australia-bank/conventions/regional-australia-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/regional-australia-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/regional-australia-bank/data-model/regional-australia-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/regional-australia-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/regional-australia-bank/mcp/regional-australia-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/regional-australia-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/regional-australia-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/regional-australia-bank/lifecycle/regional-australia-bank-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/regional-australia-bank-lifecycle.yml
- group: company
  title: ''
  type: Blog
  url: https://www.regionalaustraliabank.com.au/the-inside-story
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.regionalaustraliabank.com.au/about-us/corporate-documents/policies-and-guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.regionalaustraliabank.com.au/about-us/corporate-documents/policies-and-guides
- group: start
  title: ''
  type: Login
  url: https://secure.regionalaustraliabank.com.au/
created: '2026-07-20'
description: Regional Australia Bank is a customer-owned (mutual) authorised deposit-taking institution (ADI) headquartered in Armidale and Port Macquarie, New South Wales. Founded in 1969 as New England Staff Credit Union at the University of New England, it grew through successive credit-union mergers into Community Mutual Group and rebranded as Regional Australia Bank in 2016; it is currently completing a merger with Summerland Bank. As a mutual, its customers are its owners, and it serves more than 100,000 members across regional NSW from roughly 39 locations. As an active ADI it is a designated data holder under Australia's Consumer Data Right (CDR / Open Banking), exposing a public, unauthenticated Product Reference Data (PRD) API conforming to the Data Standards Body (DSB) Consumer Data Standards, alongside the accredited-data-recipient consumer data sharing surface secured under the CDR OAuth2/OIDC model.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regional-australia-bank.png
json_schemas:
- name: ResponseBankingAccountByIdV5
  property_count: 3
  slug: regional-australia-bank-response-banking-account-by-id-v5
- name: ResponseBankingAccountListV3
  property_count: 3
  slug: regional-australia-bank-response-banking-account-list-v3
- name: ResponseBankingAccountsBalanceById
  property_count: 3
  slug: regional-australia-bank-response-banking-accounts-balance-by-id
- name: ResponseBankingAccountsBalanceList
  property_count: 3
  slug: regional-australia-bank-response-banking-accounts-balance-list
- name: ResponseBankingDirectDebitAuthorisationList
  property_count: 3
  slug: regional-australia-bank-response-banking-direct-debit-authorisation-list
- name: ResponseBankingInstalmentPlanList
  property_count: 3
  slug: regional-australia-bank-response-banking-instalment-plan-list
- name: ResponseBankingPayeeByIdV2
  property_count: 3
  slug: regional-australia-bank-response-banking-payee-by-id-v2
- name: ResponseBankingPayeeListV2
  property_count: 3
  slug: regional-australia-bank-response-banking-payee-list-v2
- name: ResponseBankingProductByIdV7
  property_count: 3
  slug: regional-australia-bank-response-banking-product-by-id-v7
- name: ResponseBankingProductListV4
  property_count: 3
  slug: regional-australia-bank-response-banking-product-list-v4
- name: ResponseBankingScheduledPaymentsListV2
  property_count: 3
  slug: regional-australia-bank-response-banking-scheduled-payments-list-v2
- name: ResponseBankingTransactionByIdV3
  property_count: 3
  slug: regional-australia-bank-response-banking-transaction-by-id-v3
- name: ResponseBankingTransactionListV2
  property_count: 3
  slug: regional-australia-bank-response-banking-transaction-list-v2
jsonld:
- class_count: 95
  name: Regional Australia Bank Context
  property_count: 280
  slug: regional-australia-bank-context
layout: provider
modified: '2026-07-21'
name: Regional Australia Bank
nav: Providers
network: true
overview: 'Regional Australia Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Regional Australia Bank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Regional Australia Bank''s developer surface includes documentation, support, API reference, getting-started guide, developer portal, authentication, engineering blog, and 24 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Regional Australia Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: regional-australia-bank-rules
scopes:
- name: Regional Australia Bank Scopes
  scope_count: 5
  slug: regional-australia-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 20.4
      score: 33.2
      weight: 0.15
    base: 45.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.36
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.2
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 43.2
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
    score: 33.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/regional-australia-bank/regional-australia-bank-2026-07-21T114749.png
security:
- kind: authentication
  name: Regional Australia Bank Authentication
  slug: regional-australia-bank-authentication
  summary_line: none/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Regional Australia Bank Domain Security
  slug: regional-australia-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: browse-regional-australia-bank-banking-products
  slug: regional-australia-bank-browse-products
  url: https://artifacts.apis.io/regional-australia-bank/skills/regional-australia-bank-browse-products.md
slug: regional-australia-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Customer Owned
- Product Reference Data
- Mutual Bank
website: https://www.regionalaustraliabank.com.au/
---
