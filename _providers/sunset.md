---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 1
  name: Sunset Agentic Access
  operation_count: 170
  slug: sunset-agentic-access
  summary_line: 170 operations · 59 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Public, unauthenticated remote MCP server that searches and retrieves the Sunset API documentation (search, docs filesystem query and feedback tools), advertised at /.well-known/mcp.json on the docs h
  name: Sunset API Docs MCP
  slug: sunset-docs-mcp
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: POD/TOD beneficiary designations
  name: Sunset Account Beneficiaries API
  slug: sunset-account-beneficiaries-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Authority verification
  name: Sunset Authority API
  slug: sunset-authority-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Historical balance snapshots
  name: Sunset Balance History API
  slug: sunset-balance-history-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Bank account management
  name: Sunset Bank Accounts API
  slug: sunset-bank-accounts-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Business entities, ownership interests, and succession
  name: Sunset Business Ownership API
  slug: sunset-business-ownership-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Estate/probate case management
  name: Sunset Cases API
  slug: sunset-cases-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Depositing paper checks into an estate or trust account
  name: Sunset Check Deposits API
  slug: sunset-check-deposits-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Estate closure steps and status tracking
  name: Sunset Closure API
  slug: sunset-closure-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Multi-user collaboration and estate sharing
  name: Sunset Collaborators API
  slug: sunset-collaborators-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Credit cards, loans, and debt management
  name: Sunset Credit Cards & Debts API
  slug: sunset-credit-cards-debts-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Creditor claims against the estate
  name: Sunset Creditor Claims API
  slug: sunset-creditor-claims-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Deceased person information
  name: Sunset Deceased API
  slug: sunset-deceased-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Beneficiary distributions
  name: Sunset Distributions API
  slug: sunset-distributions-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Case document management
  name: Sunset Documents API
  slug: sunset-documents-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Employer Identification Number
  name: Sunset EIN API
  slug: sunset-ein-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Email tool for sending forms and attachments
  name: Sunset Emails API
  slug: sunset-emails-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Opening and reading estate and trust accounts
  name: Sunset Estate Accounts API
  slug: sunset-estate-accounts-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Estate executor information
  name: Sunset Executor API
  slug: sunset-executor-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: One-click fax sending with receipts
  name: Sunset Faxes API
  slug: sunset-faxes-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Estate financial accounts and assets
  name: Sunset Financial Accounts API
  slug: sunset-financial-accounts-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Estate management goals
  name: Sunset Goals API
  slug: sunset-goals-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Verify deceased and executor identity
  name: Sunset Identity Verification API
  slug: sunset-identity-verification-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Financial institution contact information and departments
  name: Sunset Institution Contacts API
  slug: sunset-institution-contacts-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Brokerage, stocks, bonds, and investment accounts
  name: Sunset Investment Accounts API
  slug: sunset-investment-accounts-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Life insurance policies and claims
  name: Sunset Life Insurance API
  slug: sunset-life-insurance-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: DocuSign-powered online notarization
  name: Sunset Notarization API
  slug: sunset-notarization-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: People and businesses an estate or trust account can pay
  name: Sunset Payees API
  slug: sunset-payees-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Bill Pay, ACH, and check payments out of an estate or trust account
  name: Sunset Payments API
  slug: sunset-payments-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Interested persons and beneficiaries
  name: Sunset Persons API
  slug: sunset-persons-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Twilio-powered phone calls with recording and summarization
  name: Sunset Phone Calls API
  slug: sunset-phone-calls-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Pro user multi-estate management
  name: Sunset Pro Users API
  slug: sunset-pro-users-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Case-level probate tracking
  name: Sunset Probate Case API
  slug: sunset-probate-case-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Probate deadlines and due dates
  name: Sunset Probate Deadlines API
  slug: sunset-probate-deadlines-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Court filings
  name: Sunset Probate Filings API
  slug: sunset-probate-filings-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: State-level probate forms
  name: Sunset Probate Forms API
  slug: sunset-probate-forms-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: State and county probate reference data
  name: Sunset Probate Reference API
  slug: sunset-probate-reference-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Real estate ownership, titles, and property management
  name: Sunset Real Estate Properties API
  slug: sunset-real-estate-properties-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Automated property valuations and tax assessments
  name: Sunset Real Estate Valuations API
  slug: sunset-real-estate-valuations-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Recurring payments and deposits
  name: Sunset Recurring Payments API
  slug: sunset-recurring-payments-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: 401(k), IRA, pension, and retirement account management
  name: Sunset Retirement Accounts API
  slug: sunset-retirement-accounts-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Asset and background searches
  name: Sunset Searches API
  slug: sunset-searches-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Bank account holders and signers
  name: Sunset Signers API
  slug: sunset-signers-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Bank account statements
  name: Sunset Statements API
  slug: sunset-statements-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Bank account transactions
  name: Sunset Transactions API
  slug: sunset-transactions-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Instant Inheritance transfers into the estate account
  name: Sunset Transfers API
  slug: sunset-transfers-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Unclaimed property search and claims
  name: Sunset Unclaimed Property API
  slug: sunset-unclaimed-property-api
- baseURL: https://api.hellosunset.com/mcp
  baseurl_source: declared
  description: Vehicles, boats, and titled property
  name: Sunset Vehicles API
  slug: sunset-vehicles-api
artifact_total: 66
common:
- group: auth
  href: https://artifacts.apis.io/sunset/well-known/sunset-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sunset-help-security.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/example
- group: other
  href: https://artifacts.apis.io/sunset/overlays/sunset-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sunset-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sunset/agentic-access/sunset-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sunset-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sunset/rate-limits/sunset-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sunset-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sunset/plans/sunset-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sunset-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sunset/rules/sunset-rules.yml
  title: ''
  type: Spectral
  url: rules/sunset-rules.yml
