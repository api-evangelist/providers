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
  band_gated_from: agent-native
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: Moesif Agentic Access
  operation_count: 87
  slug: moesif-agentic-access
  summary_line: 87 operations · 46 acting
api_count: 1
apis:
- description: The Moesif Collector API is the high-volume ingestion endpoint that receives API event data from server, client, and gateway SDKs. It accepts HTTP API call records, user/company entity updates, and cu
  name: Moesif Collector API
  slug: collector
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Applications API from Moesif — 2 operation(s) for applications.
  name: Moesif Applications API
  phrasing_intents:
  - id: addApp
    intent: Create an app in an organization
    question: How do I add a new app to my organization?
  - id: getApps
    intent: List apps in an organization
    question: Which apps exist in my organization?
  - id: updateApp
    intent: Update an app's settings
    question: How do I rename an app in my organization?
  - id: deleteApp
    intent: Delete an app from an organization
    question: How do I remove an app from my organization?
  phrasing_ops: 4
  slug: moesif-applications-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Balance Transactions API from Moesif — 1 operation(s) for balance transactions.
  name: Moesif Balance Transactions API
  phrasing_intents:
  - id: createBalanceTransaction
    intent: Report a balance transaction
    question: How do I report a usage credit to a company's balance in Moesif?
  phrasing_ops: 1
  slug: moesif-balance-transactions-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Billing Meters API from Moesif — 2 operation(s) for billing meters.
  name: Moesif Billing Meters API
  phrasing_intents:
  - id: listMeters
    intent: List billing meters
    question: Which billing meters exist in my organization?
  - id: getMeter
    intent: Get a billing meter
    question: How do I look up one billing meter by id?
  - id: deleteMeter
    intent: Delete a billing meter
    question: How do I delete a billing meter?
  phrasing_ops: 3
  slug: moesif-billing-meters-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Billing Reports API from Moesif — 2 operation(s) for billing reports.
  name: Moesif Billing Reports API
  phrasing_intents:
  - id: getBillingReports
    intent: Query billing report history
    question: Did a billing report to my external provider succeed?
  - id: getBillingReportsMetrics
    intent: Get billing report values for a time range
    question: What were the billing report values for a meter over a time range?
  phrasing_ops: 2
  slug: moesif-billing-reports-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Cohorts API from Moesif — 3 operation(s) for cohorts.
  name: Moesif Cohorts API
  phrasing_intents:
  - id: createCohort
    intent: Create a new cohort
    question: How do I build a new cohort of users for custom reports in Moesif?
  - id: getCohorts
    intent: List cohorts
    question: Which cohorts exist in my organization?
  - id: updateCohort
    intent: Update a cohort
    question: How do I change the criteria of an existing cohort?
  - id: getCohort
    intent: Get a cohort
    question: What are the criteria of a specific cohort?
  - id: deleteCohort
    intent: Delete a cohort
    question: How do I delete a cohort I no longer need?
  - id: deleteCohortSampleRate
    intent: Remove a cohort's sample rate
    question: How do I stop sampling a cohort and include all its members?
  phrasing_ops: 6
  slug: moesif-cohorts-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Companies API from Moesif — 5 operation(s) for companies.
  name: Moesif Companies API
  phrasing_intents:
  - id: updateCompanies
    intent: Update a company record
    question: How do I change the domain or metadata of a company?
  - id: batchUpdateCompanies
    intent: Update many companies at once
    question: Can I update a list of companies in one request?
  - id: getCompany
    intent: Get a company record
    question: What details are stored for a company?
  - id: deleteCompany
    intent: Delete a company
    question: How do I remove a company record?
  - id: countCompanies
    intent: Count companies in an app
    question: How many companies are in my app?
  - id: searchCompanyMetrics
    intent: Search company metrics
    question: Which companies had the most activity between two dates?
  phrasing_ops: 6
  slug: moesif-companies-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Dashboards API from Moesif — 7 operation(s) for dashboards.
  name: Moesif Dashboards API
  phrasing_intents:
  - id: deleteDashboards
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer use?
  - id: copyDashboard
    intent: Copy a dashboard to another app
    question: How do I duplicate a dashboard into a different application?
  - id: createDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard?
  - id: getDashboards
    intent: List dashboards in an app
    question: Which dashboards exist in my application?
  - id: copyAllDashboards
    intent: Copy all dashboards to another app
    question: How do I copy every dashboard from one app to another?
  - id: updateDashboard
    intent: Update a dashboard
    question: How do I rename a dashboard or change its sort order?
  - id: deleteDashboard
    intent: Delete a dashboard
    question: How do I permanently get rid of a Moesif dashboard I no longer need?
  - id: cascadeDeleteDashboard
    intent: Cascade-delete a dashboard
    question: How do I delete a dashboard and everything it depends on?
  phrasing_ops: 10
  slug: moesif-dashboards-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Email Templates API from Moesif — 2 operation(s) for email templates.
  name: Moesif Email Templates API
  phrasing_intents:
  - id: createEmailTemplate
    intent: Create an email template
    question: How do I create a new email template for a cohort?
  - id: getEmailTemplates
    intent: List email templates
    question: Which email templates are set up for my cohort?
  - id: updateEmailTemplate
    intent: Update an email template
    question: Can I change the content of an existing email template?
  - id: getEmailTemplate
    intent: Get an email template
    question: What content and addresses does a specific email template have?
  - id: deleteEmailTemplate
    intent: Delete an email template
    question: Can I delete an email template I no longer use?
  phrasing_ops: 5
  slug: moesif-email-templates-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Governance Rules API from Moesif — 2 operation(s) for governance rules.
  name: Moesif Governance Rules API
  phrasing_intents:
  - id: createGovernanceRule
    intent: Create a governance rule
    question: How do I block requests that match a certain pattern?
  - id: getGovernanceRules
    intent: List governance rules
    question: Which governance rules are configured for my organization?
  - id: updateGovernanceRule
    intent: Update a governance rule
    question: Can I change the response a governance rule sends?
  - id: getGovernanceRule
    intent: Get a governance rule
    question: Can I look up one governance rule?
  - id: deleteGovernanceRule
    intent: Delete a governance rule
    question: Can I delete a governance rule?
  phrasing_ops: 5
  slug: moesif-governance-rules-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Metrics API from Moesif — 4 operation(s) for metrics.
  name: Moesif Metrics API
  phrasing_intents:
  - id: countEvents
    intent: Count events in an organization
    question: How many events did my organization record over a date range?
  - id: getEvent
    intent: Get one event by ID
    question: How do I fetch a single event by its ID?
  - id: searchEvents
    intent: Search events in an organization
    question: How do I find specific API requests in my Moesif organization over a date range?
  - id: searchPublicWorkspaces
    intent: Search events in a saved public workspace
    question: How do I search events in a saved public workspace?
  phrasing_ops: 4
  slug: moesif-metrics-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Product Catalog API from Moesif — 4 operation(s) for product catalog.
  name: Moesif Product Catalog API
  phrasing_intents:
  - id: createMoesifPlan
    intent: Create a billing plan
    question: How do I add a new plan to the product catalog?
  - id: listMoesifPlans
    intent: List billing plans
    question: What billing plans are available for my organization?
  - id: getMoesifPlan
    intent: Get a billing plan
    question: What are the details of one plan in the catalog?
  - id: deleteMoesifPlan
    intent: Delete a billing plan
    question: How do I remove a plan from the catalog?
  - id: updateMoesifPlan
    intent: Update a billing plan
    question: How do I change an existing plan's prices?
  - id: createMoesifPrice
    intent: Create a price tier
    question: How do I add a tiered price to a plan?
  - id: listMoesifPrices
    intent: List prices for billing plans
    question: What are the per-unit prices for my billing plans?
  - id: getMoesifPrice
    intent: Get a price tier
    question: What are the details of one price tier?
  phrasing_ops: 10
  slug: moesif-product-catalog-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Properties API from Moesif — 7 operation(s) for properties.
  name: Moesif Properties API
  phrasing_intents:
  - id: getProperties
    intent: Get the property mapping for companies
    question: Which fields are mapped for my company records?
  - id: getSearch~MappingsCompanymetricsProperties
    intent: Get the property mapping for CompanyMetrics
    question: What properties are mapped to company-level metrics in Moesif?
  - id: getSearch~MappingsEventsProperties
    intent: Get the property mapping for events
    question: Which fields are mapped for my tracked events?
  - id: getRequestBodyProperties
    intent: Get the property mapping for event request bodies
    question: Which fields are mapped for the request body of my tracked events?
  - id: getResponseBodyProperties
    intent: Get the property mapping for event response bodies
    question: Which fields are mapped for the response body of my tracked events?
  - id: getSearch~MappingsUsermetricsProperties
    intent: Get the property mapping for user metrics
    question: Which fields are mapped for my user metrics?
  - id: getSearch~MappingsUsersProperties
    intent: Get the property mapping for Users
    question: Which user properties are mapped for my app?
  phrasing_ops: 7
  slug: moesif-properties-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Subscriptions API from Moesif — 4 operation(s) for subscriptions.
  name: Moesif Subscriptions API
  phrasing_intents:
  - id: getCompanySubscriptions
    intent: List a company's subscriptions
    question: What subscriptions does a company have?
  - id: createSubscription
    intent: Create or update a subscription
    question: How do I create a subscription with its items and payment status?
  - id: batchCreateSubscriptions
    intent: Create or update subscriptions in bulk
    question: Can I create many subscriptions at once?
  - id: getSubscription
    intent: Get a subscription
    question: What are the details of one subscription?
  phrasing_ops: 4
  slug: moesif-subscriptions-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  description: The Users API from Moesif — 5 operation(s) for users.
  name: Moesif Users API
  phrasing_intents:
  - id: countUsers
    intent: Count users in an app
    question: How many users exist in my Moesif app?
  - id: searchUserMetrics
    intent: Search user metrics across time
    question: How do I see user activity metrics for a date range?
  - id: updateUsers
    intent: Update a single user
    question: How do I change a user's name or email?
  - id: batchUpdateUsers
    intent: Update many users at once
    question: Can I update a list of users in one request?
  - id: getUser
    intent: Get a single user
    question: What are the details of one user?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my app?
  phrasing_ops: 6
  slug: moesif-users-api
