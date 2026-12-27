---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: UK Open Banking Agentic Access
  operation_count: 101
  slug: open-banking-uk-agentic-access
  summary_line: 101 operations · 31 acting
api_count: 7
apis:
- description: Public-facing APIs enabling third-party developers to access standardized open data published by Account Servicing Payment Service Providers, including ATM locations, branch locations, personal curren
  name: UK Open Banking Open Data API
  slug: uk-open-banking-open-data-api
- description: Allows TPPs to dynamically register as OAuth clients with ASPSPs by submitting Software Statement Assertions issued by the Open Banking Directory. Supports client creation, retrieval, update, and dele
  name: UK Open Banking Dynamic Client Registration API
  slug: uk-open-banking-dynamic-client-registration-api
- description: Technical API describing the Open Banking Directory, including participant registration, Software Statement management, and service discovery for TPPs and ASPSPs operating within the UK Open Banking e
  name: UK Open Banking Directory API
  slug: uk-open-banking-directory-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Account Access Consents API from UK Open Banking — 2 operation(s) for account access consents.
  name: UK Open Banking Account Access Consents API
  slug: open-banking-uk-account-access-consents-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Accounts API from UK Open Banking — 2 operation(s) for accounts.
  name: UK Open Banking Accounts API
  slug: open-banking-uk-accounts-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: UK Open Banking ATM API
  slug: open-banking-uk-atm-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Balances API from UK Open Banking — 2 operation(s) for balances.
  name: UK Open Banking Balances API
  slug: open-banking-uk-balances-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: Endpoint for getting Business Current Account data
  name: UK Open Banking BCA API
  slug: open-banking-uk-bca-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Beneficiaries API from UK Open Banking — 2 operation(s) for beneficiaries.
  name: UK Open Banking Beneficiaries API
  slug: open-banking-uk-beneficiaries-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: UK Open Banking Branch API
  slug: open-banking-uk-branch-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: Endpoint for getting Commercial Credit Card data
  name: UK Open Banking CCC API
  slug: open-banking-uk-ccc-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Direct Debits API from UK Open Banking — 2 operation(s) for direct debits.
  name: UK Open Banking Direct Debits API
  slug: open-banking-uk-direct-debits-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Domestic Payment Consents API from UK Open Banking — 3 operation(s) for domestic payment consents.
  name: UK Open Banking Domestic Payment Consents API
  slug: open-banking-uk-domestic-payment-consents-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Domestic Payments API from UK Open Banking — 3 operation(s) for domestic payments.
  name: UK Open Banking Domestic Payments API
  slug: open-banking-uk-domestic-payments-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Domestic Scheduled Payment Consents API from UK Open Banking — 2 operation(s) for domestic scheduled payment consents.
  name: UK Open Banking Domestic Scheduled Payment Consents API
  slug: open-banking-uk-domestic-scheduled-payment-consents-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Domestic Scheduled Payments API from UK Open Banking — 3 operation(s) for domestic scheduled payments.
  name: UK Open Banking Domestic Scheduled Payments API
  slug: open-banking-uk-domestic-scheduled-payments-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Domestic Standing Order Consents API from UK Open Banking — 2 operation(s) for domestic standing order consents.
  name: UK Open Banking Domestic Standing Order Consents API
  slug: open-banking-uk-domestic-standing-order-consents-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Domestic Standing Orders API from UK Open Banking — 3 operation(s) for domestic standing orders.
  name: UK Open Banking Domestic Standing Orders API
  slug: open-banking-uk-domestic-standing-orders-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Domestic VRP Consents API from UK Open Banking — 3 operation(s) for domestic vrp consents.
  name: UK Open Banking Domestic VRP Consents API
  slug: open-banking-uk-domestic-vrp-consents-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Domestic VRPs API from UK Open Banking — 3 operation(s) for domestic vrps.
  name: UK Open Banking Domestic VRPs API
  slug: open-banking-uk-domestic-vrps-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Event Notification API from UK Open Banking — 1 operation(s) for event notification.
  name: UK Open Banking Event Notification API
  slug: open-banking-uk-event-notification-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Event Subscriptions API from UK Open Banking — 2 operation(s) for event subscriptions.
  name: UK Open Banking Event Subscriptions API
  slug: open-banking-uk-event-subscriptions-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Events API from UK Open Banking — 1 operation(s) for events.
  name: UK Open Banking Events API
  slug: open-banking-uk-events-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The File Payment Consents API from UK Open Banking — 3 operation(s) for file payment consents.
  name: UK Open Banking File Payment Consents API
  slug: open-banking-uk-file-payment-consents-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The File Payments API from UK Open Banking — 4 operation(s) for file payments.
  name: UK Open Banking File Payments API
  slug: open-banking-uk-file-payments-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Funds Confirmation Consents API from UK Open Banking — 2 operation(s) for funds confirmation consents.
  name: UK Open Banking Funds Confirmation Consents API
  slug: open-banking-uk-funds-confirmation-consents-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Funds Confirmations API from UK Open Banking — 1 operation(s) for funds confirmations.
  name: UK Open Banking Funds Confirmations API
  slug: open-banking-uk-funds-confirmations-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The International Payment Consents API from UK Open Banking — 3 operation(s) for international payment consents.
  name: UK Open Banking International Payment Consents API
  slug: open-banking-uk-international-payment-consents-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The International Payments API from UK Open Banking — 3 operation(s) for international payments.
  name: UK Open Banking International Payments API
  slug: open-banking-uk-international-payments-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The International Scheduled Payments API from UK Open Banking — 3 operation(s) for international scheduled payments.
  name: UK Open Banking International Scheduled Payments API
  slug: open-banking-uk-international-scheduled-payments-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The International Scheduled Payments Consents API from UK Open Banking — 3 operation(s) for international scheduled payments consents.
  name: UK Open Banking International Scheduled Payments Consents API
  slug: open-banking-uk-international-scheduled-payments-consents-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The International Standing Orders API from UK Open Banking — 3 operation(s) for international standing orders.
  name: UK Open Banking International Standing Orders API
  slug: open-banking-uk-international-standing-orders-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The International Standing Orders Consents API from UK Open Banking — 2 operation(s) for international standing orders consents.
  name: UK Open Banking International Standing Orders Consents API
  slug: open-banking-uk-international-standing-orders-consents-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Offers API from UK Open Banking — 2 operation(s) for offers.
  name: UK Open Banking Offers API
  slug: open-banking-uk-offers-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Parties API from UK Open Banking — 3 operation(s) for parties.
  name: UK Open Banking Parties API
  slug: open-banking-uk-parties-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: UK Open Banking PCA API
  slug: open-banking-uk-pca-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Products API from UK Open Banking — 2 operation(s) for products.
  name: UK Open Banking Products API
  slug: open-banking-uk-products-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Scheduled Payments API from UK Open Banking — 2 operation(s) for scheduled payments.
  name: UK Open Banking Scheduled Payments API
  slug: open-banking-uk-scheduled-payments-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: Endpoint for getting Unsecured SME Loan data
  name: UK Open Banking SME API
  slug: open-banking-uk-sme-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Standing Orders API from UK Open Banking — 2 operation(s) for standing orders.
  name: UK Open Banking Standing Orders API
  slug: open-banking-uk-standing-orders-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Statements API from UK Open Banking — 5 operation(s) for statements.
  name: UK Open Banking Statements API
  slug: open-banking-uk-statements-api
