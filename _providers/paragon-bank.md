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
  name: Paragon Bank Agentic Access
  operation_count: 86
  slug: paragon-bank-agentic-access
  summary_line: 86 operations · 20 acting
api_count: 4
apis:
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Account Access Consents API from Paragon Bank — 2 operation(s) for account access consents.
  name: Paragon Bank Account Access Consents API
  slug: paragon-bank-account-access-consents-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Accounts API from Paragon Bank — 2 operation(s) for accounts.
  name: Paragon Bank Accounts API
  slug: paragon-bank-accounts-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting ATM data
  name: Paragon Bank ATM API
  slug: paragon-bank-atm-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Balances API from Paragon Bank — 2 operation(s) for balances.
  name: Paragon Bank Balances API
  slug: paragon-bank-balances-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Business Current Account data
  name: Paragon Bank BCA API
  slug: paragon-bank-bca-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Beneficiaries API from Paragon Bank — 2 operation(s) for beneficiaries.
  name: Paragon Bank Beneficiaries API
  slug: paragon-bank-beneficiaries-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Branch data
  name: Paragon Bank Branch API
  slug: paragon-bank-branch-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Commercial Credit Card data
  name: Paragon Bank CCC API
  slug: paragon-bank-ccc-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Direct Debits API from Paragon Bank — 2 operation(s) for direct debits.
  name: Paragon Bank Direct Debits API
  slug: paragon-bank-direct-debits-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Payment Consents API from Paragon Bank — 3 operation(s) for domestic payment consents.
  name: Paragon Bank Domestic Payment Consents API
  slug: paragon-bank-domestic-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Payments API from Paragon Bank — 3 operation(s) for domestic payments.
  name: Paragon Bank Domestic Payments API
  slug: paragon-bank-domestic-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Scheduled Payment Consents API from Paragon Bank — 2 operation(s) for domestic scheduled payment consents.
  name: Paragon Bank Domestic Scheduled Payment Consents API
  slug: paragon-bank-domestic-scheduled-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Scheduled Payments API from Paragon Bank — 3 operation(s) for domestic scheduled payments.
  name: Paragon Bank Domestic Scheduled Payments API
  slug: paragon-bank-domestic-scheduled-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Standing Order Consents API from Paragon Bank — 2 operation(s) for domestic standing order consents.
  name: Paragon Bank Domestic Standing Order Consents API
  slug: paragon-bank-domestic-standing-order-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The Domestic Standing Orders API from Paragon Bank — 3 operation(s) for domestic standing orders.
  name: Paragon Bank Domestic Standing Orders API
  slug: paragon-bank-domestic-standing-orders-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The File Payment Consents API from Paragon Bank — 3 operation(s) for file payment consents.
  name: Paragon Bank File Payment Consents API
  slug: paragon-bank-file-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The File Payments API from Paragon Bank — 4 operation(s) for file payments.
  name: Paragon Bank File Payments API
  slug: paragon-bank-file-payments-api
- baseURL: /open-banking/v4.0/cbpii
  baseurl_source: spec
  description: The Funds Confirmation Consents API from Paragon Bank — 2 operation(s) for funds confirmation consents.
  name: Paragon Bank Funds Confirmation Consents API
  slug: paragon-bank-funds-confirmation-consents-api
- baseURL: /open-banking/v4.0/cbpii
  baseurl_source: spec
  description: The Funds Confirmations API from Paragon Bank — 1 operation(s) for funds confirmations.
  name: Paragon Bank Funds Confirmations API
  slug: paragon-bank-funds-confirmations-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Payment Consents API from Paragon Bank — 3 operation(s) for international payment consents.
  name: Paragon Bank International Payment Consents API
  slug: paragon-bank-international-payment-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Payments API from Paragon Bank — 3 operation(s) for international payments.
  name: Paragon Bank International Payments API
  slug: paragon-bank-international-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Scheduled Payments API from Paragon Bank — 3 operation(s) for international scheduled payments.
  name: Paragon Bank International Scheduled Payments API
  slug: paragon-bank-international-scheduled-payments-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Scheduled Payments Consents API from Paragon Bank — 3 operation(s) for international scheduled payments consents.
  name: Paragon Bank International Scheduled Payments Consents API
  slug: paragon-bank-international-scheduled-payments-consents-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Standing Orders API from Paragon Bank — 3 operation(s) for international standing orders.
  name: Paragon Bank International Standing Orders API
  slug: paragon-bank-international-standing-orders-api
