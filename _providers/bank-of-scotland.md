---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Bank of Scotland Agentic Access
  operation_count: 86
  slug: bank-of-scotland-agentic-access
  summary_line: 86 operations · 20 acting
api_count: 4
apis:
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Account Access Consents API from Bank of Scotland — 2 operation(s) for account access consents.
  name: Bank of Scotland Account Access Consents API
  slug: bank-of-scotland-account-access-consents-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Accounts API from Bank of Scotland — 2 operation(s) for accounts.
  name: Bank of Scotland Accounts API
  slug: bank-of-scotland-accounts-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: Bank of Scotland ATM API
  slug: bank-of-scotland-atm-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Balances API from Bank of Scotland — 2 operation(s) for balances.
  name: Bank of Scotland Balances API
  slug: bank-of-scotland-balances-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Business Current Account data
  name: Bank of Scotland BCA API
  slug: bank-of-scotland-bca-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Beneficiaries API from Bank of Scotland — 2 operation(s) for beneficiaries.
  name: Bank of Scotland Beneficiaries API
  slug: bank-of-scotland-beneficiaries-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: Bank of Scotland Branch API
  slug: bank-of-scotland-branch-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Commercial Credit Card data
  name: Bank of Scotland CCC API
  slug: bank-of-scotland-ccc-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Direct Debits API from Bank of Scotland — 2 operation(s) for direct debits.
  name: Bank of Scotland Direct Debits API
  slug: bank-of-scotland-direct-debits-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Payment Consents API from Bank of Scotland — 3 operation(s) for domestic payment consents.
  name: Bank of Scotland Domestic Payment Consents API
  slug: bank-of-scotland-domestic-payment-consents-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Payments API from Bank of Scotland — 3 operation(s) for domestic payments.
  name: Bank of Scotland Domestic Payments API
  slug: bank-of-scotland-domestic-payments-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Scheduled Payment Consents API from Bank of Scotland — 2 operation(s) for domestic scheduled payment consents.
  name: Bank of Scotland Domestic Scheduled Payment Consents API
  slug: bank-of-scotland-domestic-scheduled-payment-consents-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Scheduled Payments API from Bank of Scotland — 3 operation(s) for domestic scheduled payments.
  name: Bank of Scotland Domestic Scheduled Payments API
  slug: bank-of-scotland-domestic-scheduled-payments-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Standing Order Consents API from Bank of Scotland — 2 operation(s) for domestic standing order consents.
  name: Bank of Scotland Domestic Standing Order Consents API
  slug: bank-of-scotland-domestic-standing-order-consents-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Standing Orders API from Bank of Scotland — 3 operation(s) for domestic standing orders.
  name: Bank of Scotland Domestic Standing Orders API
  slug: bank-of-scotland-domestic-standing-orders-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The File Payment Consents API from Bank of Scotland — 3 operation(s) for file payment consents.
  name: Bank of Scotland File Payment Consents API
  slug: bank-of-scotland-file-payment-consents-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The File Payments API from Bank of Scotland — 4 operation(s) for file payments.
  name: Bank of Scotland File Payments API
  slug: bank-of-scotland-file-payments-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Funds Confirmation Consents API from Bank of Scotland — 2 operation(s) for funds confirmation consents.
  name: Bank of Scotland Funds Confirmation Consents API
  slug: bank-of-scotland-funds-confirmation-consents-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Funds Confirmations API from Bank of Scotland — 1 operation(s) for funds confirmations.
  name: Bank of Scotland Funds Confirmations API
  slug: bank-of-scotland-funds-confirmations-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The International Payment Consents API from Bank of Scotland — 3 operation(s) for international payment consents.
  name: Bank of Scotland International Payment Consents API
  slug: bank-of-scotland-international-payment-consents-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The International Payments API from Bank of Scotland — 3 operation(s) for international payments.
  name: Bank of Scotland International Payments API
  slug: bank-of-scotland-international-payments-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The International Scheduled Payments API from Bank of Scotland — 3 operation(s) for international scheduled payments.
  name: Bank of Scotland International Scheduled Payments API
  slug: bank-of-scotland-international-scheduled-payments-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The International Scheduled Payments Consents API from Bank of Scotland — 3 operation(s) for international scheduled payments consents.
  name: Bank of Scotland International Scheduled Payments Consents API
  slug: bank-of-scotland-international-scheduled-payments-consents-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The International Standing Orders API from Bank of Scotland — 3 operation(s) for international standing orders.
  name: Bank of Scotland International Standing Orders API
  slug: bank-of-scotland-international-standing-orders-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The International Standing Orders Consents API from Bank of Scotland — 2 operation(s) for international standing orders consents.
  name: Bank of Scotland International Standing Orders Consents API
  slug: bank-of-scotland-international-standing-orders-consents-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Offers API from Bank of Scotland — 2 operation(s) for offers.
  name: Bank of Scotland Offers API
  slug: bank-of-scotland-offers-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Parties API from Bank of Scotland — 3 operation(s) for parties.
  name: Bank of Scotland Parties API
  slug: bank-of-scotland-parties-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: Bank of Scotland PCA API
  slug: bank-of-scotland-pca-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Products API from Bank of Scotland — 2 operation(s) for products.
  name: Bank of Scotland Products API
  slug: bank-of-scotland-products-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Scheduled Payments API from Bank of Scotland — 2 operation(s) for scheduled payments.
  name: Bank of Scotland Scheduled Payments API
  slug: bank-of-scotland-scheduled-payments-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Unsecured SME Loan data
  name: Bank of Scotland SME API
  slug: bank-of-scotland-sme-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Standing Orders API from Bank of Scotland — 2 operation(s) for standing orders.
  name: Bank of Scotland Standing Orders API
  slug: bank-of-scotland-standing-orders-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Statements API from Bank of Scotland — 5 operation(s) for statements.
  name: Bank of Scotland Statements API
  slug: bank-of-scotland-statements-api
