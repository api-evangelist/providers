---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Prometeo Agentic Access
  operation_count: 28
  slug: prometeo-agentic-access
  summary_line: 28 operations · 10 acting
api_count: 1
apis:
- description: Government / fiscal data access - Colombia DIAN, Mexico SAT and CEP (payment receipt), and Uruguay BCU (central bank) filings and statements. Sandbox host fiscal.sandbox.prometeoapi.com.
  name: Prometeo Fiscal API
  slug: prometeo-fiscal-api
- baseURL: https://banking.prometeoapi.net
  baseurl_source: declared
  description: Real-time bank account verification / ownership checks.
  name: Prometeo Account Validation API
  phrasing_intents:
  - id: validateAccount
    intent: Check a bank account is valid and reachable
    question: Is a given bank account number valid and reachable in a country?
  phrasing_ops: 1
  slug: prometeo-account-validation-api
- baseURL: https://banking.prometeoapi.net
  baseurl_source: declared
  conformant_ops: 0
  description: Bank account access, movements, transfers, credit cards, providers.
  name: Prometeo Banking API
  phrasing_intents:
  - id: login
    intent: Start a session with a bank
    question: How do I log in to a bank account through Prometeo?
  - id: loginProcedure
    intent: Answer an MFA challenge
    question: How do I finish the multi-factor challenge after logging in?
  - id: getClientInfo
    intent: Get the logged-in user's preferences
    question: What user preferences are saved for my session?
  - id: listClients
    intent: List clients available on the session
    question: Which clients are available on my current session?
  - id: selectClient
    intent: Switch the session to a client account
    question: How do I switch which bank account my session uses?
  - id: listAccounts
    intent: List accounts for the session
    question: Which bank accounts does my session have access to?
  - id: listMovements
    intent: List account transactions for a period
    question: How do I pull the transactions for an account over a date range?
  - id: listCreditCards
    intent: List credit cards for the session
    question: Which credit cards are enrolled on my session?
  phrasing_ops: 15
  slug: prometeo-banking-api
- baseURL: https://banking.prometeoapi.net
  baseurl_source: declared
  description: Pay-in intents, payouts over local rails, and FX exchange.
  name: Prometeo Cross-Border API
  phrasing_intents:
  - id: createPayinIntent
    intent: Create a cross-border pay-in intent
    question: How do I create a virtual account or QR for a cross-border pay-in?
  - id: listPayinIntents
    intent: List cross-border pay-in intents
    question: Which cross-border pay-in intents have I created?
  - id: getPayinIntent
    intent: Get a cross-border pay-in intent
    question: What are the details of one cross-border pay-in intent?
  - id: refundPayin
    intent: Refund a settled cross-border pay-in
    question: How do I refund a cross-border pay-in that was already settled?
  - id: createPayout
    intent: Send a cross-border payout over local rails
    question: How do I send money to a recipient in another country?
  - id: listPayouts
    intent: List cross-border payouts
    question: Which cross-border payouts have I sent?
  - id: getPayout
    intent: Get a cross-border payout
    question: What is the status of one cross-border payout?
  - id: exchangeFx
    intent: Exchange currency for a cross-border flow
    question: How do I convert one currency to another for a cross-border payment?
  phrasing_ops: 8
  slug: prometeo-cross-border-api
- baseURL: https://banking.prometeoapi.net
  baseurl_source: declared
  description: Mexico CURP query and reverse query.
  name: Prometeo Identity API
  phrasing_intents:
  - id: curpQuery
    intent: Look up a person's CURP
    question: How do I validate a Mexican CURP code?
  - id: curpReverseQuery
    intent: Find a CURP from a person's details
    question: Can I find a CURP from a person's name and birth date?
  phrasing_ops: 2
  slug: prometeo-identity-api
- baseURL: https://banking.prometeoapi.net
  baseurl_source: declared
  description: Account-to-account (open banking initiated) payment intents.
  name: Prometeo Payment API
  phrasing_intents:
  - id: createPaymentIntent
    intent: Create an account-to-account payment intent
    question: How do I send an account-to-account payment in Latin America?
  - id: getPaymentIntent
    intent: Get an account-to-account payment intent
    question: Has my account-to-account payment intent been processed?
  phrasing_ops: 2
  slug: prometeo-payment-api
artifact_total: 39
asyncapis:
- description: ''
  name: Prometeo Webhooks
  slug: prometeo-webhooks
collections:
- collection_type: postman
  name: Prometeo Account Validation API
  slug: postman-prometeo-account-validation-api