- baseURL: /open-banking/v4.0/pisp
  baseurl_source: spec
  description: The International Standing Orders Consents API from Paragon Bank — 2 operation(s) for international standing orders consents.
  name: Paragon Bank International Standing Orders Consents API
  slug: paragon-bank-international-standing-orders-consents-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Offers API from Paragon Bank — 2 operation(s) for offers.
  name: Paragon Bank Offers API
  slug: paragon-bank-offers-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Parties API from Paragon Bank — 3 operation(s) for parties.
  name: Paragon Bank Parties API
  slug: paragon-bank-parties-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Personal Current Account data
  name: Paragon Bank PCA API
  slug: paragon-bank-pca-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Products API from Paragon Bank — 2 operation(s) for products.
  name: Paragon Bank Products API
  slug: paragon-bank-products-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Scheduled Payments API from Paragon Bank — 2 operation(s) for scheduled payments.
  name: Paragon Bank Scheduled Payments API
  slug: paragon-bank-scheduled-payments-api
- baseURL: https://developer.openbanking.org.uk/reference-implementation/open-banking/v1.3
  baseurl_source: spec
  description: Endpoint for getting Unsecured SME Loan data
  name: Paragon Bank SME API
  slug: paragon-bank-sme-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Standing Orders API from Paragon Bank — 2 operation(s) for standing orders.
  name: Paragon Bank Standing Orders API
  slug: paragon-bank-standing-orders-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Statements API from Paragon Bank — 5 operation(s) for statements.
  name: Paragon Bank Statements API
  slug: paragon-bank-statements-api
- baseURL: /open-banking/v4.0/aisp
  baseurl_source: spec
  description: The Transactions API from Paragon Bank — 2 operation(s) for transactions.
  name: Paragon Bank Transactions API
  slug: paragon-bank-transactions-api
artifact_total: 44
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-opendata-standard
common:
- group: other
  href: https://artifacts.apis.io/paragon-bank/capabilities/paragon-bank-capability-edges.yml
  title: Paragon Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/paragon-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/paragon-bank/agentic-access/paragon-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paragon-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paragon-bank/security/paragon-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paragon-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paragon-bank/scopes/paragon-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paragon-bank-scopes.yml
- group: auth
  href: https://artifacts.apis.io/paragon-bank/authentication/paragon-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paragon-bank-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.paragonbank.co.uk/
- group: company
  title: ''
  type: About
  url: https://www.paragonbank.co.uk/who-we-are
- group: company
  title: Paragon Banking Group (parent)
  type: Website
  url: https://www.paragonbankinggroup.co.uk/
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/paragon-banking-group-plc
- group: operate
  title: ''
  type: Support
  url: https://www.paragonbank.co.uk/contact-us
- group: commercial
  title: Savings rates
  type: Pricing
  url: https://www.paragonbank.co.uk/savings
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paragonbank.co.uk/resources/paragonbank/documents/savings/general-terms-and-conditions
- group: design
  href: https://artifacts.apis.io/paragon-bank/errors/paragon-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paragon-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paragon-bank/conformance/paragon-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paragon-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/paragon-bank/conventions/paragon-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paragon-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/paragon-bank/conventions/paragon-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paragon-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/paragon-bank/lifecycle/paragon-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paragon-bank-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/paragon-bank/mcp/paragon-bank-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paragon-bank-mcp.yml
