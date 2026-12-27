---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 96
  human_in_the_loop: 3
  name: Schematic Agentic Access
  operation_count: 218
  slug: schematic-agentic-access
  summary_line: 218 operations · 96 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The accounts API from Schematic — 12 operation(s) for accounts.
  name: Schematic Accounts API
  phrasing_intents:
  - id: listAccountMembers
    intent: List members of the account
    question: Who are the members of my Schematic account?
  - id: getAccountMember
    intent: Get an account member
    question: What role and permissions does a specific account member have?
  - id: listApiKeys
    intent: List API keys for an environment
    question: Which API keys exist in my current environment?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: getApiKey
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: updateApiKey
    intent: Update an API key
    question: Can I rename an existing API key?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  - id: countApiKeys
    intent: Count API keys in an environment
    question: How many API keys are in my current environment?
  phrasing_ops: 18
  slug: schematic-accounts-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The billing API from Schematic — 17 operation(s) for billing.
  name: Schematic Billing API
  phrasing_intents:
  - id: listCoupons
    intent: List billing coupons
    question: What coupons are currently active in Schematic billing?
  - id: upsertBillingCoupon
    intent: Create or update a billing coupon
    question: How do I create a coupon that gives a percentage off a product?
  - id: upsertBillingCustomer
    intent: Create or update a billing customer
    question: How do I add a customer to my billing system?
  - id: listCustomersWithSubscriptions
    intent: List customers with subscriptions
    question: Which customers have active subscriptions?
  - id: countCustomers
    intent: Count customers
    question: How many customers do I have?
  - id: listInvoices
    intent: List invoices for a subscription
    question: Which invoices have been issued for a customer's subscription?
  - id: upsertInvoice
    intent: Create or update an invoice
    question: How do I record a new invoice for a customer?
  - id: listMeters
    intent: List billing meters
    question: What meters are set up for usage-based billing?
  phrasing_ops: 20
  slug: schematic-billing-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The checkout API from Schematic — 7 operation(s) for checkout.
  name: Schematic Checkout API
  phrasing_intents:
  - id: checkoutInternal
    intent: Upgrade a company's plan at checkout
    question: How do I upgrade a company to a new plan with add-ons and pay in advance?
  - id: getCheckoutData
    intent: Get checkout data for a company
    question: What does a company's checkout look like for a given plan?
  - id: previewCheckoutInternal
    intent: Preview a company's plan upgrade
    question: Can I preview what a company's plan change will cost before applying it?
  - id: managePlan
    intent: Change a company's subscription plan
    question: How do I change a company's plan and add-ons?
  - id: previewManagePlan
    intent: Preview a company's plan change
    question: Can I preview a company's plan change before applying it?
  - id: cancelSubscription
    intent: Cancel a company's subscription
    question: How do I cancel a company's subscription immediately?
  - id: updateCustomerSubscriptionTrialEnd
    intent: Change a customer's trial end date
    question: How do I extend a customer's trial end date?
  phrasing_ops: 7
  slug: schematic-checkout-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The companies API from Schematic — 29 operation(s) for companies.
  name: Schematic Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies are on a given plan?
  - id: upsertCompany
    intent: Create or update a company
    question: How do I create a company from its keys?
  - id: getCompany
    intent: Get a company
    question: What are the details of one company?
  - id: deleteCompany
    intent: Delete a company
    question: How do I delete a company and its subscription?
  - id: countCompanies
    intent: Count companies
    question: How many companies are on a given plan?
  - id: createCompany
    intent: Create a company from its keys
    question: How do I create a company when I only have its keys?
  - id: deleteCompanyByKeys
    intent: Delete a company by its keys
    question: How do I delete a company when I only know its keys?
  - id: lookupCompany
    intent: Look up a company by its keys
    question: How do I find a company from its keys?
  phrasing_ops: 36
  slug: schematic-companies-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The components API from Schematic — 4 operation(s) for components.
  name: Schematic Components API
  phrasing_intents:
  - id: listComponents
    intent: List components
    question: Which components are in my Schematic workspace?
  - id: createComponent
    intent: Create a component
    question: How do I add a new component to a workspace?
  - id: getComponent
    intent: Get a component
    question: What is the AST of a given component?
  - id: updateComponent
    intent: Update a component
    question: How do I rename an existing component?
  - id: deleteComponent
    intent: Delete a component
    question: How do I remove a component from a workspace?
  - id: countComponents
    intent: Count components
    question: How many components are in my workspace?
  - id: previewComponentData
    intent: Preview component data
    question: Can I preview what a component would return for a company?
  phrasing_ops: 7
  slug: schematic-components-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The componentspublic API from Schematic — 1 operation(s) for componentspublic.
  name: Schematic Componentspublic API
  phrasing_intents:
  - id: getPublicPlans
    intent: List public pricing plans
    question: What pricing plans are available to sign up for?
  phrasing_ops: 1
  slug: schematic-componentspublic-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The credits API from Schematic — 20 operation(s) for credits.
  name: Schematic Credits API
  phrasing_intents:
  - id: listBillingCredits
    intent: List billing credits
    question: What billing credits exist in my account?
  - id: createBillingCredit
    intent: Create a billing credit
    question: How do I create a new billing credit for my company?
  - id: getSingleBillingCredit
    intent: Get a billing credit
    question: What are the details of one billing credit?
  - id: updateBillingCredit
    intent: Update a billing credit
    question: Can I rename an existing billing credit?
  - id: softDeleteBillingCredit
    intent: Delete a billing credit
    question: How do I delete a billing credit I no longer use?
  - id: listCompanyCreditBalances
    intent: List company credit balances
    question: How much of each billing credit does my company have left?
  - id: listCreditBundles
    intent: List credit bundles
    question: Which credit bundles have been issued to my company?
  - id: createCreditBundle
    intent: Create a credit bundle
    question: How do I issue a batch of credits to a company?
  phrasing_ops: 29
  slug: schematic-credits-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The entitlements API from Schematic — 16 operation(s) for entitlements.
  name: Schematic Entitlements API
  phrasing_intents:
  - id: listCompanyOverrides
    intent: List company overrides
    question: Which companies have a specific feature overridden?
  - id: createCompanyOverride
    intent: Override a feature for a company
    question: How do I give a company more of a feature than its plan allows?
  - id: getCompanyOverride
    intent: Get a company override
    question: What value does a company override set for a feature?
  - id: updateCompanyOverride
    intent: Update a company override
    question: Can I change the value of an existing company override?
  - id: deleteCompanyOverride
    intent: Delete a company override
    question: How do I remove a company override?
  - id: countCompanyOverrides
    intent: Count company overrides
    question: How many company overrides exist for a feature?
  - id: listFeatureCompanies
    intent: List companies using a feature
    question: Which companies are using a given feature?
  - id: countFeatureCompanies
    intent: Count companies using a feature
    question: How many companies have a particular feature enabled?
  phrasing_ops: 22
  slug: schematic-entitlements-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The events API from Schematic — 5 operation(s) for events.
  name: Schematic Events API
  phrasing_intents:
  - id: createEventBatch
    intent: Send a batch of events
    question: How do I send many events to Schematic in one call?
  - id: getEventSummaries
    intent: List event types and their counts
    question: Which event types have I sent most often?
  - id: listEvents
    intent: List events
    question: What events have been sent for a user?
  - id: createEvent
    intent: Send a tracking event (identify or track)
    question: How do I send a user to my product for the first time so it shows up as an identify event?
  - id: getEvent
    intent: Get an event
    question: What did a specific event contain?
  - id: getSegmentIntegrationStatus
    intent: Check the Segment integration
    question: Is my Segment integration working?
  phrasing_ops: 6
  slug: schematic-events-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The features API from Schematic — 11 operation(s) for features.
  name: Schematic Features API
  phrasing_intents:
  - id: listFeatures
    intent: List product features
    question: Which product features are defined in Schematic?
  - id: createFeature
    intent: Create a product feature
    question: How do I define a new feature for my product?
  - id: getFeature
    intent: Get a product feature
    question: What are the details of one feature?
  - id: updateFeature
    intent: Update a product feature
    question: How do I rename an existing feature?
  - id: deleteFeature
    intent: Delete a product feature
    question: How do I remove a feature I no longer offer?
  - id: upsertFeatureForBillingProduct
    intent: Link a feature to a billing product
    question: How do I connect a feature to a billing product?
  - id: countFeatures
    intent: Count product features
    question: How many product features do we have?
  - id: listFlags
    intent: List feature flags
    question: Which feature flags are defined?
  phrasing_ops: 17
  slug: schematic-features-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The insights API from Schematic — 6 operation(s) for insights.
  name: Schematic Insights API
  phrasing_intents:
  - id: getActivity
    intent: Get recent usage activity
    question: What has my team been doing in Schematic recently?
  - id: getEnvironmentFeatureUsageTimeSeries
    intent: Get feature usage over time
    question: How has feature usage changed over time?
  - id: getPlanGrowth
    intent: See plan growth over time
    question: How has our plan usage grown over time?
  - id: getSummary
    intent: Get a usage summary
    question: What does a quick usage summary look like?
  - id: getTopFeaturesByUsage
    intent: List the most used features
    question: Which features are used most?
  - id: getEnvironmentTraitUsageTimeSeries
    intent: Get trait usage over time
    question: How has trait usage changed over time?
  phrasing_ops: 6
  slug: schematic-insights-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The planbundle API from Schematic — 2 operation(s) for planbundle.
  name: Schematic Planbundle API
  phrasing_intents:
  - id: createPlanBundle
    intent: Create a plan bundle
    question: How do I bundle a plan with entitlements?
  - id: updatePlanBundle
    intent: Update a plan bundle
    question: How do I change the entitlements on an existing plan bundle?
  phrasing_ops: 2
  slug: schematic-planbundle-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The plangroups API from Schematic — 2 operation(s) for plangroups.
  name: Schematic Plangroups API
  phrasing_intents:
  - id: getPlanGroup
    intent: List plan groups
    question: Which plan groups exist in my account?
  - id: createPlanGroup
    intent: Create a plan group
    question: How do I create a plan group with a trial?
  - id: updatePlanGroup
    intent: Update a plan group
    question: How do I change the plans in an existing plan group?
  phrasing_ops: 3
  slug: schematic-plangroups-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The planmigrations API from Schematic — 5 operation(s) for planmigrations.
  name: Schematic Planmigrations API
  phrasing_intents:
  - id: listCompanyMigrations
    intent: List plan migrations for companies
    question: Which plan version migrations have been run across my companies?
  - id: countCompanyMigrations
    intent: Count plan migrations for companies
    question: How many plan version migrations have run across my companies?
  - id: listMigrations
    intent: List plan version migrations
    question: What plan version migrations are available for a plan version?
  - id: getMigration
    intent: Get a plan version migration
    question: What is the status of one plan version migration?
  - id: countMigrations
    intent: Count plan version migrations
    question: How many plan version migrations exist for a plan version?
  phrasing_ops: 5
  slug: schematic-planmigrations-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The plans API from Schematic — 14 operation(s) for plans.
  name: Schematic Plans API
  phrasing_intents:
  - id: updateCompanyPlans
    intent: Update a company's plan
    question: How do I change the add-ons on a company's plan?
  - id: listCustomPlanBillings
    intent: List custom plan billings
    question: Which custom plan billings are still pending?
  - id: retryCustomPlanBilling
    intent: Retry a custom plan billing
    question: How do I retry a custom plan billing that failed?
  - id: createCustomPlan
    intent: Create a custom plan
    question: How do I create a custom plan for a company?
  - id: listPlans
    intent: List plans
    question: What plans are available for a company?
  - id: createPlan
    intent: Create a plan
    question: How do I create a new plan?
  - id: getPlan
    intent: Get a plan
    question: What are the details of a plan?
  - id: updatePlan
    intent: Update a plan
    question: How do I rename a plan?
  phrasing_ops: 17
  slug: schematic-plans-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The scheduledcheckout API from Schematic — 2 operation(s) for scheduledcheckout.
  name: Schematic Scheduledcheckout API
  phrasing_intents:
  - id: listScheduledCheckouts
    intent: List scheduled plan changes
    question: Which plan changes are scheduled for my company?
  - id: createScheduledCheckout
    intent: Schedule a plan change
    question: How do I schedule a plan upgrade for a customer?
  - id: getScheduledCheckout
    intent: Get a scheduled plan change
    question: What are the details of one scheduled plan change?
  - id: updateScheduledCheckout
    intent: Change a scheduled plan change
    question: Can I reschedule an existing plan change?
  phrasing_ops: 4
  slug: schematic-scheduledcheckout-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The webhooks API from Schematic — 6 operation(s) for webhooks.
  name: Schematic Webhooks API
  phrasing_intents:
  - id: listWebhookEvents
    intent: List webhook events
    question: Which webhook events have been fired for a given webhook?
  - id: getWebhookEvent
    intent: Get a webhook event
    question: How do I see the payload and status of one webhook event?
  - id: countWebhookEvents
    intent: Count webhook events
    question: How many webhook events have been fired for a webhook?
  - id: listWebhooks
    intent: List webhooks
    question: What webhooks are configured in my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send a webhook to my own endpoint when a credit is issued?
  - id: getWebhook
    intent: Get a webhook
    question: How do I check the URL and status of one webhook?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing altogether?
  phrasing_ops: 9
  slug: schematic-webhooks-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The Access Tokens API from Schematic — 1 operation(s) for access tokens.
  name: Schematic Access Tokens API
  phrasing_intents:
  - id: issueTemporaryAccessToken
    intent: Issue a temporary access token
    question: How do I issue a temporary access token for a resource?
  phrasing_ops: 1
  slug: schematic-access-tokens-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The Data Exports API from Schematic — 2 operation(s) for data exports.
  name: Schematic Data Exports API
  phrasing_intents:
  - id: createDataExport
    intent: Export data from Schematic
    question: How do I export my data from Schematic?
  - id: getDataExportArtifact
    intent: Download a data export artifact
    question: Where do I download the file from a data export?
  phrasing_ops: 2
  slug: schematic-data-exports-api