- baseURL: https://api.moesif.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Workspaces API from Moesif — 8 operation(s) for workspaces.
  name: Moesif Workspaces API
  phrasing_intents:
  - id: getWorkspaceToken
    intent: Get a new workspace access token
    question: How do I get a fresh access token for a workspace?
  - id: getPublicWorkspace
    intent: Look up a public workspace
    question: Can I look up a public workspace by its ID?
  - id: createWorkspace
    intent: Create a new workspace
    question: How do I create a new workspace for my team?
  - id: getWorkspaces
    intent: List workspaces in an organization
    question: Which workspaces exist in my organization?
  - id: getWorkspaceTemplates
    intent: List workspace templates
    question: What workspace templates are available for my organization?
  - id: updateWorkspace
    intent: Update a workspace
    question: How do I change the name or colors of an existing workspace?
  - id: getWorkspace
    intent: Get a workspace
    question: How do I view the details of one workspace?
  - id: deleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace I no longer use?
  phrasing_ops: 14
  slug: moesif-workspaces-api
artifact_total: 77
collections:
- collection_type: open
  name: Management Applications API
  slug: open-moesif-applications-api
- collection_type: open
  name: Management Applications Balance Transactions API
  slug: open-moesif-balance-transactions-api
- collection_type: open
  name: Management Applications Billing Meters API
  slug: open-moesif-billing-meters-api