- group: design
  href: https://artifacts.apis.io/sunset/json-ld/sunset-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sunset-context.jsonld
- group: design
  href: https://artifacts.apis.io/sunset/vocabulary/sunset-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sunset-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sunset/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sunset/data-model/sunset-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sunset-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sunset/changelog/sunset-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sunset-changelog.yml
- group: design
  href: https://artifacts.apis.io/sunset/conventions/sunset-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sunset-conventions.yml
- group: design
  href: https://artifacts.apis.io/sunset/conventions/sunset-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sunset-conventions.yml
- group: start
  href: https://artifacts.apis.io/sunset/sandbox/sunset-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sunset-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hellosunset.com/
- group: auth
  href: https://artifacts.apis.io/sunset/security/sunset-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sunset-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sunset/authentication/sunset-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sunset-authentication.yml
- group: design
  href: https://artifacts.apis.io/sunset/lifecycle/sunset-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sunset-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sunset/errors/sunset-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sunset-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sunset/errors/sunset-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sunset-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sunset/conformance/sunset-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunset-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sunset/llms/sunset-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunset-llms.txt
- group: other
  href: https://artifacts.apis.io/sunset/a2a/sunset-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sunset-a2a.yml
- group: build
  href: https://artifacts.apis.io/sunset/mcp/sunset-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sunset-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sunset/mcp/sunset-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sunset-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sunset/well-known/sunset-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sunset-well-known.yml
- group: other
  href: https://artifacts.apis.io/sunset/hosts/sunset-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sunset-hosts.yml
- group: other
  href: https://artifacts.apis.io/sunset/vendors/sunset-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sunset-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sunset/security/sunset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunset-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hellosunset.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.hellosunset.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://api.hellosunset.com/api-reference/cases/list-cases
- group: start
  title: ''
  type: GettingStarted
  url: https://api.hellosunset.com/request-access
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.hellosunset.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.hellosunset.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hellosunset.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.hellosunset.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellosunset.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellosunset.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hellosunset.com/
- group: start
  title: ''
  type: Login
  url: https://app.hellosunset.com/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.hellosunset.com/privacy-policy
created: '2026-12-23'
description: Sunset (Sunset Software, Inc., hellosunset.com) is a Y Combinator-backed estate settlement platform that helps families and professionals find a deceased person's financial accounts, open an FDIC-insured estate or trust bank account, close or transfer each account, and navigate probate. The invite-only Sunset API exposes estate cases, deceased and executor records, authority verification, financial accounts, estate and trust banking (Bill Pay, ACH, check payments and deposits), Instant Inheritance transfers, probate reference data, filings, deadlines, creditor claims, distributions, documents, closure tracking and communication logs, with bearer authentication, idempotency keys, ETags and cursor pagination. Its Mintlify-hosted documentation also serves an llms.txt index, a public documentation MCP server, an A2A agent card and an agent skill.
image: https://cdn.prod.website-files.com/68a33690d1f4be780f5e657d/69320fc76118ddae5ea109ea_Webclip.png
json_schemas:
- name: CreditCardDebt
  property_count: 23
  slug: sunset-credit-card-debt
- name: Payment
  property_count: 28
  slug: sunset-payment
- name: ProbateCounty
  property_count: 22
  slug: sunset-probate-county
- name: ProbateState
  property_count: 24
  slug: sunset-probate-state
- name: RealEstateProperty
  property_count: 25
  slug: sunset-real-estate-property
- name: RealEstateValuation
  property_count: 26
  slug: sunset-real-estate-valuation
jsonld:
- class_count: 103
  name: Sunset Context
  property_count: 470
  slug: sunset-context
layout: provider
mcp_servers:
- description: Search and retrieve Sunset API documentation. This is a documentation server hosted on Sunset's Mintlify docs host; it does not call the Sunset REST API (that API is invite-only and bearer-authenticat
  name: Sunset API Docs MCP
  slug: sunset-api-docs-mcp
modified: '2026-12-24'
name: Sunset
nav: Providers
network: true
overview: 'Sunset publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Account Beneficiaries API, Authority API, Balance History API, and 45 more. Tagged areas include Company, Estate Settlement, Probate, Legal Tech, and Banking.


  The Sunset catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sunset''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 36 more developer resources.'
plans:
- name: Sunset Plans Pricing
  plan_count: 5
  slug: sunset-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Sunset Rate Limits
  slug: sunset-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Sunset API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 8
  slug: sunset-rules
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 20.4
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.01
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 47
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sunset Authentication
  slug: sunset-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sunset Domain Security
  slug: sunset-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sunset Trust Center
  slug: sunset-trust-center
  summary_line: SOC 2 Type II, SOC 2 Type I
skill_count: 3
skills:
- name: sunset-estate-account-bill-pay
  slug: sunset-estate-account-bill-pay
  url: https://artifacts.apis.io/sunset/skills/sunset-estate-account-bill-pay.md
- name: sunset-instant-inheritance-transfer
  slug: sunset-instant-inheritance-transfer
  url: https://artifacts.apis.io/sunset/skills/sunset-instant-inheritance-transfer.md
- name: sunset-open-estate-case
  slug: sunset-open-estate-case
  url: https://artifacts.apis.io/sunset/skills/sunset-open-estate-case.md
slug: sunset
tags:
- Company
- Estate Settlement
- Probate
- Legal Tech
- Banking
- Fintech
- Financial Services
- Death Care
website: https://www.hellosunset.com/
---