- baseURL: https://api.schematichq.com
  baseurl_source: spec
  description: The Integrations API API from Schematic — 6 operation(s) for integrations api.
  name: Schematic Integrations API
  phrasing_intents:
  - id: runIntegration
    intent: Start an integration
    question: How do I kick off an integration that is already set up?
  - id: listIntegrations
    intent: List integrations
    question: Which integrations are connected to my account?
  - id: getIntegrationWebhookUrl
    intent: Get an integration's webhook URL
    question: Where do I send webhook events for a given integration type?
  - id: startDataImport
    intent: Start a data import for an integration
    question: How do I kick off a company data import for an integration?
  - id: loadSampleDataSetV2
    intent: Load a sample dataset for Stripe
    question: Can I load a sample dataset to test Stripe integrations?
  - id: uninstallIntegration
    intent: Uninstall an integration
    question: How do I remove an integration I no longer use?
  phrasing_ops: 6
  slug: schematic-integrations-api-api
artifact_total: 62
collections:
- collection_type: open
  name: Schematic Accesstokens API
  slug: open-schematic-accesstokens-api
- collection_type: open
  name: Schematic accesstokens Accounts API
  slug: open-schematic-accounts-api
- collection_type: open
  name: Schematic accesstokens Billing API
  slug: open-schematic-billing-api