- collection_type: open
  name: Management Applications Billing Reports API
  slug: open-moesif-billing-reports-api
- collection_type: open
  name: Management Applications Cohorts API
  slug: open-moesif-cohorts-api
- collection_type: open
  name: Management Applications Companies API
  slug: open-moesif-companies-api
- collection_type: open
  name: Management Applications Dashboards API
  slug: open-moesif-dashboards-api
- collection_type: open
  name: Management Applications Email Templates API
  slug: open-moesif-email-templates-api
- collection_type: open
  name: Management Applications Governance Rules API
  slug: open-moesif-governance-rules-api
- collection_type: open
  name: Management Applications Metrics API
  slug: open-moesif-metrics-api
- collection_type: open
  name: Management Applications Product Catalog API
  slug: open-moesif-product-catalog-api
- collection_type: open
  name: Management Applications Properties API
  slug: open-moesif-properties-api
- collection_type: open
  name: Management Applications Subscriptions API
  slug: open-moesif-subscriptions-api
- collection_type: open
  name: Management Applications Users API
  slug: open-moesif-users-api
- collection_type: open
  name: Management Applications Workspaces API
  slug: open-moesif-workspaces-api
- collection_type: open
  name: Management API
  slug: open-moesif
common:
- group: commercial
  href: https://artifacts.apis.io/moesif/plans/moesif-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moesif-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moesif/rate-limits/moesif-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moesif-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moesif/finops/moesif-finops.yml
  title: ''
  type: FinOps
  url: finops/moesif-finops.yml
