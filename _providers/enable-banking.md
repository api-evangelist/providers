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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Enable Banking Agentic Access
  operation_count: 14
  slug: enable-banking-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.enablebanking.com
  baseurl_source: declared
  description: The Accounts data API from Enable Banking — 4 operation(s) for accounts data.
  name: Enable Banking Accounts data API
  phrasing_intents:
  - id: get_account_accounts__account_id__details_get
    intent: Get a bank account's details
    question: What are the details of a specific bank account?
  - id: get_account_balances_accounts__account_id__balances_get
    intent: Get a bank account's balances
    question: What is the current balance of a bank account?
  - id: get_account_transactions_accounts__account_id__transactions_get
    intent: Get a bank account's transactions
    question: What transactions have been made on a bank account?
  - id: get_transaction_accounts__account_id__transactions__transaction_id__get
    intent: Get a bank transaction's details
    question: What are the details of a specific bank transaction?
  phrasing_ops: 4
  slug: enable-banking-accounts-data-api
- baseURL: https://api.enablebanking.com
  baseurl_source: declared
  description: The Misc API from Enable Banking — 2 operation(s) for misc.
  name: Enable Banking Misc API
  phrasing_intents:
  - id: get_aspsps_aspsps_get
    intent: List ASPSPs for payments
    question: Which ASPSPs support a given country and payment type?
  - id: get_application_application_get
    intent: Get the application behind a JWT key
    question: Which application is my JWT key ID associated with?
  phrasing_ops: 2
  slug: enable-banking-misc-api
- baseURL: https://api.enablebanking.com
  baseurl_source: declared
  description: The Payments API from Enable Banking — 3 operation(s) for payments.
  name: Enable Banking Payments API
  phrasing_intents:
  - id: create_payment_payments_post
    intent: Create a payment
    question: How do I send a payment through a bank account?
  - id: get_payment_payments__payment_id__get
    intent: Check a payment's status
    question: Has my payment been completed yet?
  - id: delete_payment_payments__payment_id__delete
    intent: Delete a finished or failed payment
    question: Can I remove a payment that failed or finished?
  - id: get_payment_transaction_payments__payment_id__transactions__transaction_id__get
    intent: Get one transaction in a payment
    question: What are the details of a single transaction inside a bulk payment?
  phrasing_ops: 4
  slug: enable-banking-payments-api
- baseURL: https://api.enablebanking.com
  baseurl_source: declared
  description: The User sessions API from Enable Banking — 3 operation(s) for user sessions.
  name: Enable Banking User sessions API
  phrasing_intents:
  - id: initialize_session_auth_post
    intent: Start a user authorization session
    question: How do I start a PSU's authorization session for a bank?
  - id: authorize_session_sessions_post
    intent: Complete a user authorization session
    question: How do I finish a PSU's authorization once they return from the bank?
  - id: get_session_sessions__session_id__get
    intent: Get a user session's data
    question: What data is stored for a user session I started?
  - id: delete_session_sessions__session_id__delete
    intent: Delete a user session
    question: How do I close a PSU's bank consent after authorization?
  phrasing_ops: 4
  slug: enable-banking-user-sessions-api
artifact_total: 31
collections:
- collection_type: postman
  name: API reference Accounts data API
  slug: postman-enable-banking-accounts-data-api
- collection_type: postman
  name: API reference Accounts data Misc API
  slug: postman-enable-banking-misc-api
- collection_type: postman
  name: API reference Accounts data Payments API
  slug: postman-enable-banking-payments-api
- collection_type: postman
  name: API reference Accounts data User sessions API
  slug: postman-enable-banking-user-sessions-api
- collection_type: open
  name: API reference Accounts data API
  slug: open-enable-banking-accounts-data-api
- collection_type: open
  name: API reference
  slug: open-enable-banking-api
- collection_type: open
  name: API reference Accounts data Misc API
  slug: open-enable-banking-misc-api
- collection_type: open
  name: API reference Accounts data Payments API
  slug: open-enable-banking-payments-api
- collection_type: open
  name: API reference Accounts data User sessions API
  slug: open-enable-banking-user-sessions-api
common:
- group: start
  title: ''
  type: Login
  url: https://enablebanking.com/sign-in/
- group: design
  href: https://artifacts.apis.io/enable-banking/rules/enable-banking-rules.yml
  title: ''
  type: Spectral
  url: rules/enable-banking-rules.yml
- group: design
  href: https://artifacts.apis.io/enable-banking/rules/enable-banking-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/enable-banking-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/enable-banking/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/enable-banking/data-model/enable-banking-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enable-banking-data-model.yml
- group: design
  href: https://artifacts.apis.io/enable-banking/errors/enable-banking-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enable-banking-problem-types.yml
- group: design
  href: https://artifacts.apis.io/enable-banking/conformance/enable-banking-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enable-banking-conformance.yml
- group: other
  href: https://artifacts.apis.io/enable-banking/overlays/enable-banking-accounts-data-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/enable-banking-accounts-data-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/enable-banking/hosts/enable-banking-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enable-banking-hosts.yml
- group: build
  href: https://artifacts.apis.io/enable-banking/integrations/enable-banking-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/enable-banking-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/enable-banking/vendors/enable-banking-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enable-banking-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enablebanking.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.enablebanking.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enablebanking.com/terms/
- group: other
  href: https://artifacts.apis.io/enable-banking/capabilities/enable-banking-capability-edges.yml
  title: Enable Banking Business Capability Map
  type: CapabilityMap
  url: capabilities/enable-banking-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/enable-banking/overview