- collection_type: open
  name: Schematic accesstokens Checkout API
  slug: open-schematic-checkout-api
- collection_type: open
  name: Schematic accesstokens Companies API
  slug: open-schematic-companies-api
- collection_type: open
  name: Schematic accesstokens Components API
  slug: open-schematic-components-api
- collection_type: open
  name: Schematic accesstokens Componentspublic API
  slug: open-schematic-componentspublic-api
- collection_type: open
  name: Schematic accesstokens Credits API
  slug: open-schematic-credits-api
- collection_type: open
  name: Schematic accesstokens Dataexports API
  slug: open-schematic-dataexports-api
- collection_type: open
  name: Schematic accesstokens Entitlements API
  slug: open-schematic-entitlements-api
- collection_type: open
  name: Schematic accesstokens Events API
  slug: open-schematic-events-api
- collection_type: open
  name: Schematic accesstokens Features API
  slug: open-schematic-features-api
- collection_type: open
  name: Schematic accesstokens Insights API
  slug: open-schematic-insights-api
- collection_type: open
  name: Schematic accesstokens Integrationsapi API
  slug: open-schematic-integrationsapi-api
- collection_type: open
  name: API Collection
  slug: open-schematic-openapi-provenance
- collection_type: open
  name: Schematic accesstokens Planbundle API
  slug: open-schematic-planbundle-api