- group: build
  href: https://artifacts.apis.io/paragon-bank/mcp/paragon-bank-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/paragon-bank-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/paragon-bank/llms/paragon-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paragon-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/paragon-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/paragon-bank/overlays/paragon-bank-account-info-overlay.yaml
  title: Account Info overlay
  type: Overlay
  url: overlays/paragon-bank-account-info-overlay.yaml
- group: other
  href: https://artifacts.apis.io/paragon-bank/overlays/paragon-bank-payment-initiation-overlay.yaml
  title: Payment Initiation overlay
  type: Overlay
  url: overlays/paragon-bank-payment-initiation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/paragon-bank/overlays/paragon-bank-confirmation-funds-overlay.yaml
  title: Confirmation of Funds overlay
  type: Overlay
  url: overlays/paragon-bank-confirmation-funds-overlay.yaml
- group: other
  href: https://artifacts.apis.io/paragon-bank/overlays/paragon-bank-opendata-overlay.yaml
  title: Open Data overlay
  type: Overlay
  url: overlays/paragon-bank-opendata-overlay.yaml
created: '2026-07-23'
description: 'Paragon Bank PLC is a UK specialist lender and retail savings bank, the principal banking subsidiary of Paragon Banking Group PLC (LSE: PAG), a FTSE 250 company founded in 1985 and headquartered in Solihull, West Midlands. Authorised by the Prudential Regulation Authority and regulated by the Financial Conduct Authority and the Prudential Regulation Authority (Firm Reference Number 604551, company number 05390593), Paragon offers fixed-rate and easy-access savings accounts and cash ISAs alongside buy-to-let and residential mortgages, second-charge mortgages, development finance, motor finance, and asset and commercial lending. As a savings-and-lending institution rather than a personal current account provider, Paragon is not one of the CMA9 and publishes no public developer portal or Open Banking API surface of its own - its accounts are reachable to third parties only through account-information aggregators. This profile represents the UK Open Banking Implementation Entity
  (OBIE) standard - the PSD2 Open Data reference APIs and the FAPI-secured Read/Write family (Account and Transaction Information, Payment Initiation, Confirmation of Funds) - captured verbatim as the shared industry standard and clearly labelled as unverified for this bank; no Paragon-hosted endpoint was confirmed at profiling time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: ''
  name: Paragon Bank MCP Server
  slug: paragon-bank-mcp-yml
modified: '2026-07-23'
name: Paragon Bank
nav: Providers
network: true
overview: 'Paragon Bank publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Account Access Consents API, Accounts API, ATM API, and 31 more. Tagged areas include Financial Services, Banking, Savings, Mortgage, and Specialist Lender.


  The Paragon Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Paragon Bank''s developer surface includes authentication, support, pricing, and 22 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Paragon Bank API Rules
  rule_count: 69
  severity_counts:
    error: 54
    hint: 0
    info: 8
    warn: 7
  slug: paragon-bank-rules
scopes:
- name: Paragon Bank Scopes
  scope_count: 3
  slug: paragon-bank-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 20.4
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.86
  coverage:
    artifact_dirs: 22
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 34.3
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
  previous_composite: 32.9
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
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paragon-bank/paragon-bank-2026-10-11T192119.png
security:
- kind: authentication
  name: Paragon Bank Authentication
  slug: paragon-bank-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Paragon Bank Domain Security
  slug: paragon-bank-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Access customer account and transaction data (AIS)
  slug: paragon-bank-access-account-information
  url: https://artifacts.apis.io/paragon-bank/skills/paragon-bank-access-account-information.md
- name: Confirm available funds (CBPII)
  slug: paragon-bank-confirm-funds
  url: https://artifacts.apis.io/paragon-bank/skills/paragon-bank-confirm-funds.md
- name: Initiate a domestic payment (PIS)
  slug: paragon-bank-initiate-domestic-payment
  url: https://artifacts.apis.io/paragon-bank/skills/paragon-bank-initiate-domestic-payment.md
slug: paragon-bank
tags:
- Financial Services
- Banking
- Savings
- Mortgage
- Specialist Lender
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Account Information
website: https://www.paragonbank.co.uk/
---
