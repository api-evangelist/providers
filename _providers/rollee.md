---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Rollee Agentic Access
  operation_count: 68
  slug: rollee-agentic-access
  summary_line: 68 operations · 23 acting
api_count: 2
apis:
- description: 'Connect a worker''s accounts and retrieve normalized income, employment, transactions, activity, assets, banking info, documents, and vehicle data across 70+ gig-economy, tax, payroll, and wallet data '
  name: Rollee User API
  slug: rollee-user-api-2
- description: Company-side (employer / fleet) API to manage companies and company accounts and retrieve employees, absences, employment, income, activity, banking info, documents, trips, vehicles, and wallet data f
  name: Rollee Company API
  slug: rollee-company-api-2
- baseURL: https://api.getrollee.com/api/v0.5
  baseurl_source: declared
  description: The Accounts API from Rollee — 5 operation(s) for accounts.
  name: Rollee Accounts API
  phrasing_intents:
  - id: getAccountsById
    intent: Get an individual account's details
    question: What information is stored on a single user account?
  - id: deleteAccountsById
    intent: Delete a user account
    question: How do I permanently delete a user's account?
  - id: postAccountsByIdApproveDevice
    intent: Approve a new device login
    question: How do I approve a new device so a user can log in from it?
  - id: postAccountsByIdDisconnect
    intent: Disconnect an account from updates
    question: How do I stop Rollee from updating an account?
  - id: postAccountsByIdReconnect
    intent: Start a reconnect session for an account
    question: How do I start the process of reconnecting a disconnected account?
  - id: getUsersByIdAccounts
    intent: List a user's accounts
    question: Which accounts belong to a given user?
  phrasing_ops: 6
  slug: rollee-accounts-api
- baseURL: https://api.getrollee.com/api/company/v0.5
  baseurl_source: contract
  description: The Authentication API from Rollee — 1 operation(s) for authentication.
  name: Rollee Authentication API
  phrasing_intents:
  - id: getTokenRefresh
    intent: Get a new JWT token
    question: How do I refresh my JWT token before it expires?
  phrasing_ops: 1
  slug: rollee-authentication-api
- baseURL: https://api.getrollee.com/api/company/v0.5
  baseurl_source: contract
  description: The Companies API from Rollee — 3 operation(s) for companies.
  name: Rollee Companies API
  phrasing_intents:
  - id: getCompanies
    intent: List companies
    question: Which companies are associated with a person?
  - id: postCompanies
    intent: Create a company
    question: How do I add a new company to my account?
  - id: deleteCompanies:id
    intent: Delete a company
    question: Can I permanently remove a company that belongs to my client account in Rollee?
  - id: getCompaniesById
    intent: Get a company's info
    question: What details are stored for one company?
  phrasing_ops: 4
  slug: rollee-companies-api
- baseURL: https://api.getrollee.com/api/company/v0.5
  baseurl_source: contract
  description: The Company accounts API from Rollee — 3 operation(s) for company accounts.
  name: Rollee Company accounts API
  phrasing_intents:
  - id: getCompaniesByIdCompanyAccounts
    intent: List a company's connected accounts
    question: Which bank accounts are connected to a company?
  - id: getCompanyAccountsById
    intent: Get a company account
    question: What are the details of one company account?
  - id: postCompanyAccountsByIdReconnect
    intent: Start a reconnect session for a company account
    question: How do I reconnect a company account?
  phrasing_ops: 3
  slug: rollee-company-accounts-api
- baseURL: https://api.getrollee.com/api/v0.5
  baseurl_source: declared
  description: The Data settings API from Rollee — 1 operation(s) for data settings.
  name: Rollee Data settings API
  phrasing_intents:
  - id: getDataSettings
    intent: Get data collection settings
    question: Which data collection settings are currently enabled for my account?
  phrasing_ops: 1
  slug: rollee-data-settings-api
- baseURL: https://api.getrollee.com/api/v0.5
  baseurl_source: declared
  description: The Data sources API from Rollee — 1 operation(s) for data sources.
  name: Rollee Data sources API
  phrasing_intents:
  - id: getDataSources
    intent: List data sources available to a partner
    question: Which data sources can my partner account connect to?
  phrasing_ops: 1
  slug: rollee-data-sources-api
- baseURL: https://api.getrollee.com/api/company/v0.5
  baseurl_source: contract
  description: The Employer endpoints API from Rollee — 2 operation(s) for employer endpoints.
  name: Rollee Employer endpoints API
  phrasing_intents:
  - id: getCompanyAccountsByIdAbsences
    intent: Get a company's absence records
    question: How do I pull absence data for a company over a date range?
  - id: getCompanyAccountsByIdEmployees
    intent: List a company's employees
    question: How do I get the employees of a company account?
  phrasing_ops: 2
  slug: rollee-employer-endpoints-api