- group: design
  href: https://artifacts.apis.io/moesif/rules/moesif-rules.yml
  title: ''
  type: Spectral
  url: rules/moesif-rules.yml
- group: design
  href: https://artifacts.apis.io/moesif/json-ld/moesif-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/moesif-context.jsonld
- group: design
  href: https://artifacts.apis.io/moesif/vocabulary/moesif-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moesif-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/moesif/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moesif/data-model/moesif-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moesif-data-model.yml
- group: design
  href: https://artifacts.apis.io/moesif/conformance/moesif-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moesif-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moesif/llms/moesif-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moesif-llms.txt
- group: agent
  href: https://artifacts.apis.io/moesif/mcp/moesif-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moesif-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moesif/well-known/moesif-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moesif-well-known.yml
- group: other
  href: https://artifacts.apis.io/moesif/hosts/moesif-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moesif-hosts.yml
- group: build
  href: https://artifacts.apis.io/moesif/packages/moesif-packages.yml
  title: ''
  type: Packages
  url: packages/moesif-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.moesif.com/extensions/support
- group: auth
  title: ''
  type: Security
  url: https://www.moesif.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.moesif.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.moesif.net
- group: agent
  href: https://artifacts.apis.io/moesif/agentic-access/moesif-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moesif-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moesif/security/moesif-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moesif-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moesif/authentication/moesif-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moesif-authentication.yml
- group: auth
  href: https://artifacts.apis.io/moesif/scopes/moesif-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/moesif-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moesif
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moesif
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/moesif
- group: company
  title: ''
  type: Website
  url: https://www.moesif.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.moesif.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.moesif.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.moesif.com/price
- group: start
  title: ''
  type: Signup
  url: https://www.moesif.com/wrap
- group: start
  title: ''
  type: GettingStarted
  url: https://www.moesif.com/docs/getting-started/overview/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.moesif.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moesif.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moesif.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.moesif.com/blog
- group: build
  title: ''
  type: SDKs
  url: https://www.moesif.com/docs/server-integration/
- group: build
  title: Node.js Middleware
  type: SDKs
  url: https://github.com/Moesif/moesif-nodejs
- group: build
  title: Python Django Middleware
  type: SDKs
  url: https://github.com/Moesif/moesifdjango
- group: build
  title: Python WSGI Middleware
  type: SDKs
  url: https://github.com/Moesif/moesifwsgi
- group: build
  title: Python Tornado Middleware
  type: SDKs
  url: https://github.com/Moesif/moesiftornado
- group: build
  title: Python Requests Middleware
  type: SDKs
  url: https://github.com/Moesif/moesifpythonrequest
- group: build
  title: Java Servlet SDK
  type: SDKs
  url: https://github.com/Moesif/moesif-servlet
- group: build
  title: .NET Middleware
  type: SDKs
  url: https://github.com/Moesif/moesif-dotnet
- group: build
  title: Go Middleware
  type: SDKs
  url: https://github.com/Moesif/moesifmiddleware-go
- group: build
  title: PHP Laravel Middleware
  type: SDKs
  url: https://github.com/Moesif/moesif-laravel