- baseURL: https://api.bankofscotland.co.uk/open-banking/v2.2
  baseurl_source: declared
  description: The Transactions API from Bank of Scotland — 2 operation(s) for transactions.
  name: Bank of Scotland Transactions API
  slug: bank-of-scotland-transactions-api
artifact_total: 63
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-opendata-swagger
common:
- group: agent
  href: https://artifacts.apis.io/bank-of-scotland/agentic-access/bank-of-scotland-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bank-of-scotland-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bank-of-scotland/rules/bank-of-scotland-rules.yml
  title: ''
  type: Spectral
  url: rules/bank-of-scotland-rules.yml
- group: design
  href: https://artifacts.apis.io/bank-of-scotland/json-ld/bank-of-scotland-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bank-of-scotland-context.jsonld
- group: design
  href: https://artifacts.apis.io/bank-of-scotland/vocabulary/bank-of-scotland-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bank-of-scotland-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/bank-of-scotland/lifecycle/bank-of-scotland-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bank-of-scotland-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/bank-of-scotland/hosts/bank-of-scotland-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bank-of-scotland-hosts.yml
- group: build
  href: https://artifacts.apis.io/bank-of-scotland/integrations/bank-of-scotland-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bank-of-scotland-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bank-of-scotland/vendors/bank-of-scotland-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bank-of-scotland-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bankofscotland.co.uk/blog/
- group: other
  href: https://artifacts.apis.io/bank-of-scotland/capabilities/bank-of-scotland-capability-edges.yml
  title: Bank of Scotland Business Capability Map
  type: X-CapabilityMap
  url: capabilities/bank-of-scotland-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bank-of-scotland/overlays/bank-of-scotland-opendata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bank-of-scotland-opendata-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bank-of-scotland/mcp/bank-of-scotland-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bank-of-scotland-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bank-of-scotland/skills/bank-of-scotland-find-branches-atms.md
  title: ''
  type: AgentSkill
  url: skills/bank-of-scotland-find-branches-atms.md