- baseURL: https://api.getrollee.com/api/v0.5
  baseurl_source: declared
  description: The Endpoints API from Rollee — 16 operation(s) for endpoints.
  name: Rollee Endpoints API
  phrasing_intents:
  - id: getAccountsByIdActivity
    intent: Get an account's activity
    question: What has an account done recently?
  - id: getAccountsByIdAssets
    intent: Get an account's assets
    question: What assets does an account hold?
  - id: getAccountsByIdBankingInfo
    intent: Get an account's bank information
    question: What bank account is an account linked to?
  - id: getAccountsByIdBonuses
    intent: Get an account's bonuses
    question: What bonuses has an account earned?
  - id: getAccountsByIdDocuments
    intent: Get an account's documents
    question: What documents are on file for an account?
  - id: getAccountsByIdEmployment
    intent: Get an account's employment history
    question: What employment history does an account have?
  - id: getAccountsByIdIncome
    intent: Get an account's income
    question: How much has an account earned?
  - id: getAccountsByIdOrders
    intent: Get an account's orders
    question: What orders has an account placed?
  phrasing_ops: 16
  slug: rollee-endpoints-api
- baseURL: https://api.getrollee.com/api/company/v0.5
  baseurl_source: contract
  description: The Fleet endpoints API from Rollee — 10 operation(s) for fleet endpoints.
  name: Rollee Fleet endpoints API
  phrasing_intents:
  - id: getCompanyAccountsByIdActivity
    intent: Get a company's activity
    question: What has a company account been doing recently?
  - id: getCompanyAccountsByIdBankingInfo
    intent: Get a company's bank details
    question: Where is a company's bank account set up?
  - id: getCompanyAccountsByIdDocuments
    intent: List a company's documents
    question: What documents are on file for a company account?
  - id: getCompanyAccountsByIdEmployment
    intent: Get a company's employment information
    question: What does a company's employment data show?
  - id: getCompanyAccountsByIdIncome
    intent: Get a company's income information
    question: What income has a company made?
  - id: getCompanyAccountsByIdPerformance
    intent: Get a company's performance
    question: How is a company performing?
  - id: getCompanyAccountsByIdProfiles
    intent: Get a company's profiles
    question: What profiles are on a company account?
  - id: getCompanyAccountsByIdTrips
    intent: Get a company's trips
    question: What trips has a company taken?
  phrasing_ops: 10
  slug: rollee-fleet-endpoints-api
- baseURL: https://api.getrollee.com/api/company/v0.5
  baseurl_source: contract
  description: The Sessions API from Rollee — 1 operation(s) for sessions.
  name: Rollee Sessions API
  phrasing_intents:
  - id: postSessionsBySessionRefresh
    intent: Refresh an expired session
    question: How do I get a new session token after my session expired?
  phrasing_ops: 1
  slug: rollee-sessions-api
- baseURL: https://api.getrollee.com/api/company/v0.5
  baseurl_source: contract
  description: The Users API from Rollee — 4 operation(s) for users.
  name: Rollee Users API
  phrasing_intents:
  - id: getUsersById
    intent: Get a user's profile
    question: How do I look up one user's profile by id?
  - id: putUsersById
    intent: Update a user's metadata
    question: Can I update the metadata on an existing user?
  - id: deleteUsersById
    intent: Delete a user and their accounts
    question: How do I delete a user and all of their associated accounts?
  - id: getUsers
    intent: List all users
    question: Which users exist in the platform?
  - id: postUsers
    intent: Create a user
    question: How do I create a new user?
  - id: getUsersByIdPerformanceIndex
    intent: Get a user's performance index
    question: What is a gig economy worker's performance index?
  - id: postUsersByIdSessionsNew
    intent: Create a session for a user
    question: How do I create a session for a user?
  phrasing_ops: 7
  slug: rollee-users-api