- group: build
  title: PHP Slim Middleware
  type: SDKs
  url: https://github.com/Moesif/moesif-slim
- group: build
  title: Ruby Rack Middleware
  type: SDKs
  url: https://github.com/Moesif/moesif-rack
- group: build
  title: Scala Play Filter
  type: SDKs
  url: https://github.com/Moesif/moesif-play-filter
- group: build
  title: Android SDK
  type: SDKs
  url: https://github.com/Moesif/moesif-android
- group: build
  title: Browser JavaScript Library
  type: SDKs
  url: https://github.com/Moesif/moesif-browser-js
- group: build
  title: AWS Lambda Node.js
  type: SDKs
  url: https://github.com/Moesif/moesif-aws-lambda-nodejs
- group: build
  title: AWS Lambda Python
  type: SDKs
  url: https://github.com/Moesif/moesif-aws-lambda-python
- group: build
  title: AWS Lambda Go
  type: SDKs
  url: https://github.com/Moesif/moesif-aws-lambda-go
- group: build
  title: Cloudflare Workers
  type: Plugin
  url: https://github.com/Moesif/moesif-cloudflare
- group: build
  title: Kong Gateway
  type: Plugin
  url: https://github.com/Moesif/kong-plugin-moesif
- group: build
  title: NGINX / OpenResty
  type: Plugin
  url: https://github.com/Moesif/lua-resty-moesif
- group: build
  title: Express Gateway
  type: Plugin
  url: https://github.com/Moesif/express-gateway-plugin-moesif
- group: build
  title: Auth0 Logs to Moesif
  type: Tools
  url: https://github.com/Moesif/auth0-logs-to-moesif
- group: build
  title: Developer Portal Reference Implementation
  type: Sample
  url: https://github.com/Moesif/moesif-developer-portal
- group: other
  href: https://artifacts.apis.io/moesif/capabilities/moesif-capability-edges.yml
  title: Moesif Business Capability Map
  type: CapabilityMap
  url: capabilities/moesif-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/moesif/terms/moesif-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moesif-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moesif/privacy/moesif-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moesif-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moesif/eligibility/moesif-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moesif-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moesif/ai-preferences/moesif-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moesif-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moesif/data-license/moesif-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moesif-data-license.yml
created: '2025-01-08'
description: Moesif is an API analytics, monitoring, monetization, and governance platform for API and AI product teams. The platform unifies API observability (analytics, logs, metrics, traces via OpenTelemetry), usage-based monetization (billing meters, product catalog, prepaid credits, Stripe integration), quotas and governance (rate limiting, contract enforcement), and customer-experience tooling (behavioral cohorts, emails, embedded metrics, developer portal). Moesif has expanded into AI agent and LLM analytics with usage-based billing for AI apps, GenAI-powered "Ask AI" analytics queries, and content monetization for LLM training.
finops:
- has_sources: true
  method: derived
  name: Moesif Finops
  primary_unit: team member
  service_category: ''
  slug: moesif-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moesif.png
json_schemas:
- name: AddSubscriptionDTO
  property_count: 18
  slug: moesif-add-subscription-dto
- name: AppCreateDTO
  property_count: 4
  slug: moesif-app-create-dto
- name: AppResponseDTO
  property_count: 8
  slug: moesif-app-response-dto
- name: AppUpdateDTO
  property_count: 4
  slug: moesif-app-update-dto
- name: BillingMeterDocument
  property_count: 11
  slug: moesif-billing-meter-document
- name: BillingMetricResponse
  property_count: 1
  slug: moesif-billing-metric-response
- name: BillingReportBalanceTransCreate
  property_count: 8
  slug: moesif-billing-report-balance-trans-create
- name: BillingReport
  property_count: 29
  slug: moesif-billing-report
- name: CohortCreateItem
  property_count: 12
  slug: moesif-cohort-create-item
- name: CohortDocument
  property_count: 18
  slug: moesif-cohort-document
- name: CohortUpdateItem
  property_count: 13
  slug: moesif-cohort-update-item
- name: CommentItem
  property_count: 2
  slug: moesif-comment-item
