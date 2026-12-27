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
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Secure Trust Bank Agentic Access
  operation_count: 86
  slug: secure-trust-bank-agentic-access
  summary_line: 86 operations · 20 acting
api_count: 4
apis:
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Account Access Consents API from Secure Trust Bank — 2 operation(s) for account access consents.
  name: Secure Trust Bank Account Access Consents API
  slug: secure-trust-bank-account-access-consents-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Accounts API from Secure Trust Bank — 2 operation(s) for accounts.
  name: Secure Trust Bank Accounts API
  slug: secure-trust-bank-accounts-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting ATM data
  name: Secure Trust Bank ATM API
  slug: secure-trust-bank-atm-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Balances API from Secure Trust Bank — 2 operation(s) for balances.
  name: Secure Trust Bank Balances API
  slug: secure-trust-bank-balances-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Business Current Account data
  name: Secure Trust Bank BCA API
  slug: secure-trust-bank-bca-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Beneficiaries API from Secure Trust Bank — 2 operation(s) for beneficiaries.
  name: Secure Trust Bank Beneficiaries API
  slug: secure-trust-bank-beneficiaries-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Branch data
  name: Secure Trust Bank Branch API
  slug: secure-trust-bank-branch-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Commercial Credit Card data
  name: Secure Trust Bank CCC API
  slug: secure-trust-bank-ccc-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Direct Debits API from Secure Trust Bank — 2 operation(s) for direct debits.
  name: Secure Trust Bank Direct Debits API
  slug: secure-trust-bank-direct-debits-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Payment Consents API from Secure Trust Bank — 3 operation(s) for domestic payment consents.
  name: Secure Trust Bank Domestic Payment Consents API
  slug: secure-trust-bank-domestic-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Payments API from Secure Trust Bank — 3 operation(s) for domestic payments.
  name: Secure Trust Bank Domestic Payments API
  slug: secure-trust-bank-domestic-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Scheduled Payment Consents API from Secure Trust Bank — 2 operation(s) for domestic scheduled payment consents.
  name: Secure Trust Bank Domestic Scheduled Payment Consents API
  slug: secure-trust-bank-domestic-scheduled-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Scheduled Payments API from Secure Trust Bank — 3 operation(s) for domestic scheduled payments.
  name: Secure Trust Bank Domestic Scheduled Payments API
  slug: secure-trust-bank-domestic-scheduled-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Standing Order Consents API from Secure Trust Bank — 2 operation(s) for domestic standing order consents.
  name: Secure Trust Bank Domestic Standing Order Consents API
  slug: secure-trust-bank-domestic-standing-order-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Standing Orders API from Secure Trust Bank — 3 operation(s) for domestic standing orders.
  name: Secure Trust Bank Domestic Standing Orders API
  slug: secure-trust-bank-domestic-standing-orders-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The File Payment Consents API from Secure Trust Bank — 3 operation(s) for file payment consents.
  name: Secure Trust Bank File Payment Consents API
  slug: secure-trust-bank-file-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The File Payments API from Secure Trust Bank — 4 operation(s) for file payments.
  name: Secure Trust Bank File Payments API
  slug: secure-trust-bank-file-payments-api
- baseURL: /open-banking/v4.0/cbpii
  baseurl_source: spec
  description: The Funds Confirmation Consents API from Secure Trust Bank — 2 operation(s) for funds confirmation consents.
  name: Secure Trust Bank Funds Confirmation Consents API
  slug: secure-trust-bank-funds-confirmation-consents-api