- baseURL: https://api.getrollee.com/api/company/v0.5
  baseurl_source: contract
  description: The Webhooks API from Rollee — 11 operation(s) for webhooks.
  name: Rollee Webhooks API
  phrasing_intents:
  - id: putCompanyV05WebhooksAccounts
    intent: Configure webhooks for company account events
    question: How do I get notified when new data is fetched for my company accounts?
  - id: putCompanyV05WebhooksEndpoints
    intent: Configure webhooks for endpoint events
    question: How do I receive notifications when new data is fetched for a specific endpoint?
  - id: putCompanyV05WebhooksMultiEndpoints
    intent: Configure webhooks for multiple endpoints (company)
    question: How do I receive multi-endpoint webhooks for my company's connected platforms?
  - id: getWebhooks
    intent: List company account webhooks (v0.5)
    question: Which webhooks are configured for my company accounts?
  - id: putWebhooksAccounts
    intent: Configure webhooks for users' accounts
    question: How do I receive events for the users' accounts?
  - id: putWebhooksEndpoints
    intent: Configure webhooks for endpoint events
    question: How do I get notified when new data is fetched for a specific account?
  - id: putWebhooksMultiEndpoints
    intent: Configure webhooks for multiple endpoints (user)
    question: How do I receive webhooks for several endpoints for my connected platforms?
  - id: putWebhooksRolleeConnectEvents
    intent: Configure webhooks for connect events
    question: How do I get notified when a user connects their account?
  phrasing_ops: 11
  slug: rollee-webhooks-api
artifact_total: 48
asyncapis:
- description: ''
  name: Rollee Webhooks
  slug: rollee-webhooks
common:
- group: other
  href: https://artifacts.apis.io/rollee/capabilities/rollee-capability-edges.yml
  title: Rollee Business Capability Map
  type: CapabilityMap
  url: capabilities/rollee-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rollee/agentic-access/rollee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rollee-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rollee/rules/rollee-rules.yml
  title: ''
  type: Spectral
  url: rules/rollee-rules.yml
- group: design
  href: https://artifacts.apis.io/rollee/json-ld/rollee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rollee-context.jsonld
- group: design
  href: https://artifacts.apis.io/rollee/vocabulary/rollee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rollee-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/rollee/hosts/rollee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rollee-hosts.yml
- group: other
  href: https://artifacts.apis.io/rollee/vendors/rollee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rollee-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getrollee.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.getrollee.com/company/newsroom
- group: auth
  href: https://artifacts.apis.io/rollee/security/rollee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rollee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rollee/security/rollee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rollee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getrollee.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.getrollee.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.getrollee.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.getrollee.com/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.getrollee.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.getrollee.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.getrollee.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.getrollee.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getrollee.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getrollee.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rollee
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.getrollee.com/changelog
- group: agent
  href: https://artifacts.apis.io/rollee/llms/rollee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rollee-llms.txt
- group: agent
  href: https://artifacts.apis.io/rollee/mcp/rollee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rollee-mcp.yml
- group: auth
  href: https://artifacts.apis.io/rollee/authentication/rollee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rollee-authentication.yml
- group: design
  href: https://artifacts.apis.io/rollee/conventions/rollee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rollee-conventions.yml
- group: operate
  href: https://artifacts.apis.io/rollee/changelog/rollee-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rollee-changelog.yml
- group: design
  href: https://artifacts.apis.io/rollee/lifecycle/rollee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rollee-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rollee/conformance/rollee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rollee-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.getrollee.com/security
- group: start
  href: https://artifacts.apis.io/rollee/sandbox/rollee-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rollee-sandbox.yml
- group: design
  href: https://artifacts.apis.io/rollee/errors/rollee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rollee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rollee/data-model/rollee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rollee-data-model.yml
- group: design
  href: https://artifacts.apis.io/rollee/asyncapi/rollee-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rollee-webhooks.yml
- group: build
  href: https://artifacts.apis.io/rollee/packages/rollee-packages.yml
  title: ''
  type: Packages
  url: packages/rollee-packages.yml
- group: build
  href: https://artifacts.apis.io/rollee/packages/rollee-packages.yml
  title: ''
  type: SDKs
  url: packages/rollee-packages.yml
- group: design
  href: https://artifacts.apis.io/rollee/components/rollee-components.yml
  title: ''
  type: Components
  url: components/rollee-components.yml
- group: agent
  href: https://artifacts.apis.io/rollee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/rollee/terms/rollee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rollee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rollee/privacy/rollee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rollee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rollee/compliance/rollee-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rollee-compliance.yml
- group: other
  href: https://artifacts.apis.io/rollee/eligibility/rollee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rollee-eligibility.yml