- group: other
  href: https://artifacts.apis.io/bank-of-scotland/overlays/bank-of-scotland-account-info-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bank-of-scotland-account-info-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bank-of-scotland/skills/bank-of-scotland-read-account-transactions.md
  title: ''
  type: AgentSkill
  url: skills/bank-of-scotland-read-account-transactions.md
- group: other
  href: https://artifacts.apis.io/bank-of-scotland/overlays/bank-of-scotland-payment-initiation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bank-of-scotland-payment-initiation-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bank-of-scotland/skills/bank-of-scotland-initiate-domestic-payment.md
  title: ''
  type: AgentSkill
  url: skills/bank-of-scotland-initiate-domestic-payment.md
- group: other
  href: https://artifacts.apis.io/bank-of-scotland/overlays/bank-of-scotland-confirmation-funds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bank-of-scotland-confirmation-funds-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bank-of-scotland/security/bank-of-scotland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-of-scotland-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-scotland/authentication/bank-of-scotland-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bank-of-scotland-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-scotland/scopes/bank-of-scotland-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bank-of-scotland-scopes.yml
- group: design
  href: https://artifacts.apis.io/bank-of-scotland/conventions/bank-of-scotland-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bank-of-scotland-conventions.yml
- group: design
  href: https://artifacts.apis.io/bank-of-scotland/conventions/bank-of-scotland-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bank-of-scotland-conventions.yml
- group: design
  href: https://artifacts.apis.io/bank-of-scotland/errors/bank-of-scotland-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bank-of-scotland-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bank-of-scotland/conformance/bank-of-scotland-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bank-of-scotland-conformance.yml
- group: design
  href: https://artifacts.apis.io/bank-of-scotland/lifecycle/bank-of-scotland-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bank-of-scotland-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bank-of-scotland/data-model/bank-of-scotland-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bank-of-scotland-data-model.yml
- group: start
  href: https://artifacts.apis.io/bank-of-scotland/sandbox/bank-of-scotland-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bank-of-scotland-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/bank-of-scotland/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.bankofscotland.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lloydsbanking.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bankofscotland.co.uk/aboutonline/security-and-privacy/open-banking-apis.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bank-of-scotland
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankofscotland.co.uk/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankofscotland.co.uk/legal/privacy.html
created: '2026-07-23'
description: Bank of Scotland is a UK high-street retail and commercial bank, founded in 1695 and headquartered in Edinburgh, and is one of the oldest banks in the United Kingdom. It is a wholly owned subsidiary brand of Lloyds Banking Group (alongside Lloyds Bank and Halifax), authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the PRA. As one of the nine mandated CMA9 account-providers, Bank of Scotland participates in the UK Open Banking regime under PSD2, publishing PUBLIC, unauthenticated Open Data reference APIs (ATMs, branches, personal and business current accounts, unsecured SME loans, and commercial credit cards) conformant to the Open Banking Implementation Entity (OBIE) Open Data Standard, plus the OBIE Read/Write API family - Account and Transaction Information (AIS), Payment Initiation (PIS), and Confirmation of Funds (CBPII) - secured with FAPI-grade OAuth2/OIDC, mutual-TLS client authentication, and PSD2 strong customer authentication,
  accessed through the Lloyds Banking Group developer platform after eIDAS/OBIE certificate onboarding.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: File
  property_count: 0
  slug: bank-of-scotland-file
- name: OBFundsConfirmationConsent1
  property_count: 1
  slug: bank-of-scotland-obfunds-confirmation-consent1
- name: OBFundsConfirmation1
  property_count: 1
  slug: bank-of-scotland-obfunds-confirmation1
- name: OBReadConsent1
  property_count: 2
  slug: bank-of-scotland-obread-consent1