- name: CompanyUpdateDTO
  property_count: 5
  slug: moesif-company-update-dto
- name: DashboardDocument
  property_count: 13
  slug: moesif-dashboard-document
- name: DashboardUpdateItem
  property_count: 7
  slug: moesif-dashboard-update-item
- name: EmailTemplateCreateItem
  property_count: 8
  slug: moesif-email-template-create-item
- name: EmailTemplateUpdateItem
  property_count: 8
  slug: moesif-email-template-update-item
- name: eventResponseDTO
  property_count: 3
  slug: moesif-event-response-dto
- name: GovernanceRuleCreateItem
  property_count: 13
  slug: moesif-governance-rule-create-item
- name: GovernanceRuleUpdateItem
  property_count: 13
  slug: moesif-governance-rule-update-item
- name: GovernanceRulesDocument
  property_count: 17
  slug: moesif-governance-rules-document
- name: MoesifPlan
  property_count: 11
  slug: moesif-moesif-plan
- name: MoesifPrice
  property_count: 17
  slug: moesif-moesif-price
- name: object
  property_count: 0
  slug: moesif-object
- name: searchEventsResponseDTO
  property_count: 3
  slug: moesif-search-events-response-dto
- name: SignedTokenDTO
  property_count: 3
  slug: moesif-signed-token-dto
- name: SubscriptionDTO
  property_count: 22
  slug: moesif-subscription-dto
- name: userResponseDTO
  property_count: 3
  slug: moesif-user-response-dto
- name: UserUpdateDTO
  property_count: 11
  slug: moesif-user-update-dto
- name: WorkspaceCreateItem
  property_count: 12
  slug: moesif-workspace-create-item
- name: WorkspaceDocument
  property_count: 21
  slug: moesif-workspace-document
- name: WorkspaceUpdateItem
  property_count: 8
  slug: moesif-workspace-update-item
jsonld:
- class_count: 89
  name: Moesif Context
  property_count: 273
  slug: moesif-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.moesif.com over HTTP.
  name: Moesif MCP Server
  slug: moesif
modified: '2026-05-22'
name: Moesif
nav: Providers
network: true
overview: 'Moesif publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Applications API, Balance Transactions API, Billing Meters API, and 13 more. Tagged areas include Analytics, Monitoring, Monetization, Governance, and Observability.


  The Moesif catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Moesif''s developer surface includes support, authentication, documentation, API reference, pricing, signup flow, getting-started guide, and 58 more developer resources.'
plans:
- name: Moesif Plans Pricing
  plan_count: 3
  slug: moesif-plans-pricing
- name: Moesif Price Estimates
  plan_count: 0
  slug: moesif-price-estimates
random_paper: 3
rate_limits:
- limit_count: 5
  name: Moesif Rate Limits
  slug: moesif-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Moesif API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 9
  slug: moesif-rules
scopes:
- name: Moesif Scopes
  scope_count: 71
  slug: moesif-scopes
  summary_line: 71 scopes · password
score:
  band: exemplar
  composite: 72.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 65.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.45
  coverage:
    artifact_dirs: 41
    catalog_earned: 80.0
    catalog_earned_first_party: 12.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 33.3
    contract_quality: 75.2
    developer_ergonomics: 69.2
    discoverability: 76.7
    operational_transparency: 33.3
  previous_composite: 72.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/moesif/moesif-2026-06-20T185704.png
security:
- kind: authentication
  name: Moesif Authentication
  slug: moesif-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Moesif Domain Security
  slug: moesif-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: moesif-create-plan-with-price
  slug: moesif-create-plan-with-price
  url: https://artifacts.apis.io/moesif/skills/moesif-create-plan-with-price.md
- name: moesif-subscription-management
  slug: moesif-subscription-management
  url: https://artifacts.apis.io/moesif/skills/moesif-subscription-management.md
slug: moesif
tags:
- Analytics
- Monitoring
- Monetization
- Governance
- Observability
- Billing
- AI Agents
- LLM Analytics
- OpenTelemetry
- Developer Portal
- Platform
- Insights
- Developer Tools
website: https://www.moesif.com/
---
