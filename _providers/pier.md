---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 2
  name: Pier Finance Agentic Access
  operation_count: 60
  slug: pier-agentic-access
  summary_line: 60 operations · 37 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://production.pier-finance.com/api
  baseurl_source: declared
  description: The Applications API from Pier Finance, for applications.
  name: Pier Finance Applications API
  slug: pier-applications-api
- baseURL: https://production.pier-finance.com/api
  baseurl_source: declared
  description: The Auth API from Pier Finance, for auth.
  name: Pier Finance Auth API
  slug: pier-auth-api
- baseURL: https://production.pier-finance.com/api
  baseurl_source: declared
  description: The Borrowers API from Pier Finance, for borrowers.
  name: Pier Finance Borrowers API
  slug: pier-borrowers-api
- baseURL: https://production.pier-finance.com/api
  baseurl_source: declared
  description: The Configuration API from Pier Finance, for configuration.
  name: Pier Finance Configuration API
  slug: pier-configuration-api
- baseURL: https://production.pier-finance.com/api
  baseurl_source: declared
  description: The Coverage API from Pier Finance, for coverage.
  name: Pier Finance Coverage API
  slug: pier-coverage-api
- baseURL: https://production.pier-finance.com/api
  baseurl_source: declared
  description: The Facilities API from Pier Finance, for facilities.
  name: Pier Finance Facilities API
  slug: pier-facilities-api
- baseURL: https://production.pier-finance.com/api
  baseurl_source: declared
  description: The LoanAgreements API from Pier Finance, for loanagreements.
  name: Pier Finance Loan Agreements API
  slug: pier-loanagreements-api
- baseURL: https://production.pier-finance.com/api
  baseurl_source: declared
  description: The Payments API from Pier Finance, for payments.
  name: Pier Finance Payments API
  slug: pier-payments-api
- baseURL: https://production.pier-finance.com/api
  baseurl_source: declared
  description: The ReconciliationReports API from Pier Finance, for reconciliationreports.
  name: Pier Finance Reconciliation Reports API
  slug: pier-reconciliationreports-api
artifact_total: 28
asyncapis:
- description: ''
  name: Pier Webhooks
  slug: pier-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/pier/agentic-access/pier-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pier-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pier/rate-limits/pier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pier-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pier/rules/pier-rules.yml
  title: ''
  type: Spectral
  url: rules/pier-rules.yml
- group: design
  href: https://artifacts.apis.io/pier/json-ld/pier-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pier-context.jsonld
- group: design
  href: https://artifacts.apis.io/pier/vocabulary/pier-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pier-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pier/asyncapi/pier-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pier-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pier/data-model/pier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pier-data-model.yml
- group: design
  href: https://artifacts.apis.io/pier/conventions/pier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pier-conventions.yml
- group: start
  href: https://artifacts.apis.io/pier/sandbox/pier-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pier-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pier/lifecycle/pier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pier-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/pier/errors/pier-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/pier-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/pier/errors/pier-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pier-error-codes.yml
- group: design
  href: https://artifacts.apis.io/pier/errors/pier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pier/conformance/pier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pier-conformance.yml
- group: other
  href: https://artifacts.apis.io/pier/hosts/pier-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pier-hosts.yml
- group: other
  href: https://artifacts.apis.io/pier/vendors/pier-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pier-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pier/authentication/pier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pier-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.pier-finance.com/
- group: auth
  href: https://artifacts.apis.io/pier/security/pier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pier-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pier-finance.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pier-finance.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pier-finance.com/overview/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pierdeveloper
- group: build
  title: OpenAPI Spec Repo
  type: GitHubRepository
  url: https://github.com/pierdeveloper/pierapi-openapi
- group: company
  title: ''
  type: Blog
  url: https://www.pier-finance.com/blog-posts/news-and-articles
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.pier-finance.com/register
- group: operate
  title: Get a demo
  type: Contact
  url: https://www.pier-finance.com/get-a-demo
- group: company
  title: ''
  type: About
  url: https://www.pier-finance.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.pier-finance.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pier-finance.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pier-finance.com/privacy-policy
- group: design
  title: Webhooks documentation
  type: Webhooks
  url: https://docs.pier-finance.com/overview/webhooks/
- group: design
  title: Errors documentation
  type: ErrorCodes
  url: https://docs.pier-finance.com/overview/errors/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pier-finance.com/privacy-policy
created: '2026-12-23'
description: Pier Finance, Inc. is a Y Combinator-backed SaaS platform that provides developer-friendly lending infrastructure and compliance tooling so companies can launch their own credit products - buy now pay later, salary advance, credit builder, merchant advance, personal loans and commercial working capital. Its REST API covers borrower creation and KYC, credit applications and offers, loan agreement generation and signing, credit facilities, ACH disbursements and payments, autopay, statements, reconciliation reports, state-by-state compliance coverage checks (Compliance Guardrails) and webhooks. Pier states it is not a lender and does not make loan or credit decisions.
json_schemas:
- name: Application
  property_count: 12
  slug: pier-application
- name: BusinessBorrowerRequest
  property_count: 11
  slug: pier-business-borrower-request
- name: BusinessBorrowerResponse
  property_count: 12
  slug: pier-business-borrower-response
- name: Facility
  property_count: 37
  slug: pier-facility
- name: Statement
  property_count: 14
  slug: pier-statement
- name: UpdateBusinessBorrowerRequest
  property_count: 10
  slug: pier-update-business-borrower-request
jsonld:
- class_count: 104
  name: Pier Context
  property_count: 194
  slug: pier-context
layout: provider
modified: '2026-12-23'
name: Pier Finance
nav: Providers
network: true
overview: 'Pier Finance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Applications API, Auth API, Borrowers API, and 6 more. Tagged areas include Company, Lending, Lending Infrastructure, Compliance, and Payments.


  The Pier Finance catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pier Finance''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 28 more developer resources.'
plans:
- name: Pier Finance Plans Pricing
  plan_count: 0
  slug: pier-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Pier Finance Rate Limits
  slug: pier-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Pier Finance API Rules
  rule_count: 52
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 11
  slug: pier-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.13
  coverage:
    artifact_dirs: 27
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 77.2
    developer_ergonomics: 50.6
    discoverability: 62.5
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pier Finance Authentication
  slug: pier-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pier Finance Domain Security
  slug: pier-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: pier-application-approval
  slug: pier-application-approval
  url: https://artifacts.apis.io/pier/skills/pier-application-approval.md
- name: pier-collect-one-time-payment
  slug: pier-collect-one-time-payment
  url: https://artifacts.apis.io/pier/skills/pier-collect-one-time-payment.md
- name: pier-create-consumer-borrower
  slug: pier-create-consumer-borrower
  url: https://artifacts.apis.io/pier/skills/pier-create-consumer-borrower.md
- name: pier-create-facility-and-disburse
  slug: pier-create-facility-and-disburse
  url: https://artifacts.apis.io/pier/skills/pier-create-facility-and-disburse.md
- name: pier-create-sign-get-loan-agreement
  slug: pier-create-sign-get-loan-agreement
  url: https://artifacts.apis.io/pier/skills/pier-create-sign-get-loan-agreement.md
slug: pier
tags:
- Company
- Lending
- Lending Infrastructure
- Compliance
- Payments
- Buy Now Pay Later
- Fintech
- Credit
website: https://www.pier-finance.com/
---