- baseURL: https://{aspsp-host}/open-banking/v4.0
  baseurl_source: declared
  description: The Transactions API from UK Open Banking — 2 operation(s) for transactions.
  name: UK Open Banking Transactions API
  slug: open-banking-uk-transactions-api
artifact_total: 102
collections:
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents API
  slug: open-open-banking-uk-account-access-consents-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Accounts API
  slug: open-open-banking-uk-accounts-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents ATM API
  slug: open-open-banking-uk-atm-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Balances API
  slug: open-open-banking-uk-balances-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents BCA API
  slug: open-open-banking-uk-bca-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Beneficiaries API
  slug: open-open-banking-uk-beneficiaries-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Branch API
  slug: open-open-banking-uk-branch-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents CCC API
  slug: open-open-banking-uk-ccc-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Direct Debits API
  slug: open-open-banking-uk-direct-debits-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Domestic Payment Consents API
  slug: open-open-banking-uk-domestic-payment-consents-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Domestic Payments API
  slug: open-open-banking-uk-domestic-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Domestic Scheduled Payment Consents API
  slug: open-open-banking-uk-domestic-scheduled-payment-consents-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Domestic Scheduled Payments API
  slug: open-open-banking-uk-domestic-scheduled-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Domestic Standing Order Consents API
  slug: open-open-banking-uk-domestic-standing-order-consents-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Domestic Standing Orders API
  slug: open-open-banking-uk-domestic-standing-orders-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Domestic VRP Consents API
  slug: open-open-banking-uk-domestic-vrp-consents-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Domestic VRPs API
  slug: open-open-banking-uk-domestic-vrps-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Event Notification API
  slug: open-open-banking-uk-event-notification-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Event Subscriptions API
  slug: open-open-banking-uk-event-subscriptions-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Events API
  slug: open-open-banking-uk-events-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents File Payment Consents API
  slug: open-open-banking-uk-file-payment-consents-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents File Payments API
  slug: open-open-banking-uk-file-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Funds Confirmation Consents API
  slug: open-open-banking-uk-funds-confirmation-consents-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Funds Confirmations API
  slug: open-open-banking-uk-funds-confirmations-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents International Payment Consents API
  slug: open-open-banking-uk-international-payment-consents-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents International Payments API
  slug: open-open-banking-uk-international-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents International Scheduled Payments API
  slug: open-open-banking-uk-international-scheduled-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents International Scheduled Payments Consents API
  slug: open-open-banking-uk-international-scheduled-payments-consents-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents International Standing Orders API
  slug: open-open-banking-uk-international-standing-orders-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents International Standing Orders Consents API
  slug: open-open-banking-uk-international-standing-orders-consents-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Offers API
  slug: open-open-banking-uk-offers-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Parties API
  slug: open-open-banking-uk-parties-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents PCA API
  slug: open-open-banking-uk-pca-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Products API
  slug: open-open-banking-uk-products-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Scheduled Payments API
  slug: open-open-banking-uk-scheduled-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents SME API
  slug: open-open-banking-uk-sme-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Standing Orders API
  slug: open-open-banking-uk-standing-orders-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Statements API
  slug: open-open-banking-uk-statements-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Consents Transactions API
  slug: open-open-banking-uk-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/open-banking-uk/capabilities/open-banking-uk-capability-edges.yml
  title: UK Open Banking Business Capability Map
  type: CapabilityMap
  url: capabilities/open-banking-uk-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/OpenBankingUK/opendata-api-spec-compiled/issues
