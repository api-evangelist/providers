---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 2
  name: Chase Agentic Access
  operation_count: 23
  slug: chase-agentic-access
  summary_line: 23 operations · 10 acting · 2 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.chase.com/loyalty/rewards-balance
  baseurl_source: declared
  description: API that allows merchant and partner systems to retrieve a Chase cardholder's current rewards points balance for use in loyalty experiences and Pay with Points checkouts.
  name: Chase Rewards Balance API
  phrasing_intents:
  - id: getRewardsBalance
    intent: Get a cardholder's rewards balance
    question: How many Chase Ultimate Rewards points does a cardholder have?
  phrasing_ops: 1
  slug: rewards-balance-api
- baseURL: https://api.chase.com/aggregation/fdx
  baseurl_source: declared
  description: The Accounts API from Chase — 2 operation(s) for accounts.
  name: Chase Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List the accounts I can access
    question: Which of my accounts can I see?
  - id: getAccount
    intent: Get details of one account
    question: What are the details of a specific account?
  phrasing_ops: 2
  slug: chase-accounts-api
- baseURL: https://api.chase.com/aggregation/consent
  baseurl_source: contract
  description: The Consents API from Chase — 2 operation(s) for consents.
  name: Chase Consents API
  phrasing_intents:
  - id: createConsent
    intent: Request a new data sharing consent
    question: How do I ask a user to share their account data with a data recipient?
  - id: listConsents
    intent: List user consent records
    question: Which data sharing consents have users given?
  - id: getConsent
    intent: Get a consent record
    question: What permissions and status does a specific consent have?
  - id: revokeConsent
    intent: Revoke a consent
    question: How do I revoke a user's consent to share their account data?
  phrasing_ops: 4
  slug: chase-consents-api
- baseURL: https://api.chase.com/aggregation/fdx
  baseurl_source: declared
  description: The Customers API from Chase — 1 operation(s) for customers.
  name: Chase Customers API
  phrasing_intents:
  - id: getCurrentCustomer
    intent: Get the current authenticated customer
    question: Who am I logged in as on the Chase customer API?
  phrasing_ops: 1
  slug: chase-customers-api
- baseURL: https://api.chase.com/loyalty/pay-with-points/enrollment
  baseurl_source: contract
  description: The Enrollments API from Chase — 2 operation(s) for enrollments.
  name: Chase Enrollments API
  phrasing_intents:
  - id: createEnrollment
    intent: Enroll a card in Pay with Points
    question: How do I enroll a card so points can be redeemed on it?
  - id: getEnrollment
    intent: Get a Pay with Points enrollment
    question: What are the details of a Pay with Points enrollment?
  - id: revokeEnrollment
    intent: Revoke a Pay with Points enrollment
    question: How do I stop points being redeemed on a card?
  phrasing_ops: 3
  slug: chase-enrollments-api
- baseURL: https://api.chase.com/loyalty/merchant-relationship-manager
  baseurl_source: contract
  description: The Merchants API from Chase — 2 operation(s) for merchants.
  name: Chase Merchants API
  phrasing_intents:
  - id: createMerchant
    intent: Onboard a new loyalty merchant
    question: How do I onboard a new merchant for Pay with Points and Rewards Balance?
  - id: listMerchants
    intent: List loyalty merchants
    question: Which merchants are onboarded to Pay with Points and Rewards Balance?
  - id: getMerchant
    intent: Get a loyalty merchant
    question: What details are stored for one loyalty merchant?
  - id: updateMerchant
    intent: Update a loyalty merchant
    question: Can I change a merchant's details after onboarding?
  phrasing_ops: 4
  slug: chase-merchants-api
- baseURL: https://api.chase.com/loyalty/pay-with-points/orders
  baseurl_source: contract
  description: The Orders API from Chase — 4 operation(s) for orders.
  name: Chase Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create a Pay with Points order
    question: How do I redeem Ultimate Rewards points against a customer's purchase?
  - id: getOrder
    intent: Get a Pay with Points order
    question: What is the status of a Pay with Points order?
  - id: captureOrder
    intent: Capture a Pay with Points order
    question: How do I capture a Pay with Points order after it's created?
  - id: reverseOrder
    intent: Reverse a Pay with Points order
    question: How do I reverse a Pay with Points order?
  phrasing_ops: 4
  slug: chase-orders-api