- collection_type: postman
  name: Prometeo Account Validation Banking API
  slug: postman-prometeo-banking-api
- collection_type: postman
  name: Prometeo Account Validation Cross-Border API
  slug: postman-prometeo-cross-border-api
- collection_type: postman
  name: Prometeo Account Validation Identity API
  slug: postman-prometeo-identity-api
- collection_type: postman
  name: Prometeo Account Validation Payment API
  slug: postman-prometeo-payment-api
- collection_type: open
  name: Prometeo Account Validation API
  slug: open-prometeo-account-validation-api
- collection_type: open
  name: Prometeo Account Validation Banking API
  slug: open-prometeo-banking-api
- collection_type: open
  name: Prometeo Account Validation Cross-Border API
  slug: open-prometeo-cross-border-api
- collection_type: open
  name: Prometeo Account Validation Identity API
  slug: open-prometeo-identity-api
- collection_type: open
  name: Prometeo Account Validation Payment API
  slug: open-prometeo-payment-api
common:
- group: build
  href: https://artifacts.apis.io/prometeo/mcp/prometeo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/prometeo-tool-crosswalk.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prometeoapi.com/en/legal/privacy-notice-mexico
- group: design
  href: https://artifacts.apis.io/prometeo/rules/prometeo-rules.yml
  title: ''
  type: Spectral
  url: rules/prometeo-rules.yml
- group: design
  href: https://artifacts.apis.io/prometeo/json-ld/prometeo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prometeo-context.jsonld
- group: design
  href: https://artifacts.apis.io/prometeo/vocabulary/prometeo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prometeo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prometeo/conventions/prometeo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prometeo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/prometeo/lifecycle/prometeo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/prometeo-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/prometeo/hosts/prometeo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prometeo-hosts.yml
- group: build
  href: https://artifacts.apis.io/prometeo/integrations/prometeo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/prometeo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prometeo/vendors/prometeo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prometeo-vendors.yml
- group: other
  href: https://artifacts.apis.io/prometeo/capabilities/prometeo-capability-edges.yml
  title: Prometeo Business Capability Map
  type: CapabilityMap
  url: capabilities/prometeo-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/prometeo/overview
- group: agent
  href: https://artifacts.apis.io/prometeo/agentic-access/prometeo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prometeo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prometeo/security/prometeo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prometeo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prometeo/security/prometeo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prometeo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prometeo/security/prometeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prometeo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/prometeo/authentication/prometeo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prometeo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prometeoapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prometeoapi
- group: company
  title: ''
  type: Website
  url: https://prometeoapi.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prometeoapi.com
- group: commercial
  href: https://artifacts.apis.io/prometeo/plans/prometeo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prometeo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prometeo/rate-limits/prometeo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prometeo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prometeo/finops/prometeo-finops.yml
  title: ''
  type: FinOps
  url: finops/prometeo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://prometeoapi.com/en/blog
- group: build
  href: https://artifacts.apis.io/prometeo/packages/prometeo-packages.yml
  title: ''
  type: Packages
  url: packages/prometeo-packages.yml
- group: build
  href: https://artifacts.apis.io/prometeo/packages/prometeo-packages.yml
  title: ''
  type: SDKs
  url: packages/prometeo-packages.yml
- group: agent
  href: https://artifacts.apis.io/prometeo/mcp/prometeo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prometeo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prometeo/llms/prometeo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prometeo-llms.txt
- group: other
  href: https://artifacts.apis.io/prometeo/overlays/prometeo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prometeo-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/prometeo/conformance/prometeo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prometeo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/prometeo/security/prometeo-trust-center.yml
  title: ''
  type: Compliance
  url: security/prometeo-trust-center.yml
- group: design
  href: https://artifacts.apis.io/prometeo/errors/prometeo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prometeo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prometeo/lifecycle/prometeo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prometeo-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/prometeo/sandbox/prometeo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/prometeo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/prometeo/conventions/prometeo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prometeo-conventions.yml
- group: design
  href: https://artifacts.apis.io/prometeo/components/prometeo-components.yml
  title: ''
  type: Components
  url: components/prometeo-components.yml
- group: design
  href: https://artifacts.apis.io/prometeo/data-model/prometeo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prometeo-data-model.yml
- group: design
  href: https://artifacts.apis.io/prometeo/asyncapi/prometeo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prometeo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/prometeo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/prometeo/security/prometeo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/prometeo-vulnerability-disclosure.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.prometeoapi.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prometeoapi.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prometeoapi.com/docs/gu%C3%ADa-r%C3%A1pida
