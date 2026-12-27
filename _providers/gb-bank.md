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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: GB Bank Agentic Access
  operation_count: 86
  slug: gb-bank-agentic-access
  summary_line: 86 operations · 20 acting
api_count: 4
apis:
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Account Access Consents API from GB Bank — 2 operation(s) for account access consents.
  name: GB Bank Account Access Consents API
  slug: gb-bank-account-access-consents-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Accounts API from GB Bank — 2 operation(s) for accounts.
  name: GB Bank Accounts API
  slug: gb-bank-accounts-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting ATM data
  name: GB Bank ATM API
  slug: gb-bank-atm-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Balances API from GB Bank — 2 operation(s) for balances.
  name: GB Bank Balances API
  slug: gb-bank-balances-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Business Current Account data
  name: GB Bank BCA API
  slug: gb-bank-bca-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Beneficiaries API from GB Bank — 2 operation(s) for beneficiaries.
  name: GB Bank Beneficiaries API
  slug: gb-bank-beneficiaries-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Branch data
  name: GB Bank Branch API
  slug: gb-bank-branch-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Commercial Credit Card data
  name: GB Bank CCC API
  slug: gb-bank-ccc-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Direct Debits API from GB Bank — 2 operation(s) for direct debits.
  name: GB Bank Direct Debits API
  slug: gb-bank-direct-debits-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Payment Consents API from GB Bank — 3 operation(s) for domestic payment consents.
  name: GB Bank Domestic Payment Consents API
  slug: gb-bank-domestic-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Payments API from GB Bank — 3 operation(s) for domestic payments.
  name: GB Bank Domestic Payments API
  slug: gb-bank-domestic-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Scheduled Payment Consents API from GB Bank — 2 operation(s) for domestic scheduled payment consents.
  name: GB Bank Domestic Scheduled Payment Consents API
  slug: gb-bank-domestic-scheduled-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Scheduled Payments API from GB Bank — 3 operation(s) for domestic scheduled payments.
  name: GB Bank Domestic Scheduled Payments API
  slug: gb-bank-domestic-scheduled-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Standing Order Consents API from GB Bank — 2 operation(s) for domestic standing order consents.
  name: GB Bank Domestic Standing Order Consents API
  slug: gb-bank-domestic-standing-order-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Standing Orders API from GB Bank — 3 operation(s) for domestic standing orders.
  name: GB Bank Domestic Standing Orders API
  slug: gb-bank-domestic-standing-orders-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The File Payment Consents API from GB Bank — 3 operation(s) for file payment consents.
  name: GB Bank File Payment Consents API
  slug: gb-bank-file-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The File Payments API from GB Bank — 4 operation(s) for file payments.
  name: GB Bank File Payments API
  slug: gb-bank-file-payments-api
- baseURL: /open-banking/v4.0/cbpii
  baseurl_source: spec
  description: The Funds Confirmation Consents API from GB Bank — 2 operation(s) for funds confirmation consents.
  name: GB Bank Funds Confirmation Consents API
  slug: gb-bank-funds-confirmation-consents-api
- baseURL: /open-banking/v4.0/cbpii
  baseurl_source: spec
  description: The Funds Confirmations API from GB Bank — 1 operation(s) for funds confirmations.
  name: GB Bank Funds Confirmations API
  slug: gb-bank-funds-confirmations-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Payment Consents API from GB Bank — 3 operation(s) for international payment consents.
  name: GB Bank International Payment Consents API
  slug: gb-bank-international-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Payments API from GB Bank — 3 operation(s) for international payments.
  name: GB Bank International Payments API
  slug: gb-bank-international-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Scheduled Payments API from GB Bank — 3 operation(s) for international scheduled payments.
  name: GB Bank International Scheduled Payments API
  slug: gb-bank-international-scheduled-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Scheduled Payments Consents API from GB Bank — 3 operation(s) for international scheduled payments consents.
  name: GB Bank International Scheduled Payments Consents API
  slug: gb-bank-international-scheduled-payments-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Standing Orders API from GB Bank — 3 operation(s) for international standing orders.
  name: GB Bank International Standing Orders API
  slug: gb-bank-international-standing-orders-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Standing Orders Consents API from GB Bank — 2 operation(s) for international standing orders consents.
  name: GB Bank International Standing Orders Consents API
  slug: gb-bank-international-standing-orders-consents-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Offers API from GB Bank — 2 operation(s) for offers.
  name: GB Bank Offers API
  slug: gb-bank-offers-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Parties API from GB Bank — 3 operation(s) for parties.
  name: GB Bank Parties API
  slug: gb-bank-parties-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Personal Current Account data
  name: GB Bank PCA API
  slug: gb-bank-pca-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Products API from GB Bank — 2 operation(s) for products.
  name: GB Bank Products API
  slug: gb-bank-products-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Scheduled Payments API from GB Bank — 2 operation(s) for scheduled payments.
  name: GB Bank Scheduled Payments API
  slug: gb-bank-scheduled-payments-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Unsecured SME Loan data
  name: GB Bank SME API
  slug: gb-bank-sme-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Standing Orders API from GB Bank — 2 operation(s) for standing orders.
  name: GB Bank Standing Orders API
  slug: gb-bank-standing-orders-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Statements API from GB Bank — 5 operation(s) for statements.
  name: GB Bank Statements API
  slug: gb-bank-statements-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Transactions API from GB Bank — 2 operation(s) for transactions.
  name: GB Bank Transactions API
  slug: gb-bank-transactions-api