- collection_type: open
  name: Schematic accesstokens Plangroups API
  slug: open-schematic-plangroups-api
- collection_type: open
  name: Schematic accesstokens Planmigrations API
  slug: open-schematic-planmigrations-api
- collection_type: open
  name: Schematic accesstokens Plans API
  slug: open-schematic-plans-api
- collection_type: open
  name: Schematic accesstokens Scheduledcheckout API
  slug: open-schematic-scheduledcheckout-api
- collection_type: open
  name: Schematic accesstokens Webhooks API
  slug: open-schematic-webhooks-api
- collection_type: open
  name: Schematic API
  slug: open-schematic
common:
- group: commercial
  href: https://artifacts.apis.io/schematic/plans/schematic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schematic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/schematic/rate-limits/schematic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/schematic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/schematic/finops/schematic-finops.yml
  title: ''
  type: FinOps
  url: finops/schematic-finops.yml
- group: other
  href: https://artifacts.apis.io/schematic/capabilities/schematic-capability-edges.yml
  title: Schematic Business Capability Map
  type: CapabilityMap
  url: capabilities/schematic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/schematic/agentic-access/schematic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/schematic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/schematic/security/schematic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schematic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/schematic/authentication/schematic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/schematic-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://schematichq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.schematichq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.schematichq.com/api-reference
