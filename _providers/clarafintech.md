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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bound
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Clarafintech Agentic Access
  operation_count: 29
  slug: clarafintech-agentic-access
  summary_line: 29 operations · 11 acting
api_count: 1
apis:
- baseURL: https://public-api.mx.clara.com
  baseurl_source: declared
  description: Create, cancel, and track Pix payments from the Clara digital account. Brazil only.
  name: Clarafintech Accounts Payable API
  slug: clarafintech-accounts-payable-api
- baseURL: https://public-api.mx.clara.com
  baseurl_source: declared
  description: OAuth token exchange. Requests also require mutual TLS.
  name: Clarafintech Authentication API
  slug: clarafintech-authentication-api
- baseURL: https://public-api.mx.clara.com
  baseurl_source: declared
  description: Retrieve billing statements and statement transactions for reconciliation.
  name: Clarafintech Billing Statements API
  slug: clarafintech-billing-statements-api
- baseURL: https://public-api.mx.clara.com
  baseurl_source: declared
  description: Create, list, retrieve, lock, unlock, update, and cancel corporate cards.
  name: Clarafintech Cards API
  slug: clarafintech-cards-api
- baseURL: https://public-api.mx.clara.com
  baseurl_source: declared
  description: Brazil-only digital account movement search.
  name: Clarafintech Digital Account API
  slug: clarafintech-digital-account-api
- baseURL: https://public-api.mx.clara.com
  baseurl_source: declared
  description: Retrieve structured invoice, receipt, and other document data extracted from transactions.
  name: Clarafintech Extracted Documents API
  slug: clarafintech-extracted-documents-api
- baseURL: https://public-api.mx.clara.com
  baseurl_source: declared
  description: Retrieve Mexico CFDI invoice metadata linked to transactions.
  name: Clarafintech Invoices API
  slug: clarafintech-invoices-api
- baseURL: https://public-api.mx.clara.com
  baseurl_source: declared
  description: Retrieve reimbursement data for out-of-pocket expenses.
  name: Clarafintech Reimbursements API
  slug: clarafintech-reimbursements-api
- baseURL: https://public-api.mx.clara.com
  baseurl_source: declared
  description: Search card transactions and retrieve linked documents or fiscal data.
  name: Clarafintech Transactions API
  slug: clarafintech-transactions-api
- baseURL: https://public-api.mx.clara.com
  baseurl_source: declared
  description: Create, update, retrieve, delete, and filter users by identity, role, status, manager, or location.
  name: Clarafintech Users API
  slug: clarafintech-users-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/clarafintech/capabilities/clarafintech-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/clarafintech-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clarafintech/agentic-access/clarafintech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clarafintech-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/clarafintech/plans/clarafintech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clarafintech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clarafintech/rules/clarafintech-rules.yml
  title: ''
  type: Spectral
  url: rules/clarafintech-rules.yml
- group: design
  href: https://artifacts.apis.io/clarafintech/json-ld/clarafintech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clarafintech-context.jsonld
- group: design
  href: https://artifacts.apis.io/clarafintech/vocabulary/clarafintech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clarafintech-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clarafintech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clarafintech/data-model/clarafintech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clarafintech-data-model.yml
- group: start
  href: https://artifacts.apis.io/clarafintech/sandbox/clarafintech-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clarafintech-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.clara.com/
- group: auth
  href: https://artifacts.apis.io/clarafintech/authentication/clarafintech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clarafintech-authentication.yml
- group: design
  href: https://artifacts.apis.io/clarafintech/errors/clarafintech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clarafintech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clarafintech/conformance/clarafintech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clarafintech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clarafintech/llms/clarafintech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clarafintech-llms.txt
- group: other
  href: https://artifacts.apis.io/clarafintech/a2a/clarafintech-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/clarafintech-a2a.yml
- group: agent
  href: https://artifacts.apis.io/clarafintech/mcp/clarafintech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clarafintech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clarafintech/well-known/clarafintech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clarafintech-well-known.yml
- group: other
  href: https://artifacts.apis.io/clarafintech/hosts/clarafintech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clarafintech-hosts.yml
- group: other
  href: https://artifacts.apis.io/clarafintech/vendors/clarafintech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clarafintech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clara.com/global/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clara.com/
- group: auth
  title: ''
  type: Security
  url: https://www.clara.com/platform/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clara.com/global/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.clara.com/resources/newsroom
- group: auth
  href: https://artifacts.apis.io/clarafintech/security/clarafintech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clarafintech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clarafintech/security/clarafintech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarafintech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clara.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.clara.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.clara.team