created: '2026-07-17'
description: Rollee is an Open Finance / employment-data platform that lets fintechs, lenders, and HR platforms verify the income, employment, and work history of both salaried and self-employed workers in real time. Through a single API and the embeddable Rollee Connect flow, Rollee aggregates data from 70+ sources — gig-economy platforms (Uber, Bolt, Deliveroo, Just Eat, Stuart, and more), government tax portals, payroll systems, and digital wallets — and normalizes it into a common "Rollee Standard" schema covering income, transactions, employment, activity, assets, banking info, documents, and vehicles. It powers consumer lending, vehicle financing, tenant and income verification, earned-wage access, and recruitment / work-history checks. The platform is ISO 27001 certified and GDPR-compliant, and is backed by Seedcamp and Speedinvest.
image: https://www.getrollee.com/favicon.ico
json_schemas:
- name: account.Account
  property_count: 9
  slug: rollee-account-account
- name: account.CompanyResponse
  property_count: 7
  slug: rollee-account-company-response
- name: go-rl_cmd_api_company_v05_models.ResponseGetUsers
  property_count: 3
  slug: rollee-go-rl-cmd-api-company-v05-models-response-get-users
- name: go-rl_cmd_api_v05_models.User
  property_count: 9
  slug: rollee-go-rl-cmd-api-v05-models-user
- name: models.Account
  property_count: 9
  slug: rollee-models-account
- name: models.CompanyAccountsAbsences
  property_count: 2
  slug: rollee-models-company-accounts-absences
- name: models.CompanyAccountsBanking
  property_count: 2
  slug: rollee-models-company-accounts-banking
- name: models.CompanyAccountsDocuments
  property_count: 2
  slug: rollee-models-company-accounts-documents
- name: models.CompanyAccountsEmployees
  property_count: 2
  slug: rollee-models-company-accounts-employees
- name: models.CompanyAccountsEmployment
  property_count: 2
  slug: rollee-models-company-accounts-employment
- name: models.CompanyAccountsPerformance
  property_count: 2
  slug: rollee-models-company-accounts-performance
- name: models.CompanyAccountsProfiles
  property_count: 2
  slug: rollee-models-company-accounts-profiles
- name: models.CompanyAccountsVehicles
  property_count: 2
  slug: rollee-models-company-accounts-vehicles
- name: models.CompanySessionResponse
  property_count: 3
  slug: rollee-models-company-session-response
- name: models.PerformanceIndices
  property_count: 22
  slug: rollee-models-performance-indices
- name: models.Token
  property_count: 1
  slug: rollee-models-token
- name: std_models.DocumentClientOutput
  property_count: 10
  slug: rollee-std-models-document-client-output
- name: v5.CompanySessionResponse
  property_count: 4
  slug: rollee-v5-company-session-response
- name: v5.DataSettings
  property_count: 3
  slug: rollee-v5-data-settings
- name: v5.DataSource
  property_count: 5
  slug: rollee-v5-data-source
- name: v5.UpdateUserResponse
  property_count: 4
  slug: rollee-v5-update-user-response
- name: v5.UserResponse
  property_count: 8
  slug: rollee-v5-user-response
- name: webhooks.ConfiguredWebhook
  property_count: 8
  slug: rollee-webhooks-configured-webhook
jsonld:
- class_count: 95
  name: Rollee Context
  property_count: 391
  slug: rollee-context
layout: provider
mcp_servers:
- description: Remote MCP server at rollee-api-mcp.getrollee.com over HTTP.
  name: Rollee MCP Server
  slug: rollee-user-api
modified: '2026-07-21'
name: Rollee
nav: Providers
network: true
overview: 'Rollee publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Authentication API, Companies API, and 11 more. Tagged areas include Company, Open Finance, Income Verification, Employment Verification, and Payroll Data.


  The Rollee catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rollee''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, changelog, and 36 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Rollee API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: rollee-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.18
      facet: regulatory
      mean: 18.8
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.82
  coverage:
    artifact_dirs: 39
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 73.6
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rollee/rollee-2026-08-17T081628.png
security:
- kind: authentication
  name: Rollee Authentication
  slug: rollee-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rollee Domain Security
  slug: rollee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Rollee Trust Center
  slug: rollee-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 3
skills:
- name: Connect a company account and read employer data with Rollee
  slug: rollee-connect-company-account
  url: https://artifacts.apis.io/rollee/skills/rollee-connect-company-account.md
- name: Set up Rollee webhooks for async data delivery
  slug: rollee-set-up-webhooks
  url: https://artifacts.apis.io/rollee/skills/rollee-set-up-webhooks.md
- name: Verify a worker's income and employment with Rollee
  slug: rollee-verify-income-and-employment
  url: https://artifacts.apis.io/rollee/skills/rollee-verify-income-and-employment.md
slug: rollee
tags:
- Company
- Open Finance
- Income Verification
- Employment Verification
- Payroll Data
- Gig Economy
- Alternative Data
- Underwriting
- Lending
- Fintech
website: https://www.getrollee.com
---