- baseURL: /open-banking/v4.0/cbpii
  baseurl_source: spec
  description: The Funds Confirmations API from Secure Trust Bank — 1 operation(s) for funds confirmations.
  name: Secure Trust Bank Funds Confirmations API
  slug: secure-trust-bank-funds-confirmations-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Payment Consents API from Secure Trust Bank — 3 operation(s) for international payment consents.
  name: Secure Trust Bank International Payment Consents API
  slug: secure-trust-bank-international-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Payments API from Secure Trust Bank — 3 operation(s) for international payments.
  name: Secure Trust Bank International Payments API
  slug: secure-trust-bank-international-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Scheduled Payments API from Secure Trust Bank — 3 operation(s) for international scheduled payments.
  name: Secure Trust Bank International Scheduled Payments API
  slug: secure-trust-bank-international-scheduled-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Scheduled Payments Consents API from Secure Trust Bank — 3 operation(s) for international scheduled payments consents.
  name: Secure Trust Bank International Scheduled Payments Consents API
  slug: secure-trust-bank-international-scheduled-payments-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Standing Orders API from Secure Trust Bank — 3 operation(s) for international standing orders.
  name: Secure Trust Bank International Standing Orders API
  slug: secure-trust-bank-international-standing-orders-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Standing Orders Consents API from Secure Trust Bank — 2 operation(s) for international standing orders consents.
  name: Secure Trust Bank International Standing Orders Consents API
  slug: secure-trust-bank-international-standing-orders-consents-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Offers API from Secure Trust Bank — 2 operation(s) for offers.
  name: Secure Trust Bank Offers API
  slug: secure-trust-bank-offers-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Parties API from Secure Trust Bank — 3 operation(s) for parties.
  name: Secure Trust Bank Parties API
  slug: secure-trust-bank-parties-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Personal Current Account data
  name: Secure Trust Bank PCA API
  slug: secure-trust-bank-pca-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Products API from Secure Trust Bank — 2 operation(s) for products.
  name: Secure Trust Bank Products API
  slug: secure-trust-bank-products-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Scheduled Payments API from Secure Trust Bank — 2 operation(s) for scheduled payments.
  name: Secure Trust Bank Scheduled Payments API
  slug: secure-trust-bank-scheduled-payments-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Unsecured SME Loan data
  name: Secure Trust Bank SME API
  slug: secure-trust-bank-sme-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Standing Orders API from Secure Trust Bank — 2 operation(s) for standing orders.
  name: Secure Trust Bank Standing Orders API
  slug: secure-trust-bank-standing-orders-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Statements API from Secure Trust Bank — 5 operation(s) for statements.
  name: Secure Trust Bank Statements API
  slug: secure-trust-bank-statements-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Transactions API from Secure Trust Bank — 2 operation(s) for transactions.
  name: Secure Trust Bank Transactions API
  slug: secure-trust-bank-transactions-api
artifact_total: 43
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-open-data-standard
common:
- group: other
  href: https://artifacts.apis.io/secure-trust-bank/capabilities/secure-trust-bank-capability-edges.yml
  title: Secure Trust Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/secure-trust-bank-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/secure-trust-bank/overlays/secure-trust-bank-open-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/secure-trust-bank-open-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/secure-trust-bank/overlays/secure-trust-bank-account-info-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/secure-trust-bank-account-info-overlay.yaml
- group: other
  href: https://artifacts.apis.io/secure-trust-bank/overlays/secure-trust-bank-payment-initiation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/secure-trust-bank-payment-initiation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/secure-trust-bank/overlays/secure-trust-bank-confirmation-of-funds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/secure-trust-bank-confirmation-of-funds-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/secure-trust-bank/agentic-access/secure-trust-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/secure-trust-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/secure-trust-bank/security/secure-trust-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secure-trust-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/secure-trust-bank/scopes/secure-trust-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/secure-trust-bank-scopes.yml
- group: auth
  href: https://artifacts.apis.io/secure-trust-bank/authentication/secure-trust-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/secure-trust-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/secure-trust-bank/conventions/secure-trust-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/secure-trust-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/secure-trust-bank/conventions/secure-trust-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/secure-trust-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/secure-trust-bank/errors/secure-trust-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/secure-trust-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/secure-trust-bank/conformance/secure-trust-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secure-trust-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/secure-trust-bank/lifecycle/secure-trust-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/secure-trust-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://standards.openbanking.org.uk/
- group: design
  href: https://artifacts.apis.io/secure-trust-bank/data-model/secure-trust-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/secure-trust-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/secure-trust-bank/mcp/secure-trust-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/secure-trust-bank-mcp.yml