- group: company
  title: ''
  type: Blog
  url: https://schematichq.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SchematicHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/schematichq
- group: commercial
  title: ''
  type: Pricing
  url: https://schematichq.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://schematichq.com/changelog
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/schematic/refs/heads/main/vocabulary/schematic-vocabulary.yml
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/schematic/refs/heads/main/examples/schematic-check-flag-example.json
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/SchematicHQ/schematic-mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.schematichq.com/llms.txt
- group: docs
  title: ''
  type: X-OpenAPI-Source
  url: https://docs.schematichq.com/openapi.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/schematichq/schematic-ai-tools
created: '2026-03-27'
description: 'Schematic is a monetization platform that lets developers implement pricing once so that go-to-market teams can control pricing, packaging and entitlements without code changes. It decouples pricing from code: engineering integrates the entitlement and metering layer, and product, sales and finance then define plans, feature access and usage limits without shipping a release. The platform covers feature flags and entitlement checks, plan and package definition, usage metering and billing integration, with an official Stripe App for entitlement management. Schematic raised $6.5M in April 2026.'
examples:
- key_count: 10
  name: Schematic Check Flag Example
  slug: schematic-check-flag-example
- key_count: 10
  name: Schematic Create Plan Example
  slug: schematic-create-plan-example
- key_count: 10
  name: Schematic Track Event Example
  slug: schematic-track-event-example
- key_count: 10
  name: Schematic Upsert Company Example
  slug: schematic-upsert-company-example
finops:
- has_sources: true
  method: derived
  name: Schematic Finops
  primary_unit: subscription
  service_category: ''
  slug: schematic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/schematic.png
json_schemas:
- name: Schematic Company
  property_count: 10
  slug: schematic-company
- name: Schematic Feature
  property_count: 7
  slug: schematic-feature
- name: Schematic Plan
  property_count: 11
  slug: schematic-plan
json_structures:
- name: Schematic Api Structure
  property_count: 0
  slug: schematic-api-structure
jsonld:
- class_count: 29
  name: Schematic Context
  property_count: 4
  slug: schematic-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at api.schematichq.com over HTTP.
  name: Schematic MCP Server
  slug: schematic
modified: '2026-08-04'
name: Schematic
nav: Providers
network: true
overview: 'Schematic publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accounts API, Billing API, Checkout API, and 17 more. Tagged areas include Billing, Entitlements, Feature Flags, Feature Management, and FinOps.


  The Schematic catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Schematic''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, changelog, code examples, and 14 more developer resources.'
plans:
- name: Schematic Plans Pricing
  plan_count: 3
  slug: schematic-plans-pricing
- name: Schematic Price Estimates
  plan_count: 0
  slug: schematic-price-estimates
random_paper: 25
rate_limits:
- limit_count: 5
  name: Schematic Rate Limits
  slug: schematic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Schematic — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: schematic-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Schematic API Rules
  rule_count: 11
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 8
  slug: schematic-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 46.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.2
  coverage:
    artifact_dirs: 30
    catalog_earned: 73.5
    catalog_earned_first_party: 12.0
    catalog_gap: 41.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 19.7
    contract_quality: 72.1
    developer_ergonomics: 48.1
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 95.2
      derived: 0
      marker_coverage: 4.8
      total: 21
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/schematic/schematic-2026-06-20T193553.png
security:
- kind: authentication
  name: Schematic Authentication
  slug: schematic-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Schematic Domain Security
  slug: schematic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: schematic
tags:
- Billing
- Entitlements
- Feature Flags
- Feature Management
- FinOps
- Metering
- Pricing
- Software-as-a-Service
website: https://schematichq.com/
---
