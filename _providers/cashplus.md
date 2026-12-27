---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Cashplus Bank Agentic Access
  operation_count: 86
  slug: cashplus-agentic-access
  summary_line: 86 operations · 27 acting
api_count: 4
apis:
- description: First-party partner API for authentication and registration against the Cashplus/Zempler developer platform, used to obtain credentials and tokens before calling the proprietary Accounts, Payments, Ap
  name: Cashplus Identity API
  slug: cashplus-identity-api
- description: First-party partner API to create applications that open new Cashplus/Zempler current accounts programmatically, enabling embedded account onboarding within partner platforms. Requires a direct commer
  name: Cashplus Applications API
  slug: cashplus-applications-api
- description: First-party partner API for running credit card eligibility checks against Cashplus/Zempler credit products. Requires a direct commercial relationship with the bank.
  name: Cashplus Eligibility API
  slug: cashplus-eligibility-api
- description: First-party partner API to initiate single and batch domestic GBP payments at low cost from Cashplus/Zempler accounts, marketed for partners as a lower-cost alternative to standard payment rails. Requ
  name: Cashplus Payments API
  slug: cashplus-payments-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Account Access API from Cashplus Bank — 2 operation(s) for account access.
  name: Cashplus Bank Account Access API
  slug: cashplus-account-access-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: First-party partner API to retrieve real-time account details and current balance for Cashplus/Zempler business and personal current accounts, for reconciliation and financial analysis. Requires a dir
  name: Cashplus Accounts API
  slug: cashplus-accounts-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Balances API from Cashplus Bank — 2 operation(s) for balances.
  name: Cashplus Bank Balances API
  slug: cashplus-balances-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Beneficiaries API from Cashplus Bank — 2 operation(s) for beneficiaries.
  name: Cashplus Bank Beneficiaries API
  slug: cashplus-beneficiaries-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Direct Debits API from Cashplus Bank — 2 operation(s) for direct debits.
  name: Cashplus Bank Direct Debits API
  slug: cashplus-direct-debits-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The Domestic Payments API from Cashplus Bank — 5 operation(s) for domestic payments.
  name: Cashplus Bank Domestic Payments API
  slug: cashplus-domestic-payments-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The Domestic Scheduled Payments API from Cashplus Bank — 4 operation(s) for domestic scheduled payments.
  name: Cashplus Bank Domestic Scheduled Payments API
  slug: cashplus-domestic-scheduled-payments-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The Domestic Standing Orders API from Cashplus Bank — 4 operation(s) for domestic standing orders.
  name: Cashplus Bank Domestic Standing Orders API
  slug: cashplus-domestic-standing-orders-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The File Payments API from Cashplus Bank — 6 operation(s) for file payments.
  name: Cashplus Bank File Payments API
  slug: cashplus-file-payments-api
- baseURL: /open-banking/v3.1/cbpii
  baseurl_source: spec
  description: The Funds Confirmations API from Cashplus Bank — 3 operation(s) for funds confirmations.
  name: Cashplus Bank Funds Confirmations API
  slug: cashplus-funds-confirmations-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The International Payments API from Cashplus Bank — 5 operation(s) for international payments.
  name: Cashplus Bank International Payments API
  slug: cashplus-international-payments-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The International Scheduled Payments API from Cashplus Bank — 5 operation(s) for international scheduled payments.
  name: Cashplus Bank International Scheduled Payments API
  slug: cashplus-international-scheduled-payments-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The International Standing Orders API from Cashplus Bank — 4 operation(s) for international standing orders.
  name: Cashplus Bank International Standing Orders API
  slug: cashplus-international-standing-orders-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Offers API from Cashplus Bank — 2 operation(s) for offers.
  name: Cashplus Bank Offers API
  slug: cashplus-offers-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Parties API from Cashplus Bank — 3 operation(s) for parties.
  name: Cashplus Bank Parties API
  slug: cashplus-parties-api
