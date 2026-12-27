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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Danske Bank (UK) Agentic Access
  operation_count: 82
  slug: danske-bank-uk-agentic-access
  summary_line: 82 operations · 26 acting
api_count: 12
apis:
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/aisp
  baseurl_source: contract
  description: The Account Access API from Danske Bank (UK) — 2 operation(s) for account access.
  name: Danske Bank (UK) Account Access API
  slug: danske-bank-uk-account-access-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: 'Provides access to account-related data services including: * Transaction history for a specified account with booking status ''booked'', including balances when available. * A list of addressable accou'
  name: Danske Bank (UK) Account Information Service (AIS) API
  slug: danske-bank-uk-account-information-service-ais-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/aisp
  baseurl_source: contract
  description: The Accounts API from Danske Bank (UK) — 2 operation(s) for accounts.
  name: Danske Bank (UK) Accounts API
  slug: danske-bank-uk-accounts-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: The ATM API from Danske Bank (UK) — 1 operation(s) for atm.
  name: Danske Bank (UK) ATM API
  slug: danske-bank-uk-atm-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/aisp
  baseurl_source: contract
  description: The Balances API from Danske Bank (UK) — 1 operation(s) for balances.
  name: Danske Bank (UK) Balances API
  slug: danske-bank-uk-balances-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  conformant_ops: 1
  description: The BCA API from Danske Bank (UK) — 1 operation(s) for bca.
  name: Danske Bank (UK) BCA API
  slug: danske-bank-uk-bca-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/aisp
  baseurl_source: contract
  description: The Beneficiaries API from Danske Bank (UK) — 1 operation(s) for beneficiaries.
  name: Danske Bank (UK) Beneficiaries API
  slug: danske-bank-uk-beneficiaries-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  conformant_ops: 1
  description: The Branch API from Danske Bank (UK) — 1 operation(s) for branch.
  name: Danske Bank (UK) Branch API
  slug: danske-bank-uk-branch-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: The CCC API from Danske Bank (UK) — 1 operation(s) for ccc.
  name: Danske Bank (UK) CCC API
  slug: danske-bank-uk-ccc-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/aisp
  baseurl_source: contract
  description: The Direct Debits API from Danske Bank (UK) — 1 operation(s) for direct debits.
  name: Danske Bank (UK) Direct Debits API
  slug: danske-bank-uk-direct-debits-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: The Documents API from Danske Bank (UK) — 5 operation(s) for documents.
  name: Danske Bank (UK) Documents API
  slug: danske-bank-uk-documents-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/pisp
  baseurl_source: contract
  description: The Domestic Payments API from Danske Bank (UK) — 5 operation(s) for domestic payments.
  name: Danske Bank (UK) Domestic Payments API
  slug: danske-bank-uk-domestic-payments-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/pisp
  baseurl_source: contract
  description: The Domestic Scheduled Payments API from Danske Bank (UK) — 4 operation(s) for domestic scheduled payments.
  name: Danske Bank (UK) Domestic Scheduled Payments API
  slug: danske-bank-uk-domestic-scheduled-payments-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/pisp
  baseurl_source: contract
  description: Danske Bank only supports GBP standing orders for one fixed amount on a specified frequency for a defined period or open-ended. Standing Orders can only be requested on GBP current accounts and are on
  name: Danske Bank (UK) Domestic Standing Orders API
  slug: danske-bank-uk-domestic-standing-orders-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/pisp
  baseurl_source: contract
  description: The Domestic VRP Consents API from Danske Bank (UK) — 3 operation(s) for domestic vrp consents.
  name: Danske Bank (UK) Domestic VRP Consents API
  slug: danske-bank-uk-domestic-vrp-consents-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/pisp
  baseurl_source: contract
  description: The Domestic VRPs API from Danske Bank (UK) — 2 operation(s) for domestic vrps.
  name: Danske Bank (UK) Domestic VRPs API
  slug: danske-bank-uk-domestic-vrps-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0
  baseurl_source: contract
  description: The Events API from Danske Bank (UK) — 1 operation(s) for events.
  name: Danske Bank (UK) Events API
  slug: danske-bank-uk-events-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/pisp
  baseurl_source: contract
  description: The File Payments API from Danske Bank (UK) — 6 operation(s) for file payments.
  name: Danske Bank (UK) File Payments API
  slug: danske-bank-uk-file-payments-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/cbpii
  baseurl_source: contract
  description: The Funds Confirmations API from Danske Bank (UK) — 3 operation(s) for funds confirmations.
  name: Danske Bank (UK) Funds Confirmations API
  slug: danske-bank-uk-funds-confirmations-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: Trade Report for Premium API users
  name: Danske Bank (UK) FX Trade Report API
  slug: danske-bank-uk-fx-trade-report-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/pisp
  baseurl_source: contract
  description: The International Payments API from Danske Bank (UK) — 5 operation(s) for international payments.
  name: Danske Bank (UK) International Payments API
  slug: danske-bank-uk-international-payments-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/pisp
  baseurl_source: contract
  description: The International Scheduled Payments API from Danske Bank (UK) — 5 operation(s) for international scheduled payments.
  name: Danske Bank (UK) International Scheduled Payments API
  slug: danske-bank-uk-international-scheduled-payments-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/aisp
  baseurl_source: contract
  description: The Parties API from Danske Bank (UK) — 1 operation(s) for parties.
  name: Danske Bank (UK) Parties API
  slug: danske-bank-uk-parties-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  conformant_ops: 1
  description: The PCA API from Danske Bank (UK) — 1 operation(s) for pca.
  name: Danske Bank (UK) PCA API
  slug: danske-bank-uk-pca-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: The Ping API from Danske Bank (UK) — 1 operation(s) for ping.
  name: Danske Bank (UK) Ping API
  slug: danske-bank-uk-ping-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: The Premium Payment Initiation API API from Danske Bank (UK) — 1 operation(s) for premium payment initiation api.
  name: Danske Bank (UK) Premium Payment Initiation API
  slug: danske-bank-uk-premium-payment-initiation-api-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/aisp
  baseurl_source: contract
  description: The Products API from Danske Bank (UK) — 1 operation(s) for products.
  name: Danske Bank (UK) Products API
  slug: danske-bank-uk-products-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/aisp
  baseurl_source: contract
  description: The Scheduled Payments API from Danske Bank (UK) — 1 operation(s) for scheduled payments.
  name: Danske Bank (UK) Scheduled Payments API
  slug: danske-bank-uk-scheduled-payments-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  conformant_ops: 1
  description: The SME API from Danske Bank (UK) — 1 operation(s) for sme.
  name: Danske Bank (UK) SME API
  slug: danske-bank-uk-sme-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/aisp
  baseurl_source: contract
  description: The Standing Orders API from Danske Bank (UK) — 1 operation(s) for standing orders.
  name: Danske Bank (UK) Standing Orders API
  slug: danske-bank-uk-standing-orders-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: The State API from Danske Bank (UK) — 1 operation(s) for state.
  name: Danske Bank (UK) State API
  slug: danske-bank-uk-state-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: The Test API from Danske Bank (UK) — 1 operation(s) for test.
  name: Danske Bank (UK) Test API
  slug: danske-bank-uk-test-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: The Trade execution API from Danske Bank (UK) — 1 operation(s) for trade execution.
  name: Danske Bank (UK) Trade execution API
  slug: danske-bank-uk-trade-execution-api