- group: docs
  title: ''
  type: APIReference
  url: https://www.clara.com/products/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.clara.com/resources/switch
- group: operate
  title: ''
  type: Support
  url: https://trust.clara.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clara.com/pricing
- group: commercial
  href: https://artifacts.apis.io/clarafintech/terms/clarafintech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clarafintech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clarafintech/privacy/clarafintech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clarafintech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clarafintech/compliance/clarafintech-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clarafintech-compliance.yml
- group: other
  href: https://artifacts.apis.io/clarafintech/eligibility/clarafintech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clarafintech-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://developers.clara.team/openapi.json
  - status: null
    url: https://developers.clara.team/mcp
  - status: 401
    url: https://api.clara.team/mcp
  - status: 403
    url: https://trust.clara.com/mcp
  - status: 200
    url: https://www.clara.com
  - status: 403
    url: https://equityzen.com/company/clarafintech
  reason: partner-login
  state: gated
created: '2026-10-08'
description: Clarafintech provides spend management and financial automation solutions for businesses in Latin America. The platform offers corporate cards, vendor payments, expense reporting, and AI‑driven insights to help companies control costs, improve compliance, and streamline financial operations across Brazil, Colombia, Mexico and other markets.
finops:
- has_sources: true
  method: derived
  name: Clarafintech Finops
  primary_unit: seat
  service_category: ''
  slug: clarafintech-finops
  template: false
image: https://cdn.prod.website-files.com/68ffa900bd486e7d9f3183da/6a29c454934463f06d822c93_Share_Clara%20Global%201200.png
json_schemas:
- name: CardV3
  property_count: 10
  slug: clarafintech-card-v3
- name: CreatePixPaymentRequestV3
  property_count: 5
  slug: clarafintech-create-pix-payment-request-v3
- name: DigitalAccountBalanceV3
  property_count: 2
  slug: clarafintech-digital-account-balance-v3
- name: DigitalAccountTransactionPageV3
  property_count: 2
  slug: clarafintech-digital-account-transaction-page-v3
- name: ExtractedDocumentPageV3
  property_count: 5
  slug: clarafintech-extracted-document-page-v3
- name: InvoicePageV3
  property_count: 9
  slug: clarafintech-invoice-page-v3
- name: OAuthTokenResponse
  property_count: 3
  slug: clarafintech-oauth-token-response
- name: PixPaymentV3
  property_count: 11
  slug: clarafintech-pix-payment-v3
- name: ReimbursementV3
  property_count: 12
  slug: clarafintech-reimbursement-v3
- name: TransactionInvoiceResponseV3
  property_count: 7
  slug: clarafintech-transaction-invoice-response-v3
- name: TransactionV3
  property_count: 16
  slug: clarafintech-transaction-v3
- name: UpdateUserRequestV3
  property_count: 13
  slug: clarafintech-update-user-request-v3
jsonld:
- class_count: 50
  name: Clarafintech Context
  property_count: 114
  slug: clarafintech-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.clara.team.
  name: Clarafintech MCP Server
  slug: clarafintech-mcp-yml
modified: '2026-10-08'
name: Clarafintech
nav: Providers
network: true
overview: 'Clarafintech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts Payable API, Authentication API, Billing Statements API, and 7 more. Tagged areas include Fintech, Spend Management, Latin America, Corporate Cards, and Financial Automation.


  The Clarafintech catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clarafintech''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, pricing, and 30 more developer resources.'
plans:
- name: Clarafintech Plans Pricing
  plan_count: 2
  slug: clarafintech-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Clarafintech API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 4
    warn: 1
  slug: clarafintech-rules
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.16
      facet: regulatory
      mean: 19.5
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 62.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.13
  coverage:
    artifact_dirs: 35
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 76.7
    developer_ergonomics: 63.7
    discoverability: 76.7
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/clarafintech/clarafintech-2026-11-03T124259.png
security:
- kind: authentication
  name: Clarafintech Authentication
  slug: clarafintech-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clarafintech Domain Security
  slug: clarafintech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Clarafintech Trust Center
  slug: clarafintech-trust-center
  summary_line: ISO 27001, PCI DSS
skill_count: 3
skills:
- name: clarafintech-accounts-payable-create-get-cancel
  slug: clarafintech-accounts-payable-create-get-cancel
- name: clarafintech-create-and-lock-card
  slug: clarafintech-create-and-lock-card
- name: clarafintech-transactions-retrieve
  slug: clarafintech-transactions-retrieve
slug: clarafintech
tags:
- Fintech
- Spend Management
- Latin America
- Corporate Cards
- Financial Automation
- Company
website: https://www.clara.com
---