- group: build
  href: https://artifacts.apis.io/secure-trust-bank/mcp/secure-trust-bank-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/secure-trust-bank-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/secure-trust-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/secure-trust-bank/llms/secure-trust-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secure-trust-bank-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.securetrustbank.com/
- group: company
  title: ''
  type: About
  url: https://www.securetrustbank.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.securetrustbank.com/newsroom
- group: auth
  title: ''
  type: Security
  url: https://www.securetrustbank.com/security
- group: operate
  title: ''
  type: Support
  url: https://www.securetrustbank.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.securetrustbank.com/website-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.securetrustbank.com/privacy-statement
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/secure-trust-bank
- group: other
  title: ''
  type: OpenBankingStandard
  url: https://www.openbanking.org.uk/
- group: commercial
  href: https://artifacts.apis.io/secure-trust-bank/terms/secure-trust-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/secure-trust-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/secure-trust-bank/privacy/secure-trust-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/secure-trust-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/secure-trust-bank/compliance/secure-trust-bank-compliance.yml
  title: ''
  type: Attestations
  url: compliance/secure-trust-bank-compliance.yml
- group: other
  href: https://artifacts.apis.io/secure-trust-bank/eligibility/secure-trust-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/secure-trust-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/secure-trust-bank/data-license/secure-trust-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/secure-trust-bank-data-license.yml
created: '2026-07-23'
description: 'Secure Trust Bank PLC is an award-winning UK specialist bank, founded in 1952 in the West Midlands and headquartered in Solihull, providing savings accounts and specialist lending to over a million retail and business customers. It is a publicly listed company (London Stock Exchange: STB) rather than a mutual or building society, operating across Retail Finance (V12), Vehicle Finance, Real Estate Finance, Commercial Finance and personal Savings. It is authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA (FRN 204550). As a UK ASPSP under PSD2 and the CMA Open Banking framework, its account offerings sit against the Open Banking Implementation Entity (OBIE) standards - a public, unauthenticated Open Data reference surface (ATMs, branches, products) and the FAPI-secured Read/Write APIs for Account and Transaction Information, Payment Initiation and Confirmation of Funds. Secure Trust Bank is a specialist lender and not
  one of the nine CMA9-mandated banks; as of this review it publishes no public developer portal or bank-branded Open Banking developer host, so the API surfaces below reference the shared OBIE standard specifications the bank''s regulated products conform to, not proprietary Secure Trust Bank API contracts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Secure Trust Bank
nav: Providers
network: true
overview: 'Secure Trust Bank publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Account Access Consents API, Accounts API, ATM API, and 31 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Secure Trust Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Secure Trust Bank''s developer surface includes authentication, engineering blog, support, and 31 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Secure Trust Bank API Rules
  rule_count: 69
  severity_counts:
    error: 54
    hint: 0
    info: 8
    warn: 7
  slug: secure-trust-bank-rules
scopes:
- name: Secure Trust Bank Scopes
  scope_count: 3
  slug: secure-trust-bank-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 20.4
      score: 38.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.78
  coverage:
    artifact_dirs: 29
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 36.6
    discoverability: 69.6
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 34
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
    score: 38.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/secure-trust-bank/secure-trust-bank-2026-09-02T154718.png
security:
- kind: authentication
  name: Secure Trust Bank Authentication
  slug: secure-trust-bank-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Secure Trust Bank Domain Security
  slug: secure-trust-bank-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Confirm funds availability (CBPII)
  slug: secure-trust-bank-confirm-funds
  url: https://artifacts.apis.io/secure-trust-bank/skills/secure-trust-bank-confirm-funds.md
- name: Initiate a domestic payment (PIS)
  slug: secure-trust-bank-initiate-domestic-payment
  url: https://artifacts.apis.io/secure-trust-bank/skills/secure-trust-bank-initiate-domestic-payment.md
- name: Read account information with consent (AIS)
  slug: secure-trust-bank-read-account-information
  url: https://artifacts.apis.io/secure-trust-bank/skills/secure-trust-bank-read-account-information.md
slug: secure-trust-bank
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Payments
- Account Information
- Specialist Lender
- Savings
website: https://www.securetrustbank.com/
---