- baseURL: https://api.chase.com/loyalty/pay-with-points/orders
  baseurl_source: contract
  description: The Refunds API from Chase — 1 operation(s) for refunds.
  name: Chase Refunds API
  phrasing_intents:
  - id: refundOrder
    intent: Refund a Pay with Points order
    question: How do I refund a customer's purchase paid with Ultimate Rewards points?
  phrasing_ops: 1
  slug: chase-refunds-api
- baseURL: https://api.chase.com/aggregation/fdx
  baseurl_source: declared
  description: The Statements API from Chase — 1 operation(s) for statements.
  name: Chase Statements API
  phrasing_intents:
  - id: listStatements
    intent: List an account's statements
    question: What statements have been issued for an account?
  phrasing_ops: 1
  slug: chase-statements-api
- baseURL: https://api.chase.com/aggregation/fdx
  baseurl_source: declared
  description: The Tax Forms API from Chase — 1 operation(s) for tax forms.
  name: Chase Tax Forms API
  phrasing_intents:
  - id: listTaxForms
    intent: List an account's tax forms
    question: What tax forms have been issued to a customer's account?
  phrasing_ops: 1
  slug: chase-tax-forms-api
- baseURL: https://api.chase.com/aggregation/fdx
  baseurl_source: declared
  description: The Transactions API from Chase — 1 operation(s) for transactions.
  name: Chase Transactions API
  phrasing_intents:
  - id: listAccountTransactions
    intent: List transactions for an account
    question: How do I see all the transactions on a Chase account?
  phrasing_ops: 1
  slug: chase-transactions-api
artifact_total: 44
collections:
- collection_type: open
  name: Chase Account Aggregation User Consent API
  slug: open-chase-account-aggregation-user-consent-api
- collection_type: open
  name: Chase Account and Customer Information API
  slug: open-chase-account-and-customer-information-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts API
  slug: open-chase-accounts-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts Consents API
  slug: open-chase-consents-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts Customers API
  slug: open-chase-customers-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts Enrollments API
  slug: open-chase-enrollments-api
- collection_type: open
  name: Chase Loyalty Pay with Points Enrollment Service API
  slug: open-chase-loyalty-pay-with-points-enrollment-service-api
- collection_type: open
  name: Chase Loyalty Pay with Points Order Service API
  slug: open-chase-loyalty-pay-with-points-order-service-api
- collection_type: open
  name: Chase Loyalty PCI Merchant Relationship Manager API
  slug: open-chase-loyalty-pci-merchant-relationship-manager-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts Merchants API
  slug: open-chase-merchants-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts Orders API
  slug: open-chase-orders-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts Refunds API
  slug: open-chase-refunds-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts Rewards Balance API
  slug: open-chase-rewards-balance-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts Statements API
  slug: open-chase-statements-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts Tax Forms API
  slug: open-chase-tax-forms-api
- collection_type: open
  name: Chase Account Aggregation User Consent Accounts Transactions API
  slug: open-chase-transactions-api
common:
- group: design
  href: https://artifacts.apis.io/chase/rules/chase-rules.yml
  title: ''
  type: Spectral
  url: rules/chase-rules.yml
- group: design
  href: https://artifacts.apis.io/chase/rules/chase-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/chase-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/chase/vocabulary/chase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chase-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chase/conformance/chase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chase-conformance.yml
- group: other
  href: https://artifacts.apis.io/chase/overlays/chase-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chase-accounts-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/chase/hosts/chase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chase-hosts.yml
- group: build
  href: https://artifacts.apis.io/chase/integrations/chase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chase-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chase/vendors/chase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chase-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.chase.com/digital/resources/privacy-security/security/report-fraud
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chase.com/business/education/pricing-calculator
- group: other
  title: ''
  type: Leadership
  url: https://www.chase.com/personal/checking/private-client/team
- group: start
  title: ''
  type: GettingStarted
  url: https://www.chase.com/business/payments/get-started
- group: commercial
  href: https://artifacts.apis.io/chase/plans/chase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chase/rate-limits/chase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chase/finops/chase-finops.yml
  title: ''
  type: FinOps
  url: finops/chase-finops.yml