- group: agent
  href: https://artifacts.apis.io/enable-banking/agentic-access/enable-banking-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/enable-banking-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/enable-banking/security/enable-banking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enable-banking-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/enable-banking/authentication/enable-banking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enable-banking-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://enablebanking.com
- group: docs
  title: ''
  type: Documentation
  url: https://enablebanking.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://enablebanking.com/docs/api/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://enablebanking.com/docs/api/reference/
- group: company
  title: ''
  type: Blog
  url: https://enablebanking.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://enablebanking.com/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://enablebanking.com/pricing/
- group: company
  title: ''
  type: About
  url: https://enablebanking.com/about/
- group: operate
  title: ''
  type: ContactForm
  url: https://enablebanking.com/contact/
- group: start
  title: Control Panel
  type: Console
  url: https://enablebanking.com/cp/
- group: start
  title: Tilisy Demo
  type: Demo
  url: https://tilisy.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enablebanking
- group: build
  title: ''
  type: CodeSamples
  url: https://github.com/enablebanking/enablebanking-api-samples
- group: build
  title: ''
  type: CLI
  url: https://github.com/enablebanking/enablebanking-cli
- group: build
  title: ''
  type: Tools
  url: https://github.com/enablebanking/open_banking_eidas_broker
- group: build
  title: ''
  type: Tools
  url: https://github.com/enablebanking/psd2-oidc-mock
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/enable-banking/
- group: commercial
  href: https://artifacts.apis.io/enable-banking/plans/enable-banking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enable-banking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/enable-banking/rate-limits/enable-banking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/enable-banking-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/enable-banking/finops/enable-banking-finops.yml
  title: ''
  type: FinOps
  url: finops/enable-banking-finops.yml
coverage:
  checked: '2026-12-08'
  detail: Provider docs are public but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found on the documented API host.
  evidence:
  - status: 200
    url: https://enablebanking.com/docs/api/reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: Enable Banking is a Finland-based Open Banking connectivity engine and licensed PSD2 Account Information Service Provider (AISP) regulated by the Finnish Financial Supervisory Authority (FIN-FSA). Headquartered in Espoo, Enable Banking provides a single harmonized API across 2,700+ banks (ASPSPs) in 30 European countries, exposing Account Information Services (AIS) and Payment Initiation Services (PIS), TPP Infrastructure-as-a-Service for licensed Third Party Providers, and an eIDAS-backed JWT authentication model. The platform processes 25M+ API requests monthly across the EEA and maintains 1,000+ ASPSP integrations, serving accounting and ERP platforms, credit risk and KYC providers, wealth managers, and payment service providers including Qred Bank, Fimento, CapitalBox, and iDenfy. Enable Banking is GDPR and DORA compliant with an active PSD3 / FIDA roadmap.
examples:
- key_count: 2
  name: Enable Banking Create Payment Example
  slug: enable-banking-create-payment-example
- key_count: 2
  name: Enable Banking Get Account Transactions Example
  slug: enable-banking-get-account-transactions-example
- key_count: 2
  name: Enable Banking Start Authorization Example
  slug: enable-banking-start-authorization-example
finops:
- has_sources: true
  method: generated
  name: Enable Banking Finops
  primary_unit: ''
  service_category: ''
  slug: enable-banking-finops
  template: true
image: https://enablebanking.com/static/og-image.png
json_schemas:
- name: Enable Banking Account
  property_count: 12
  slug: enable-banking-account
- name: Enable Banking Payment
  property_count: 8
  slug: enable-banking-payment
- name: Enable Banking Transaction
  property_count: 21
  slug: enable-banking-transaction
json_structures:
- name: Enable Banking Account Structure
  property_count: 11
  slug: enable-banking-account-structure
jsonld:
- class_count: 28
  name: Enable Banking Context
  property_count: 5
  slug: enable-banking-context
layout: provider
modified: '2026-05-25'
name: Enable Banking
nav: Providers
network: true
overview: 'Enable Banking publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts data API, Misc API, Payments API, and 1 more. Tagged areas include Open Banking, PSD2, AISP, PISP, and Banking.


  The Enable Banking catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Enable Banking''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, changelog, pricing, and 32 more developer resources.'
plans:
- name: Enable Banking Plans Pricing
  plan_count: 3
  slug: enable-banking-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Enable Banking Rate Limits
  slug: enable-banking-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Enable Banking — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: enable-banking-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Enable Banking API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 6
  slug: enable-banking-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.09
  coverage:
    artifact_dirs: 36
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 75.6
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/enable-banking/enable-banking-2026-06-20T180647.png
security:
- kind: authentication
  name: Enable Banking Authentication
  slug: enable-banking-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Enable Banking Domain Security
  slug: enable-banking-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: enable-banking-payments-create-and-retrieve
  slug: enable-banking-payments-create-and-retrieve
  url: https://artifacts.apis.io/enable-banking/skills/enable-banking-payments-create-and-retrieve.md
- name: enable-banking-user-sessions-flow
  slug: enable-banking-user-sessions-flow
  url: https://artifacts.apis.io/enable-banking/skills/enable-banking-user-sessions-flow.md
slug: enable-banking
tags:
- Open Banking
- PSD2
- AISP
- PISP
- Banking
- Financial Services
- Account Aggregation
- Payment Initiation
- Europe
- Nordic
- Finland
- Compliance
- eIDAS
- DORA
- GDPR
- Strong Customer Authentication
website: https://www.enablebanking.com/
---