- name: OBWriteDomesticConsent4
  property_count: 2
  slug: bank-of-scotland-obwrite-domestic-consent4
- name: OBWriteDomesticScheduledConsent4
  property_count: 2
  slug: bank-of-scotland-obwrite-domestic-scheduled-consent4
- name: OBWriteDomesticScheduled2
  property_count: 2
  slug: bank-of-scotland-obwrite-domestic-scheduled2
- name: OBWriteDomesticStandingOrderConsent5
  property_count: 2
  slug: bank-of-scotland-obwrite-domestic-standing-order-consent5
- name: OBWriteDomesticStandingOrder3
  property_count: 2
  slug: bank-of-scotland-obwrite-domestic-standing-order3
- name: OBWriteDomestic2
  property_count: 2
  slug: bank-of-scotland-obwrite-domestic2
- name: OBWriteFileConsent3
  property_count: 1
  slug: bank-of-scotland-obwrite-file-consent3
- name: OBWriteFile2
  property_count: 1
  slug: bank-of-scotland-obwrite-file2
- name: OBWriteInternationalConsent5
  property_count: 2
  slug: bank-of-scotland-obwrite-international-consent5
- name: OBWriteInternationalScheduledConsent5
  property_count: 2
  slug: bank-of-scotland-obwrite-international-scheduled-consent5
- name: OBWriteInternationalScheduled3
  property_count: 2
  slug: bank-of-scotland-obwrite-international-scheduled3
- name: OBWriteInternationalStandingOrderConsent6
  property_count: 2
  slug: bank-of-scotland-obwrite-international-standing-order-consent6
- name: OBWriteInternationalStandingOrder4
  property_count: 2
  slug: bank-of-scotland-obwrite-international-standing-order4
- name: OBWriteInternational3
  property_count: 2
  slug: bank-of-scotland-obwrite-international3
jsonld:
- class_count: 120
  name: Bank Of Scotland Context
  property_count: 124
  slug: bank-of-scotland-context
layout: provider
modified: '2026-10-06'
name: Bank of Scotland
nav: Providers
network: true
overview: 'Bank of Scotland publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Account Access Consents API, Accounts API, ATM API, and 31 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Bank of Scotland catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bank of Scotland''s developer surface includes engineering blog, authentication, sandbox, documentation, and 31 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Bank of Scotland API Rules
  rule_count: 75
  severity_counts:
    error: 60
    hint: 0
    info: 8
    warn: 7
  slug: bank-of-scotland-rules
scopes:
- name: Bank of Scotland Scopes
  scope_count: 3
  slug: bank-of-scotland-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 20.4
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.59
  coverage:
    artifact_dirs: 31
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 52.8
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
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: derived
    skills: unknown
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
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bank-of-scotland/bank-of-scotland-2026-07-25T202339.png
security:
- kind: authentication
  name: Bank of Scotland Authentication
  slug: bank-of-scotland-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Bank of Scotland Domain Security
  slug: bank-of-scotland-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: find-bank-of-scotland-branches-and-atms
  slug: bank-of-scotland-find-branches-atms
  url: https://artifacts.apis.io/bank-of-scotland/skills/bank-of-scotland-find-branches-atms.md
- name: initiate-a-bank-of-scotland-domestic-payment-pis
  slug: bank-of-scotland-initiate-domestic-payment
  url: https://artifacts.apis.io/bank-of-scotland/skills/bank-of-scotland-initiate-domestic-payment.md
- name: read-bank-of-scotland-account-transactions-ais
  slug: bank-of-scotland-read-account-transactions
  url: https://artifacts.apis.io/bank-of-scotland/skills/bank-of-scotland-read-account-transactions.md
- name: list-branches
  slug: list-branches
  url: https://artifacts.apis.io/bank-of-scotland/skills/list-branches.md
slug: bank-of-scotland
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- CMA9
- United Kingdom
- Payments
- Account Information
- Open Data
website: https://www.bankofscotland.co.uk/
---