- baseURL: https://obp-api.danskebank.com/open-banking/v4.0/aisp
  baseurl_source: contract
  description: The Transactions API from Danske Bank (UK) — 1 operation(s) for transactions.
  name: Danske Bank (UK) Transactions API
  slug: danske-bank-uk-transactions-api
- baseURL: https://obp-data.danskebank.com/v2.2
  baseurl_source: declared
  description: The misc-controller API from Danske Bank (UK) — 1 operation(s) for misc-controller.
  name: Danske Bank (UK) Misc Controller API
  slug: danske-bank-uk-misc-controller-api
artifact_total: 55
asyncapis:
- description: ''
  name: Danske Bank Uk Events Webhooks
  slug: danske-bank-uk-events-webhooks
collections:
- collection_type: open
  name: Account Transaction & Balance API
  slug: open-danske-bank-uk-account-transaction-balance-premium
- collection_type: open
  name: Account and Transaction - UK OB
  slug: open-danske-bank-uk-account-transaction
- collection_type: open
  name: Confirmation of Funds - UK OB
  slug: open-danske-bank-uk-confirmation-of-funds
- collection_type: open
  name: Events - UK OB
  slug: open-danske-bank-uk-events
- collection_type: open
  name: FX Trade Execution API
  slug: open-danske-bank-uk-fx-trade-execution
- collection_type: open
  name: FX Trade Report API
  slug: open-danske-bank-uk-fx-trade-report
- collection_type: open
  name: Opendata
  slug: open-danske-bank-uk-opendata
- collection_type: open
  name: Payment Collection API
  slug: open-danske-bank-uk-payment-collection-premium
- collection_type: open
  name: Payment Initiation - UK OB
  slug: open-danske-bank-uk-payment-initiation
- collection_type: open
  name: Premium Payment Initiation API
  slug: open-danske-bank-uk-premium-payment-initiation
- collection_type: open
  name: Variable Recurring Payments - UK OB
  slug: open-danske-bank-uk-variable-recurring-payments
common:
- group: other
  href: https://artifacts.apis.io/danske-bank-uk/capabilities/danske-bank-uk-capability-edges.yml
  title: Danske Bank (UK) Business Capability Map
  type: CapabilityMap
  url: capabilities/danske-bank-uk-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/danske-bank-uk/security/danske-bank-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/danske-bank-uk-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/danske-bank-uk/agentic-access/danske-bank-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/danske-bank-uk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/danske-bank-uk/authentication/danske-bank-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/danske-bank-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/danske-bank-uk/scopes/danske-bank-uk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/danske-bank-uk-scopes.yml
- group: design
  href: https://artifacts.apis.io/danske-bank-uk/conventions/danske-bank-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/danske-bank-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/danske-bank-uk/conventions/danske-bank-uk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/danske-bank-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/danske-bank-uk/errors/danske-bank-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/danske-bank-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/danske-bank-uk/conformance/danske-bank-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/danske-bank-uk-conformance.yml