- group: agent
  href: https://artifacts.apis.io/open-banking-uk/agentic-access/open-banking-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-banking-uk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-banking-uk/security/open-banking-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-banking-uk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/open-banking-uk/authentication/open-banking-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-banking-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/open-banking-uk/scopes/open-banking-uk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/open-banking-uk-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.openbanking.org.uk/
- group: other
  title: ''
  type: Standards
  url: https://standards.openbanking.org.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openbanking.atlassian.net/wiki/spaces/DZ/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenBankingUK
- group: other
  title: ''
  type: APIPerformance
  url: https://www.openbanking.org.uk/api-performance/
- group: company
  title: ''
  type: Blog
  url: https://www.openbanking.org.uk/news/blog/
- group: company
  title: ''
  type: News
  url: https://www.openbanking.org.uk/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openbanking.org.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openbanking.org.uk/privacy-policy/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/open-banking-uk/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/open-banking-uk/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/open-banking-uk/refs/heads/main/finops/finops.yml
- group: commercial
  href: https://artifacts.apis.io/open-banking-uk/terms/open-banking-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/open-banking-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/open-banking-uk/privacy/open-banking-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/open-banking-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/open-banking-uk/eligibility/open-banking-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/open-banking-uk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/open-banking-uk/data-license/open-banking-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/open-banking-uk-data-license.yml
created: '2026-06-13'
description: UK Open Banking standard with REST APIs for account and transaction data, payment initiation, variable recurring payments, and confirmation of funds for regulated financial services. Governed by the Open Banking Implementation Entity (OBIE) and overseen by the FCA and PSR under PSD2 and the CMA Order.
examples:
- key_count: 5
  name: Account Info Examples
  slug: account-info-examples
- key_count: 5
  name: Confirmation Funds Examples
  slug: confirmation-funds-examples
- key_count: 5
  name: Event Notifications Examples
  slug: event-notifications-examples
- key_count: 5
  name: Events Examples
  slug: events-examples
- key_count: 5
  name: Payment Initiation Examples
  slug: payment-initiation-examples
- key_count: 5
  name: Vrp Examples
  slug: vrp-examples
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-banking-uk.png
json_schemas:
- name: Account and Transaction API Specification
  property_count: 0
  slug: account-info
- name: Confirmation of Funds API Specification
  property_count: 0
  slug: confirmation-funds
- name: Event Notification API Specification - TPP Endpoints
  property_count: 0
  slug: event-notifications
- name: Events API Specification - ASPSP Endpoints
  property_count: 0
  slug: events
- name: Payment Initiation API
  property_count: 0
  slug: payment-initiation
- name: OBL VRP Profile
  property_count: 0
  slug: vrp
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-13'
name: UK Open Banking
nav: Providers
network: true
overview: 'UK Open Banking publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Account Access Consents API, Accounts API, ATM API, and 39 more. Tagged areas include Open Banking, Financial Services, Payments, Account Information, and PSD2.


  The UK Open Banking catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UK Open Banking''s developer surface includes authentication, engineering blog, product news, and 19 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 38
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: UK Open Banking — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: open-banking-uk-jsonschema-spectral-rules
scopes:
- name: UK Open Banking Scopes
  scope_count: 3
  slug: open-banking-uk-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 20.4
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.14
  coverage:
    artifact_dirs: 25
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 9.8
    contract_quality: 63.4
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 89.7
      total: 39
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/open-banking-uk/open-banking-uk-2026-06-20T190729.png
security:
- kind: authentication
  name: UK Open Banking Authentication
  slug: open-banking-uk-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: UK Open Banking Domain Security
  slug: open-banking-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: open-banking-uk
tags:
- Open Banking
- Financial Services
- Payments
- Account Information
- PSD2
- United Kingdom
- Banking
- Fintech
- Regulated
website: https://www.openbanking.org.uk/
---