- baseURL: /open-banking/v3.1/pisp
  baseurl_source: spec
  description: The Payment Details API from Cashplus Bank — 7 operation(s) for payment details.
  name: Cashplus Bank Payment Details API
  slug: cashplus-payment-details-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: First-party partner API to query the catalogue of Cashplus/Zempler banking products. Requires a direct commercial relationship with the bank.
  name: Cashplus Products API
  slug: cashplus-products-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Scheduled Payments API from Cashplus Bank — 2 operation(s) for scheduled payments.
  name: Cashplus Bank Scheduled Payments API
  slug: cashplus-scheduled-payments-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Standing Orders API from Cashplus Bank — 2 operation(s) for standing orders.
  name: Cashplus Bank Standing Orders API
  slug: cashplus-standing-orders-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: The Statements API from Cashplus Bank — 4 operation(s) for statements.
  name: Cashplus Bank Statements API
  slug: cashplus-statements-api
- baseURL: /open-banking/v3.1/aisp
  baseurl_source: spec
  description: First-party partner API to search and filter transactions on Cashplus/Zempler accounts, for reconciliation and reporting. Requires a direct commercial relationship with the bank.
  name: Cashplus Transactions API
  slug: cashplus-transactions-api
- baseURL: https://apisandbox.zempler.tech/applications/
  baseurl_source: spec
  description: The Operations Applications - Application API from Cashplus Bank — 11 operation(s) for operations applications - application.
  name: Cashplus Bank Operations Applications - Application API
  slug: cashplus-operations-applications-application-api
- baseURL: https://apisandbox.zempler.tech/applications/
  baseurl_source: spec
  description: The Operations Applications - Service Information API from Cashplus Bank — 1 operation(s) for operations applications - service information.
  name: Cashplus Bank Operations Applications - Service Information API
  slug: cashplus-operations-applications-service-information-api
- description: Developer portal for Zempler Bank APIs providing documentation and resources.
  name: Zempler Bank API
  slug: zempler-bank-api
artifact_total: 39
collections:
- collection_type: open
  name: Account and Transaction API Specification
  slug: open-cashplus-account-information
- collection_type: open
  name: Confirmation of Funds API Specification
  slug: open-cashplus-confirmation-of-funds
- collection_type: open
  name: Payment Initiation API
  slug: open-cashplus-payment-initiation
common:
- group: other
  href: https://artifacts.apis.io/cashplus/capabilities/cashplus-capability-edges.yml
  title: Cashplus Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/cashplus-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cashplus/security/cashplus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cashplus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cashplus/agentic-access/cashplus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cashplus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cashplus/scopes/cashplus-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cashplus-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cashplus/authentication/cashplus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cashplus-authentication.yml
- group: docs
  href: https://artifacts.apis.io/cashplus/openapi/_original/cashplus-account-information-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/cashplus-account-information-openapi.yml
- group: company
  title: ''
  type: Website
  url: https://www.zemplerbank.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.zemplerbank.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zemplerbank.com/api-developer/
- group: other
  title: ''
  type: OpenBanking
  url: https://www.zemplerbank.com/api/
- group: other
  title: ''
  type: OpenBankingDirectory
  url: https://www.openbanking.org.uk/customers/regulated-providers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zemplerbank
- group: company
  title: ''
  type: Blog
  url: https://www.zemplerbank.com/about/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zemplerbank.com/terms-and-conditions/
- group: commercial
  title: ''
  type: Legal
  url: https://www.zemplerbank.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zemplerbank.com/policies/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.zemplerbank.com/help/
- group: operate
  title: ''
  type: Contact
  url: https://www.zemplerbank.com/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zemplerbank.com/
- group: design
  href: https://artifacts.apis.io/cashplus/lifecycle/cashplus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cashplus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cashplus/conventions/cashplus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cashplus-conventions.yml
- group: design
  href: https://artifacts.apis.io/cashplus/conventions/cashplus-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cashplus-conventions.yml
