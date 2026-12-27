---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: DailyPay Agentic Access
  operation_count: 18
  slug: dailypay-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.dailypay.com/rest
  baseurl_source: declared
  description: The _accounts_ endpoint provides comprehensive information about money accounts. You can retrieve account details, including the account's unique ID, a link to the account holder, type, subtype, verif
  name: DailyPay Accounts API
  phrasing_intents:
  - id: readAccount
    intent: Get a person's bank, card or earnings accounts
    question: What bank accounts and pay cards does a person have on file?
  - id: deleteAccount
    intent: Remove a bank or card account
    question: How do I remove a pay card from a person's account?
  - id: listAccounts
    intent: List a person's accounts
    question: Which bank accounts and cards does a person have on file?
  - id: createAccount
    intent: Add a bank or card account
    question: How do I store a person's bank account as a pay destination?
  phrasing_ops: 4
  slug: dailypay-accounts-api
- baseURL: https://api.dailypay.com/rest
  baseurl_source: declared
  description: Securely tokenize personal cards for use in the accounts API.
  name: DailyPay Card Tokenization API
  phrasing_intents:
  - id: createGenericCardToken
    intent: Tokenize a card for a user
    question: How do I tokenize a card so it can be added to a user's DailyPay account?
  phrasing_ops: 1
  slug: dailypay-card-tokenization-api
- baseURL: https://api.dailypay.com/rest
  baseurl_source: declared
  description: The _health_ endpoint provides a simple health check for the API. **Functionality:** Check the status of the API to ensure it is functioning correctly.
  name: DailyPay Health API
  phrasing_intents:
  - id: getHealth
    intent: Check that the API is up
    question: Is the DailyPay API up and running right now?
  phrasing_ops: 1
  slug: dailypay-health-api
- baseURL: https://api.dailypay.com/rest
  baseurl_source: declared
  description: The _jobs_ endpoint provides access to comprehensive information about a person's employment. It enables you to retrieve details about individual jobs, including information about the organization the
  name: DailyPay Jobs API
  phrasing_intents:
  - id: readJob
    intent: Get a person's employment details
    question: What does a job record show about a person's employment?
  - id: updateJob
    intent: Set paycheck deposit or deactivate on-demand pay
    question: How do I change where paychecks for a job are deposited?
  - id: listJobs
    intent: List jobs for a person or organization
    question: Which jobs exist for a given person?
  phrasing_ops: 3
  slug: dailypay-jobs-api
- baseURL: https://api.dailypay.com/rest
  baseurl_source: declared
  description: The _organizations_ endpoint provides details about a business entity, such as an employer, or a group of people, such as a division. The response includes the organization name and ID which can be us
  name: DailyPay Organizations API
  phrasing_intents:
  - id: readOrganization
    intent: Get an organization
    question: What details are stored for one organization?
  - id: listOrganizations
    intent: List organizations
    question: Which organizations exist in my account?
  phrasing_ops: 2
  slug: dailypay-organizations-api
- baseURL: https://api.dailypay.com/rest
  baseurl_source: declared
  description: The _paychecks_ endpoint provides detailed information about paychecks. You can retrieve individual paycheck details, including the person and job associated with the paycheck, its status, pay period,
  name: DailyPay Paychecks API
  phrasing_intents:
  - id: readPaycheck
    intent: Get one paycheck
    question: How do I see the details of a single paycheck?
  - id: listPaychecks
    intent: List paychecks
    question: Which paychecks are scheduled for direct deposit?
  phrasing_ops: 2
  slug: dailypay-paychecks-api
- baseURL: https://api.dailypay.com/rest
  baseurl_source: declared
  description: The _people_ endpoint allows you to see information related to who owns resources such as jobs and accounts. **Functionality:** Retrieve limited details about a person, including their name, global st
  name: DailyPay People API
  phrasing_intents:
  - id: readPerson
    intent: Get a person's details
    question: What are the details of a person on the payroll?
  - id: updatePerson
    intent: Update a person's details
    question: How do I change an employee's details?
  phrasing_ops: 2
  slug: dailypay-people-api
- baseURL: https://api.dailypay.com/rest
  baseurl_source: declared
  description: The _transfers_ endpoint allows you to initiate and track money movement. You can access transfer details, including the transfer's unique ID, amount, currency, status, schedule, submission and resolu
  name: DailyPay Transfers API
  phrasing_intents:
  - id: readTransfer
    intent: Get a transfer between accounts
    question: How do I see the details of a transfer between accounts?
  - id: listTransfers
    intent: List transfers between accounts
    question: Which transfers have I requested between accounts?
  - id: createTransfer
    intent: Request a transfer between accounts
    question: How do I move money from my earnings balance to my bank account?
  phrasing_ops: 3
  slug: dailypay-transfers-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/dailypay/capabilities/dailypay-capability-edges.yml
  title: DailyPay Business Capability Map
  type: CapabilityMap
  url: capabilities/dailypay-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dailypay/overlays/dailypay-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dailypay-rest-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.dailypay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dailypay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dailypay.com/products/rest
- group: docs
  title: ''
  type: APIReference
  url: https://developer.dailypay.com/products/rest/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.dailypay.com/products/rest/guides/auth
- group: auth
  href: https://artifacts.apis.io/dailypay/authentication/dailypay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dailypay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dailypay/scopes/dailypay-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dailypay-scopes.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.dailypay.com/.well-known/openid-configuration
- group: operate
  title: ''
  type: Support
  url: https://www.dailypay.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.dailypay.com/help/
- group: company
  title: ''
  type: Blog
  url: https://www.dailypay.com/resource-center/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dailypay.com/resource-center/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dailypay