- group: operate
  title: ''
  type: Support
  url: mailto:support@prometeoapi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prometeoapi.com/en/legal/msa
- group: build
  href: https://artifacts.apis.io/prometeo/collections/prometeo.postman_collection.json
  title: ''
  type: Postman
  url: collections/prometeo.postman_collection.json
- group: commercial
  href: https://artifacts.apis.io/prometeo/terms/prometeo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prometeo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prometeo/compliance/prometeo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/prometeo-compliance.yml
- group: other
  href: https://artifacts.apis.io/prometeo/eligibility/prometeo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prometeo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/prometeo/data-license/prometeo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prometeo-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Docs at https://docs.prometeoapi.com/reference redirect to a password page, blocking access to any spec
  evidence:
  - status: 302
    url: https://docs.prometeoapi.com/reference
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Prometeo is a LatAm-founded (Uruguay) fintech infrastructure company offering a single financial API over 7,500+ banking connections across the Americas. Products span banking data access, real-time account validation, cross-border pay-in / payout / FX, account-to-account payments, Mexican CURP identity, and fiscal data (DIAN / SAT / CEP / BCU). All products authenticate with an X-API-Key header and offer a mock-data sandbox.
finops:
- has_sources: true
  method: generated
  name: Prometeo Finops
  primary_unit: ''
  service_category: Financial Services
  slug: prometeo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prometeo.png
json_schemas:
- name: AccountsResponse
  property_count: 2
  slug: prometeo-accounts-response
- name: LoginRequest
  property_count: 4
  slug: prometeo-login-request
- name: LoginResponse
  property_count: 4
  slug: prometeo-login-response
- name: MovementsResponse
  property_count: 2
  slug: prometeo-movements-response
- name: TransferPreprocessRequest
  property_count: 7
  slug: prometeo-transfer-preprocess-request
- name: ValidateAccountRequest
  property_count: 4
  slug: prometeo-validate-account-request
jsonld:
- class_count: 9
  name: Prometeo Context
  property_count: 31
  slug: prometeo-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 16 tools listed.
  name: Prometeo MCP Server
  slug: prometeo
modified: '2026-07-17'
name: Prometeo
nav: Providers
network: true
overview: 'Prometeo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account Validation API, Banking API, Cross-Border API, and 3 more. Tagged areas include Open Banking, Payments, Fintech, Latin America, and Financial Data.


  The Prometeo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Prometeo''s developer surface includes authentication, documentation, engineering blog, sandbox, API reference, getting-started guide, support, and 44 more developer resources.'
plans:
- name: Prometeo Plans Pricing
  plan_count: 2
  slug: prometeo-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Prometeo Rate Limits
  slug: prometeo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Prometeo API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: prometeo-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 20.4
      score: 30.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.84
  coverage:
    artifact_dirs: 46
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 65.4
    developer_ergonomics: 61.0
    discoverability: 71.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 30.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prometeo/prometeo-2026-08-17T081352.png
security:
- kind: authentication
  name: Prometeo Authentication
  slug: prometeo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Prometeo Domain Security
  slug: prometeo-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Prometeo Vulnerability Disclosure
  slug: prometeo-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Prometeo Trust Center
  slug: prometeo-trust-center
  summary_line: ISO 27001, SOC 2, GDPR
skill_count: 5
skills:
- name: open-a-banking-session-and-read-accounts-and-movements
  slug: prometeo-banking-session-and-movements
  url: https://artifacts.apis.io/prometeo/skills/prometeo-banking-session-and-movements.md
- name: stage-and-confirm-an-account-to-account-transfer
  slug: prometeo-banking-transfer
  url: https://artifacts.apis.io/prometeo/skills/prometeo-banking-transfer.md
- name: create-a-cross-border-pay-in-and-pay-out-over-local-rails
  slug: prometeo-crossborder-payout
  url: https://artifacts.apis.io/prometeo/skills/prometeo-crossborder-payout.md
- name: look-up-mexican-curp-identity-data
  slug: prometeo-curp-identity
  url: https://artifacts.apis.io/prometeo/skills/prometeo-curp-identity.md
- name: verify-a-bank-account-before-paying-it
  slug: prometeo-verify-bank-account
  url: https://artifacts.apis.io/prometeo/skills/prometeo-verify-bank-account.md
slug: prometeo
tags:
- Open Banking
- Payments
- Fintech
- Latin America
- Financial Data
- Account Validation
- Cross-Border
website: https://prometeoapi.com/en
---