artifact_total: 40
collections:
- collection_type: open
  name: Open Data API
  slug: open-uk-open-banking-open-data-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gbbank.co.uk/feed/
- group: other
  href: https://artifacts.apis.io/gb-bank/capabilities/gb-bank-capability-edges.yml
  title: GB Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/gb-bank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/gb-bank/security/gb-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gb-bank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gb-bank/agentic-access/gb-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gb-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gb-bank/scopes/gb-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gb-bank-scopes.yml
- group: auth
  href: https://artifacts.apis.io/gb-bank/authentication/gb-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gb-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/gb-bank/conventions/gb-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gb-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/gb-bank/conventions/gb-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gb-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/gb-bank/errors/gb-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gb-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gb-bank/conformance/gb-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gb-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/gb-bank/data-model/gb-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gb-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/gb-bank/llms/gb-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gb-bank-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.gbbank.co.uk/
- group: other
  title: ''
  type: Savings
  url: https://www.gbbank.co.uk/savings
- group: other
  title: ''
  type: MobileApp
  url: https://www.gbbank.co.uk/gb-bank-mobile-app
- group: operate
  title: ''
  type: Support
  url: https://www.gbbank.co.uk/help-and-support/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.gbbank.co.uk/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gbbank.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gbbank.co.uk/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thegbb
- group: other
  title: UK Open Banking Open Data Standard
  type: Standard
  url: https://github.com/OpenBankingUK/opendata-api-spec-compiled
- group: other
  title: UK Open Banking Read/Write API Standard
  type: Standard
  url: https://standards.openbanking.org.uk/
- group: commercial
  href: https://artifacts.apis.io/gb-bank/terms/gb-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gb-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gb-bank/privacy/gb-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gb-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gb-bank/eligibility/gb-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gb-bank-eligibility.yml
created: '2026-07-23'
description: GB Bank Limited is a UK challenger bank headquartered in Middlesbrough (2 Centre Square) with a London office (73 Brook Street, Mayfair). Wholly owned and privately backed rather than a mutual building society, it secured its full UK banking licence in 2022 and is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA (Financial Services Register number 850286). GB Bank funds SME regional property developers and investors with development finance, buy-to-let and bridging loans (typically between £26k and £5m across underserved UK regions) and funds that lending with retail deposits - fixed-rate bonds, notice accounts and easy-access savings accounts protected by the FSCS up to £85,000, managed through an online portal and a GB Bank mobile app. As a small, non-CMA9 FCA-authorised bank focused on savings and secured lending, GB Bank does not operate a public developer portal or a documented UK Open Banking (OBIE / PSD2) API
  surface; the Open Banking API families listed here are represented as the shared industry standard the bank would conform to as an FCA-authorised ASPSP, and are unverified for GB Bank pending a confirmed developer portal or Open Data endpoint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: GB Bank
nav: Providers
network: true
overview: 'GB Bank publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Account Access Consents API, Accounts API, ATM API, and 31 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The GB Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  GB Bank''s developer surface includes authentication, support, engineering blog, and 22 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: GB Bank API Rules
  rule_count: 69
  severity_counts:
    error: 54
    hint: 0
    info: 8
    warn: 7
  slug: gb-bank-rules
scopes:
- name: GB Bank Scopes
  scope_count: 3
  slug: gb-bank-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 20.4
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.34
  coverage:
    artifact_dirs: 23
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 34.9
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 34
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
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gb-bank/gb-bank-2026-07-25T215509.png
security:
- kind: authentication
  name: GB Bank Authentication
  slug: gb-bank-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: GB Bank Domain Security
  slug: gb-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gb-bank
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Payments
- Account Information
- Savings
- Property Finance
- SME Lending
- Fintech
website: https://www.gbbank.co.uk/
---