- group: start
  title: ''
  type: SignUp
  url: https://dailypay.app.link/vYyj0iSlyTb
- group: start
  title: ''
  type: Login
  url: https://account.dailypay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dailypay.com/en-us/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dailypay.com/en-us/legal/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.dailypay.com/en-us/legal/compliance/
- group: auth
  href: https://artifacts.apis.io/dailypay/security/dailypay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dailypay-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.dailypay.com/security/vulnerability-disclosure-program/
- group: auth
  href: https://artifacts.apis.io/dailypay/security/dailypay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dailypay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dailypay/security/dailypay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dailypay-domain-security.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dailypay.com/
- group: design
  href: https://artifacts.apis.io/dailypay/lifecycle/dailypay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dailypay-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/dailypay/packages/dailypay-packages.yml
  title: ''
  type: Packages
  url: packages/dailypay-packages.yml
- group: build
  href: https://artifacts.apis.io/dailypay/packages/dailypay-packages.yml
  title: ''
  type: SDKs
  url: packages/dailypay-packages.yml
- group: design
  href: https://artifacts.apis.io/dailypay/conventions/dailypay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dailypay-conventions.yml
- group: design
  href: https://artifacts.apis.io/dailypay/conventions/dailypay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dailypay-conventions.yml
- group: design
  href: https://artifacts.apis.io/dailypay/errors/dailypay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dailypay-problem-types.yml
- group: build
  href: https://artifacts.apis.io/dailypay/errors/dailypay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/dailypay-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/dailypay/data-model/dailypay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dailypay-data-model.yml
- group: design
  href: https://artifacts.apis.io/dailypay/conformance/dailypay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dailypay-conformance.yml
- group: start
  href: https://artifacts.apis.io/dailypay/sandbox/dailypay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dailypay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dailypay/components/dailypay-components.yml
  title: ''
  type: Components
  url: components/dailypay-components.yml
- group: agent
  href: https://artifacts.apis.io/dailypay/well-known/dailypay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dailypay-well-known.yml
- group: agent
  href: https://artifacts.apis.io/dailypay/mcp/dailypay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dailypay-mcp.yml
- group: build
  href: https://artifacts.apis.io/dailypay/mcp/dailypay-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dailypay-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dailypay/llms/dailypay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dailypay-llms.txt
- group: agent
  href: https://artifacts.apis.io/dailypay/agentic-access/dailypay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dailypay-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/dailypay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/dailypay/terms/dailypay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dailypay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dailypay/privacy/dailypay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dailypay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dailypay/eligibility/dailypay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dailypay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dailypay/ai-preferences/dailypay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dailypay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dailypay/data-license/dailypay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dailypay-data-license.yml
created: '2026-08-01'
description: DailyPay is an on-demand pay (earned wage access) platform that lets employees access wages they have already earned before the scheduled payday. The company sells to employers across healthcare, retail, restaurants, manufacturing, hospitality and the public sector, and integrates with 180+ HCM, payroll and time-management systems. Its developer surface — the DailyPay REST API — is a json:api-shaped OAuth 2.0 / OpenID Connect API covering people, jobs, organizations, paychecks, accounts (including the EARNINGS_BALANCE account that carries available earnings), transfers and PCI-scoped debit-card tokenization, complemented by DailyPay Elements, a set of hosted drop-in iframe components for embedding on-demand pay into partner applications.
image: https://developer.dailypay.com/static/svgs/dp_text.svg
layout: provider
mcp_servers:
- description: Remote MCP server at developer.dailypay.com.
  name: DailyPay MCP Server
  slug: dailypay-mcp-yml
modified: '2026-08-01'
name: DailyPay
nav: Providers
network: true
overview: 'DailyPay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Card Tokenization API, Health API, and 5 more. Tagged areas include Company, Payments, Payroll, Human Resources, and Earned Wage Access.


  The DailyPay catalog on APIs.io includes 1 Spectral governance ruleset.


  DailyPay''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 40 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: DailyPay API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: dailypay-rules
scopes:
- name: DailyPay Scopes
  scope_count: 5
  slug: dailypay-scopes
  summary_line: 5 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.24
      facet: regulatory
      mean: 19.5
      score: 47.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.46
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 62.1
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 59.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dailypay/dailypay-2026-08-07T164026.png
security:
- kind: authentication
  name: DailyPay Authentication
  slug: dailypay-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: DailyPay Domain Security
  slug: dailypay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DailyPay Vulnerability Disclosure
  slug: dailypay-vulnerability-disclosure
  summary_line: Hackerone · security.txt
- kind: trust-center
  name: DailyPay Trust Center
  slug: dailypay-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 4
skills:
- name: Add a payout account (bank or debit card)
  slug: dailypay-add-payout-account
  url: https://artifacts.apis.io/dailypay/skills/dailypay-add-payout-account.md
- name: Authenticate against the DailyPay REST API
  slug: dailypay-authenticate
  url: https://artifacts.apis.io/dailypay/skills/dailypay-authenticate.md
- name: Check a worker's available DailyPay earnings
  slug: dailypay-check-available-earnings
  url: https://artifacts.apis.io/dailypay/skills/dailypay-check-available-earnings.md
- name: Request an on-demand pay transfer
  slug: dailypay-request-transfer
  url: https://artifacts.apis.io/dailypay/skills/dailypay-request-transfer.md
slug: dailypay
tags:
- Company
- Payments
- Payroll
- Human Resources
- Earned Wage Access
- On-Demand Pay
- Financial Services
- Fintech
- Money Transfer
- Benefits
website: https://www.dailypay.com/
---