- group: other
  href: https://artifacts.apis.io/chase/capabilities/chase-capability-edges.yml
  title: Chase Business Capability Map
  type: CapabilityMap
  url: capabilities/chase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chase/agentic-access/chase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chase/security/chase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chase/authentication/chase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chase-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chase/scopes/chase-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chase-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jpmorganchase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chase
- group: company
  title: ''
  type: Website
  url: https://www.chase.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.chase.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.chase.com/
- group: start
  title: ''
  type: Demo
  url: https://apidemo.chase.com/
- group: operate
  title: ''
  type: FAQ
  url: https://developer.chase.com/support/faqs
- group: other
  title: ''
  type: Glossary
  url: https://developer.chase.com/support/glossary/
- group: operate
  title: ''
  type: Support
  url: https://developer.chase.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.chase.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chase.com/digital/resources/privacy-security
- group: design
  href: https://artifacts.apis.io/chase/json-ld/chase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chase-context.jsonld
- group: docs
  href: https://artifacts.apis.io/chase/json-schema/chase-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/chase-account-schema.json
- group: docs
  href: https://artifacts.apis.io/chase/json-schema/chase-rewards-balance-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/chase-rewards-balance-schema.json
- group: design
  href: https://artifacts.apis.io/chase/spectral/chase-spectral.yml
  title: ''
  type: Spectral
  url: spectral/chase-spectral.yml
- group: commercial
  href: https://artifacts.apis.io/chase/terms/chase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chase/privacy/chase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chase/eligibility/chase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chase/ai-preferences/chase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chase/data-license/chase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chase-data-license.yml
created: '2025-02-21'
description: JPMorgan Chase Bank, N.A. is a leading US financial institution providing consumer and commercial banking, credit cards, mortgages, and merchant services. The Chase Developer Portal exposes APIs for FDX-aligned account aggregation, customer consent, rewards balances, and the Loyalty Pay with Points platform that lets enrolled merchants and partners enable customers to redeem Ultimate Rewards points at checkout.
finops:
- has_sources: true
  method: generated
  name: Chase Finops
  primary_unit: ''
  service_category: Financial Services / Banking
  slug: chase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chase.png
json_schemas:
- name: Chase FDX Account
  property_count: 9
  slug: chase-account
- name: Chase Rewards Balance
  property_count: 4
  slug: chase-rewards-balance
json_structures:
- name: Chase Structure
  property_count: 0
  slug: chase-structure
jsonld:
- class_count: 0
  name: Chase Context
  property_count: 5
  slug: chase-context
layout: provider
modified: '2026-05-19'
name: Chase
nav: Providers
network: true
overview: 'Chase publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Rewards Balance API, Accounts API, Consents API, and 8 more. Tagged areas include Account Aggregation, Banking, Consent, Credit Cards, and FDX.


  The Chase catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Chase''s developer surface includes pricing, getting-started guide, authentication, developer portal, FAQ, support, and 35 more developer resources.'
plans:
- name: Chase Plans Pricing
  plan_count: 2
  slug: chase-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Chase Rate Limits
  slug: chase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Chase — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: chase-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Chase API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 2
  slug: chase-rules
scopes:
- name: Chase Scopes
  scope_count: 11
  slug: chase-scopes
  summary_line: 11 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 20.4
      score: 33.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.44
  coverage:
    artifact_dirs: 34
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 51.7
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chase/chase-2026-06-20T174235.png
security:
- kind: authentication
  name: Chase Authentication
  slug: chase-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Chase Domain Security
  slug: chase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: chase-consent-management
  slug: chase-consent-management
  url: https://artifacts.apis.io/chase/skills/chase-consent-management.md
- name: chase-enroll-card
  slug: chase-enroll-card
  url: https://artifacts.apis.io/chase/skills/chase-enroll-card.md
- name: chase-onboard-merchant
  slug: chase-onboard-merchant
  url: https://artifacts.apis.io/chase/skills/chase-onboard-merchant.md
- name: chase-orders-create-capture-get
  slug: chase-orders-create-capture-get
  url: https://artifacts.apis.io/chase/skills/chase-orders-create-capture-get.md
slug: chase
tags:
- Account Aggregation
- Banking
- Consent
- Credit Cards
- FDX
- Financial Services
- Loyalty
- Open Banking
- Pay with Points
- Rewards
- Consumer Banking
website: https://www.chase.com/
---