- group: design
  href: https://artifacts.apis.io/danske-bank-uk/lifecycle/danske-bank-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/danske-bank-uk-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/danske-bank-uk/sandbox/danske-bank-uk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/danske-bank-uk-sandbox.yml
- group: design
  href: https://artifacts.apis.io/danske-bank-uk/asyncapi/danske-bank-uk-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/danske-bank-uk-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/danske-bank-uk/mcp/danske-bank-uk-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/danske-bank-uk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/danske-bank-uk/llms/danske-bank-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/danske-bank-uk-llms.txt
- group: design
  href: https://artifacts.apis.io/danske-bank-uk/data-model/danske-bank-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/danske-bank-uk-data-model.yml
- group: agent
  href: https://artifacts.apis.io/danske-bank-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/danske-bank-uk/overlays/danske-bank-uk-account-transaction-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/danske-bank-uk-account-transaction-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.danskebank.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.danskebank.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.danskebank.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://danskebank.co.uk/important-information/open-banking/third-party-providers
- group: other
  title: ''
  type: OpenBanking
  url: https://danskebank.co.uk/important-information/open-banking
- group: auth
  title: ''
  type: Compliance
  url: https://danskebank.co.uk/important-information/open-banking/api-data
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/danske-bank
- group: company
  title: ''
  type: Blog
  url: https://danskebank.co.uk/about-us/news-and-insights
- group: operate
  title: ''
  type: Support
  url: https://www.danskebank.co.uk/personal/help/useful-numbers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.danskebank.co.uk/personal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.danskebank.co.uk/personal/privacy-notice
- group: other
  title: ''
  type: Cookies
  url: https://www.danskebank.co.uk/personal/help/cookie-policy
- group: commercial
  href: https://artifacts.apis.io/danske-bank-uk/terms/danske-bank-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/danske-bank-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/danske-bank-uk/privacy/danske-bank-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/danske-bank-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/danske-bank-uk/eligibility/danske-bank-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/danske-bank-uk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/danske-bank-uk/data-license/danske-bank-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/danske-bank-uk-data-license.yml
created: '2026-07-23'
description: 'Danske Bank (UK) is the trading name of Northern Bank Limited, a retail and commercial bank headquartered in Belfast and the largest bank in Northern Ireland. It is a wholly owned subsidiary of Denmark''s Danske Bank Group and is authorised by the UK Prudential Regulation Authority and regulated by the Financial Conduct Authority and PRA. As "Northern Bank Limited t/a Danske Bank" it is one of the CMA9 - the nine largest current-account providers mandated by the UK Competition and Markets Authority to implement the Open Banking standard - and an FCA-authorised ASPSP under PSD2. It publishes the UK Open Banking (OBIE) API family: a public, unauthenticated Open Data API (ATMs, branches, personal and business current accounts, unsecured SME loans, commercial credit cards) and the FAPI-secured Read/Write APIs for Account and Transaction Information (AIS), Payment Initiation (PIS), Confirmation of Funds (CBPII), Variable Recurring Payments (VRP), and Events, alongside a suite of
  premium corporate APIs (account transaction and balance reporting, payment collection, corporate payment initiation, and FX trade reporting and execution) exposed through the Danske Bank developer portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Danske Bank (UK)
nav: Providers
network: true
overview: 'Danske Bank (UK) publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Account Access API, Account Information Service (AIS) API, Accounts API, and 32 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Danske Bank (UK) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Danske Bank (UK)''s developer surface includes authentication, sandbox, documentation, getting-started guide, engineering blog, support, and 27 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Danske Bank (UK) API Rules
  rule_count: 50
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 10
  slug: danske-bank-uk-rules
scopes:
- name: Danske Bank (UK) Scopes
  scope_count: 4
  slug: danske-bank-uk-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 20.4
      score: 35.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.11
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 55.1
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 2.9
      total: 35
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 35.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/danske-bank-uk/danske-bank-uk-2026-07-25T211205.png
security:
- kind: authentication
  name: Danske Bank (UK) Authentication
  slug: danske-bank-uk-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Danske Bank (UK) Domain Security
  slug: danske-bank-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Initiate a domestic payment (PIS)
  slug: danske-bank-uk-initiate-domestic-payment
  url: https://artifacts.apis.io/danske-bank-uk/skills/danske-bank-uk-initiate-domestic-payment.md
- name: Retrieve account information (AIS)
  slug: danske-bank-uk-retrieve-account-information
  url: https://artifacts.apis.io/danske-bank-uk/skills/danske-bank-uk-retrieve-account-information.md
- name: Set up a variable recurring payment (VRP)
  slug: danske-bank-uk-setup-variable-recurring-payment
  url: https://artifacts.apis.io/danske-bank-uk/skills/danske-bank-uk-setup-variable-recurring-payment.md
slug: danske-bank-uk
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- CMA9
- United Kingdom
- Northern Ireland
- Payments
- Account Information
- FAPI
- Fintech
website: https://www.danskebank.co.uk/
---