- group: design
  href: https://artifacts.apis.io/cashplus/errors/cashplus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cashplus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cashplus/conformance/cashplus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cashplus-conformance.yml
- group: design
  href: https://artifacts.apis.io/cashplus/data-model/cashplus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cashplus-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cashplus/mcp/cashplus-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cashplus-mcp.yml
- group: build
  href: https://artifacts.apis.io/cashplus/mcp/cashplus-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cashplus-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cashplus/llms/cashplus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cashplus-llms.txt
- group: agent
  href: https://artifacts.apis.io/cashplus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/cashplus/overlays/cashplus-account-information-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cashplus-account-information-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cashplus/overlays/cashplus-payment-initiation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cashplus-payment-initiation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cashplus/overlays/cashplus-confirmation-of-funds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cashplus-confirmation-of-funds-overlay.yaml
created: '2026-07-23'
description: Cashplus Bank (legal entity Advanced Payment Solutions Limited, rebranded to Zempler Bank in July 2024) is a UK challenger bank founded in 2005 that grew from a prepaid-card issuer into a fully licensed bank, receiving its UK banking licence in 2021 and regulated by the Financial Conduct Authority (FCA) and the Prudential Regulation Authority (PRA). It focuses on business current accounts, personal current accounts, credit cards, and payments for micro-enterprises, sole traders, and small-to-medium businesses. Following a 2026 acquisition it operates as a subsidiary of The Access Bank UK (part of Nigeria's Access Bank plc). As an FCA-authorised ASPSP it participates in UK Open Banking under PSD2, publishing Read/Write APIs conformant to the Open Banking Implementation Entity (OBIE) standard - Account Information (AIS), Payment Initiation (PIS), and Confirmation of Funds (CBPII) - secured with FAPI-grade OAuth2/OIDC, mutual-TLS, PSD2 strong customer authentication, and OBIE/eIDAS
  certificates. Cashplus is not one of the CMA9 mandated banks. Alongside the regulated Open Banking surface it runs a first-party partner/developer platform documenting proprietary Identity, Accounts, Applications, Eligibility, Payments, Products, and Transactions APIs for embedded and commercial integrations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-09-16'
name: Cashplus Bank
nav: Providers
network: true
overview: 'Cashplus Bank publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Account Access API, Cashplus Accounts API, Balances API, and 25 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Cashplus Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Cashplus Bank''s developer surface includes authentication, documentation, engineering blog, legal docs, support, and 27 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Cashplus Bank API Rules
  rule_count: 63
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 15
  slug: cashplus-rules
scopes:
- name: Cashplus Bank Scopes
  scope_count: 3
  slug: cashplus-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 20.4
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.05
  coverage:
    artifact_dirs: 28
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 48.8
    developer_ergonomics: 45.9
    discoverability: 69.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 8.7
      derived: 0
      marker_coverage: 8.7
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cashplus/cashplus-2026-07-25T204726.png
security:
- kind: authentication
  name: Cashplus Bank Authentication
  slug: cashplus-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Cashplus Bank Domain Security
  slug: cashplus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Confirm funds availability (CBPII)
  slug: cashplus-confirm-funds
  url: https://artifacts.apis.io/cashplus/skills/cashplus-confirm-funds.md
- name: Initiate a domestic payment (PIS)
  slug: cashplus-initiate-domestic-payment
  url: https://artifacts.apis.io/cashplus/skills/cashplus-initiate-domestic-payment.md
- name: Retrieve account information (AIS)
  slug: cashplus-retrieve-account-data
  url: https://artifacts.apis.io/cashplus/skills/cashplus-retrieve-account-data.md
slug: cashplus
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- FAPI
- United Kingdom
- Payments
- Account Information
- Challenger Bank
- Business Banking
- Fintech
- Digital Banking
- Small Business
website: https://www.zemplerbank.com/
---
