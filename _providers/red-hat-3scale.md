---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 160
  human_in_the_loop: 4
  name: Red Hat 3scale Agentic Access
  operation_count: 284
  slug: red-hat-3scale-agentic-access
  summary_line: 284 operations · 160 acting · 4 human-in-the-loop
api_count: 19
apis:
- description: 3scale Webhooks allow API providers to receive real-time HTTP callbacks about account, application, user, and plan events within the 3scale platform. Webhooks can be configured to trigger external sys
  name: Red Hat 3scale Webhooks
  slug: webhooks-api
- description: The 3scale Toolbox is a command-line interface for automating 3scale configuration tasks. It wraps the 3scale Admin REST API to support copying APIs between tenants, promoting configurations between s
  name: Red Hat 3scale Toolbox CLI
  slug: toolbox-cli
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Retrieve and update APIcast gateway configuration
  name: Red Hat 3scale Configuration API
  phrasing_intents:
  - id: getConfig
    intent: Get the APIcast configuration
    question: What services and policies are currently loaded in APIcast?
  - id: updateConfigPost
    intent: Replace the APIcast configuration (POST)
    question: Can I POST a new configuration to APIcast?
  - id: updateConfigPut
    intent: Replace the APIcast configuration (PUT)
    question: How do I replace the APIcast configuration with a PUT request?
  - id: deleteConfig
    intent: Reset the APIcast configuration
    question: How do I reset the APIcast gateway to a blank configuration?
  phrasing_ops: 4
  slug: red-hat-3scale-configuration-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Inspect and manage DNS cache state
  name: Red Hat 3scale DNS API
  phrasing_intents:
  - id: getDnsCache
    intent: Inspect the APIcast DNS cache
    question: Which DNS records has APIcast cached and when do they expire?
  phrasing_ops: 1
  slug: red-hat-3scale-dns-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Health check and liveness/readiness probes
  name: Red Hat 3scale Health API
  phrasing_intents:
  - id: getReadiness
    intent: Check APIcast readiness
    question: Is the APIcast gateway ready to accept traffic?
  - id: getLiveness
    intent: Check APIcast liveness
    question: Is the APIcast process alive?
  - id: getStatusInfo
    intent: Get APIcast status information
    question: What timer states and worker counts does APIcast report?
  phrasing_ops: 3
  slug: red-hat-3scale-health-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Bootstrap and initialization endpoints
  name: Red Hat 3scale Initialization API
  phrasing_intents:
  - id: bootGateway
    intent: Force a configuration refresh on APIcast
    question: How do I force APIcast to reload its configuration from the management API?
  phrasing_ops: 1
  slug: red-hat-3scale-initialization-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: View payment transactions associated with invoices
  name: Red Hat 3scale Payment Transactions API
  phrasing_intents:
  - id: listInvoicePaymentTransactions
    intent: List payment transactions on an invoice
    question: What payments have been applied to a particular invoice?
  phrasing_ops: 1
  slug: red-hat-3scale-payment-transactions-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: Manage application plans and their features and limits
  name: Red Hat 3scale Plans API
  phrasing_intents:
  - id: listApplicationPlans
    intent: List application plans across all services
    question: What application plans are available across all of my services in 3scale?
  phrasing_ops: 1
  slug: red-hat-3scale-plans-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: OAuth 2.0 token authorization endpoints
  name: Red Hat 3scale O Auth API
  phrasing_intents:
  - id: authorizeOauth
    intent: Authorize an OAuth app without reporting usage
    question: How do I authorize an application using OAuth without reporting usage?
  - id: authrepOauth
    intent: Authorize and report usage in one OAuth call
    question: Can I authorize an application and report usage in a single OAuth request?
  - id: report
    intent: Report transactions to 3scale
    question: How do I send transaction usage to 3scale in a batch?
  phrasing_ops: 3
  slug: red-hat-3scale-oauth-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Access Tokens API from Red Hat 3scale — 3 operation(s) for access tokens.
  name: Red Hat 3scale Access Tokens API
  phrasing_intents:
  - id: postAdminApiUsersByUserIdAccessTokensJson
    intent: Create a personal access token (deprecated)
    question: How do I create a personal access token for a user through the deprecated endpoint?
  - id: getAdminApiPersonalAccessTokensJson
    intent: List my personal access tokens
    question: Which personal access tokens do I have?
  - id: postAdminApiPersonalAccessTokensJson
    intent: Create a personal access token
    question: How do I create a personal access token for myself?
  - id: getAdminApiPersonalAccessTokens{id}Json
    intent: Get a personal access token
    question: What scopes and expiration does a given personal access token have?
  - id: deleteAdminApiPersonalAccessTokens{id}Json
    intent: Revoke a personal access token
    question: How do I revoke a personal access token I no longer use?
  phrasing_ops: 5
  slug: red-hat-3scale-access-tokens-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Account Applications API from Red Hat 3scale — 12 operation(s) for account applications.
  name: Red Hat 3scale Account Applications API
  phrasing_intents:
  - id: getAdminApiAccountsByAccountIdApplicationsXml
    intent: List an account's applications
    question: Which applications belong to a particular account?
  - id: postAdminApiAccountsByAccountIdApplicationsXml
    intent: Create an application under an account
    question: How do I create a new application for an account?
  - id: getAdminApiAccountsByAccountIdApplications{id}Xml
    intent: Get an application
    question: What are the details of one application?
  - id: putAdminApiAccountsByAccountIdApplications{id}Xml
    intent: Update an application
    question: How do I rename an existing application?
  - id: deleteAdminApiAccountsByAccountIdApplications{id}Xml
    intent: Delete an application
    question: How do I delete an application?
  - id: putAdminApiAccountsByAccountIdApplicationsByIdAcceptXml
    intent: Accept an application
    question: How do I make a pending application live?
  - id: putAdminApiAccountsByAccountIdApplicationsByIdChangePlanXml
    intent: Change an application's plan
    question: Can I move an existing application to a different plan?
  - id: putAdminApiAccountsByAccountIdApplicationsByIdCustomizePlanXml
    intent: Create a customized plan for an application
    question: How do I create a customized plan for an application?
  phrasing_ops: 17
  slug: red-hat-3scale-account-applications-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Account Features API from Red Hat 3scale — 2 operation(s) for account features.
  name: Red Hat 3scale Account Features API
  phrasing_intents:
  - id: getAdminApiFeaturesXml
    intent: List features available to all accounts
    question: Which account features are available to me?
  - id: postAdminApiFeaturesXml
    intent: Create an account feature
    question: How do I add a new feature to my account?
  - id: getAdminApiFeatures{id}Xml
    intent: Get an account feature
    question: What is a specific account feature?
  - id: putAdminApiFeatures{id}Xml
    intent: Update an account feature
    question: How do I rename an account feature?
  - id: deleteAdminApiFeatures{id}Xml
    intent: Delete an account feature
    question: How do I remove a feature from my account?
  phrasing_ops: 5
  slug: red-hat-3scale-account-features-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Account Plans API from Red Hat 3scale — 5 operation(s) for account plans.
  name: Red Hat 3scale Account Plans API
  phrasing_intents:
  - id: getAdminApiAccountPlansXml
    intent: List account plans
    question: Which account plans are available for a new partner?
  - id: postAdminApiAccountPlansXml
    intent: Create an account plan
    question: How do I create a new account plan for my 3scale account?
  - id: getAdminApiAccountPlansByAccountPlanIdFeaturesXml
    intent: List features of an account plan
    question: Which features are enabled on a particular account plan?
  - id: postAdminApiAccountPlansByAccountPlanIdFeaturesXml
    intent: Enable a feature on an account plan
    question: How do I turn on a feature for an account plan?
  - id: deleteAdminApiAccountPlansByAccountPlanIdFeatures{id}Xml
    intent: Disable a feature on an account plan
    question: How do I turn off a feature on an account plan?
  - id: getAdminApiAccountPlans{id}Xml
    intent: Get an account plan
    question: What are the details of one account plan?
  - id: putAdminApiAccountPlans{id}Xml
    intent: Update an account plan
    question: How do I rename an existing account plan?
  - id: deleteAdminApiAccountPlans{id}Xml
    intent: Delete an account plan
    question: How do I delete an account plan?
  phrasing_ops: 9
  slug: red-hat-3scale-account-plans-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Active Docs API from Red Hat 3scale — 2 operation(s) for active docs.
  name: Red Hat 3scale Active Docs API
  phrasing_intents:
  - id: getAdminApiActiveDocsJson
    intent: List an admin user's ActiveDocs specs
    question: What ActiveDocs specs have been created for my 3scale admin account?
  - id: postAdminApiActiveDocsJson
    intent: Create an ActiveDocs spec
    question: How do I publish an API spec as ActiveDocs?
  - id: getAdminApiActiveDocs{id}Json
    intent: Get an ActiveDocs spec
    question: What does a particular ActiveDocs spec contain?
  - id: putAdminApiActiveDocs{id}Json
    intent: Update an ActiveDocs spec
    question: How do I change the description of an existing ActiveDocs spec?
  - id: deleteAdminApiActiveDocs{id}Json
    intent: Delete an ActiveDocs spec
    question: How do I remove an API documentation spec?
  phrasing_ops: 5
  slug: red-hat-3scale-active-docs-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Admin Portal Authentication Providers API from Red Hat 3scale — 2 operation(s) for admin portal authentication providers.
  name: Red Hat 3scale Admin Portal Authentication Providers API
  phrasing_intents:
  - id: getAdminApiAccountAuthenticationProvidersXml
    intent: List admin portal authentication providers
    question: Which authentication providers are configured for the admin portal?
  - id: postAdminApiAccountAuthenticationProvidersXml
    intent: Add an admin portal authentication provider
    question: How do I add an Auth0 or Keycloak provider to the admin portal?
  - id: getAdminApiAccountAuthenticationProviders{id}Xml
    intent: Get an admin portal authentication provider
    question: How do I read one authentication provider for the admin portal?
  - id: putAdminApiAccountAuthenticationProviders{id}Xml
    intent: Update an admin portal authentication provider
    question: How do I rotate the client secret of an admin portal provider?
  phrasing_ops: 4
  slug: red-hat-3scale-admin-portal-authentication-providers-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: The API Key and App ID / App Key API from Red Hat 3scale — 3 operation(s) for api key and app id / app key.
  name: Red Hat 3scale API Key and App ID / App Key API
  phrasing_intents:
  - id: authorize
    intent: Check an app key is valid and within limits
    question: How do I check whether an application's API key is still active and within its usage limits?
  - id: authrep
    intent: Authorize and report usage in one call
    question: Can I authorize an app and report its usage in a single request?
  - id: report
    intent: Report transactions to the backend
    question: How do I send a batch of transactions to the backend to update metrics?
  phrasing_ops: 3
  slug: red-hat-3scale-api-key-and-app-id-app-key-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The APIcast Policies API from Red Hat 3scale — 1 operation(s) for apicast policies.
  name: Red Hat 3scale APIcast Policies API
  phrasing_intents:
  - id: getAdminApiPoliciesJson
    intent: List APIcast policies
    question: Which authentication and rate limiting policies can I configure in my 3scale admin portal?
  phrasing_ops: 1
  slug: red-hat-3scale-apicast-policies-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Application Analytics API from Red Hat 3scale — 1 operation(s) for application analytics.
  name: Red Hat 3scale Application Analytics API
  phrasing_intents:
  - id: getStatsApplicationsByApplicationIdUsage{format}
    intent: Get application traffic for a metric
    question: How many requests did one application send to a backend?
  phrasing_ops: 1
  slug: red-hat-3scale-application-analytics-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Application Plans API from Red Hat 3scale — 12 operation(s) for application plans.
  name: Red Hat 3scale Application Plans API
  phrasing_intents:
  - id: getAdminApiApplicationPlansXml
    intent: List application plans across all services
    question: What application plans exist across every service in my 3scale account?
  - id: getAdminApiApplicationPlansByApplicationPlanIdFeaturesXml
    intent: List the features of an application plan
    question: Which features are enabled on a particular application plan?
  - id: postAdminApiApplicationPlansByApplicationPlanIdFeaturesXml
    intent: Enable a feature on an application plan
    question: How do I turn on a feature for an existing application plan?
  - id: deleteAdminApiApplicationPlansByApplicationPlanIdFeatures{id}Xml
    intent: Disable a feature on an application plan
    question: How do I turn off a feature on an application plan?
  - id: getAdminApiApplicationPlansByApplicationPlanIdLimitsXml
    intent: List the limits of an application plan
    question: What limits apply to a given application plan?
  - id: getAdminApiApplicationPlansByApplicationPlanIdMetricsByMetricIdLimitsXml
    intent: List the limits on a metric of a plan
    question: What are the upper limits set on a metric of an application plan?
  - id: postAdminApiApplicationPlansByApplicationPlanIdMetricsByMetricIdLimitsXml
    intent: Add a limit to a metric of an application plan
    question: How do I cap how much one metric of an application plan can be used?
  - id: getAdminApiApplicationPlansByApplicationPlanIdMetricsByMetricIdLimits{id}Xml
    intent: Read one limit on a metric of a plan
    question: What is the value of one specific limit on a metric of an application plan?
  phrasing_ops: 20
  slug: red-hat-3scale-application-plans-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Backend Analytics API from Red Hat 3scale — 1 operation(s) for backend analytics.
  name: Red Hat 3scale Backend Analytics API
  phrasing_intents:
  - id: getStatsBackendApisByBackendApiIdUsageJson
    intent: Get backend API traffic by metric
    question: How many requests did one backend API get over a period?
  phrasing_ops: 1
  slug: red-hat-3scale-backend-analytics-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Backend APIs API from Red Hat 3scale — 8 operation(s) for backend apis.
  name: Red Hat 3scale Backend APIs API
  phrasing_intents:
  - id: getAdminApiBackendApisJson
    intent: List backend APIs
    question: Which backend APIs have I defined in 3scale?
  - id: postAdminApiBackendApisJson
    intent: Create a backend API
    question: How do I register a new backend API with my own private endpoint?
  - id: getAdminApiBackendApis{id}Json
    intent: Get a backend API
    question: What endpoint and details does one backend API have?
  - id: putAdminApiBackendApis{id}Json
    intent: Update a backend API
    question: Can I change the endpoint of a backend API I already created?
  - id: deleteAdminApiBackendApis{id}Json
    intent: Delete a backend API
    question: How do I remove a backend API I no longer use?
  - id: getAdminApiBackendApisByBackendApiIdMappingRulesJson
    intent: List a backend's mapping rules
    question: Which mapping rules are defined for a backend API?
  - id: postAdminApiBackendApisByBackendApiIdMappingRulesJson
    intent: Create a mapping rule on a backend
    question: How do I map incoming requests to a metric on a backend API?
  - id: getAdminApiBackendApisByBackendApiIdMappingRules{id}Json
    intent: Get a backend mapping rule
    question: What does one mapping rule on a backend API look like?
  phrasing_ops: 20
  slug: red-hat-3scale-backend-apis-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Backends API from Red Hat 3scale — 2 operation(s) for backends.
  name: Red Hat 3scale Backends API
  phrasing_intents:
  - id: getAdminApiServicesByServiceIdBackendUsagesJson
    intent: List backends used by a product
    question: Which backend APIs does my product use?
  - id: postAdminApiServicesByServiceIdBackendUsagesJson
    intent: Add a backend to a product
    question: How do I add a backend API to a product?
  - id: getAdminApiServicesByServiceIdBackendUsages{id}Json
    intent: Get one backend usage on a product
    question: How do I see one backend path on a product?
  - id: putAdminApiServicesByServiceIdBackendUsages{id}Json
    intent: Change a backend path on a product
    question: How do I change the path a backend takes in a product?
  - id: deleteAdminApiServicesByServiceIdBackendUsages{id}Json
    intent: Remove a backend from a product
    question: How do I remove a backend from a product?
  phrasing_ops: 5
  slug: red-hat-3scale-backends-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Developer Portal Authentication Providers API from Red Hat 3scale — 2 operation(s) for developer portal authentication providers.
  name: Red Hat 3scale Developer Portal Authentication Providers API
  phrasing_intents:
  - id: getAdminApiAuthenticationProvidersXml
    intent: List authentication providers on the developer portal
    question: Which authentication providers are configured for the developer portal?
  - id: postAdminApiAuthenticationProvidersXml
    intent: Add an authentication provider to the developer portal
    question: How do I let developers sign in with GitHub or Auth0?
  - id: getAdminApiAuthenticationProviders{id}Xml
    intent: Get one developer portal authentication provider
    question: What are the settings of a specific developer portal auth provider?
  - id: putAdminApiAuthenticationProviders{id}Xml
    intent: Update a developer portal authentication provider
    question: How do I rotate the client secret of a developer portal auth provider?
  phrasing_ops: 4
  slug: red-hat-3scale-developer-portal-authentication-providers-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Fields Definitions API from Red Hat 3scale — 2 operation(s) for fields definitions.
  name: Red Hat 3scale Fields Definitions API
  phrasing_intents:
  - id: getAdminApiFieldsDefinitionsJson
    intent: List admin API field definitions
    question: Which fields does the administrator API accept for a plan?
  - id: postAdminApiFieldsDefinitionsJson
    intent: Create a custom field definition
    question: How do I add a new custom field for my API?
  - id: getAdminApiFieldsDefinitions{id}Json
    intent: Get one custom field definition
    question: What label and target does a particular custom field have?
  - id: putAdminApiFieldsDefinitions{id}Json
    intent: Update a custom field definition
    question: How do I rename an existing custom field?
  - id: deleteAdminApiFieldsDefinitions{id}Json
    intent: Delete a custom field definition
    question: How do I remove a custom field I no longer need?
  phrasing_ops: 5
  slug: red-hat-3scale-fields-definitions-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Files API from Red Hat 3scale — 2 operation(s) for files.
  name: Red Hat 3scale Files API
  phrasing_intents:
  - id: getAdminApiCmsFilesJson
    intent: List files in the CMS
    question: Which files are stored in the 3scale developer portal CMS?
  - id: postAdminApiCmsFilesJson
    intent: Upload a file to the CMS
    question: How do I upload a new file to the developer portal CMS?
  - id: getAdminApiCmsFiles{id}Json
    intent: Get a CMS file
    question: What is the URL and details of one CMS file?
  - id: putAdminApiCmsFiles{id}Json
    intent: Update a CMS file
    question: How do I replace the content of an existing CMS file?
  - id: deleteAdminApiCmsFiles{id}Json
    intent: Delete a CMS file
    question: How do I remove a file from the developer portal CMS?
  phrasing_ops: 5
  slug: red-hat-3scale-files-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Gateway API from Red Hat 3scale — 10 operation(s) for gateway.
  name: Red Hat 3scale Gateway API
  phrasing_intents:
  - id: getAdminApiServicesByServiceIdProxyXml
    intent: Get a service's APIcast proxy configuration
    question: What does the APIcast proxy configuration look like for one of my services?
  - id: patchAdminApiServicesByServiceIdProxyXml
    intent: Change a service's APIcast proxy settings
    question: How do I change the staging proxy settings of a service?
  - id: postAdminApiServicesByServiceIdProxyDeployXml
    intent: Promote a service's proxy configuration to staging
    question: How do I promote a service's staging proxy config to production?
  - id: getAdminApiServicesByServiceIdProxyMappingRulesXml
    intent: List a service's APIcast mapping rules
    question: Which mapping rules does a service's APIcast proxy use?
  - id: postAdminApiServicesByServiceIdProxyMappingRulesXml
    intent: Add a mapping rule to a service's proxy
    question: How do I route a new path to a backend on a service?
  - id: getAdminApiServicesByServiceIdProxyMappingRules{id}Xml
    intent: Get one mapping rule of a service
    question: What does a specific mapping rule on a service look like?
  - id: deleteAdminApiServicesByServiceIdProxyMappingRules{id}Xml
    intent: Delete a mapping rule from a service
    question: How do I remove a route-to-backend rule from a service?
  - id: patchAdminApiServicesByServiceIdProxyMappingRules{id}Xml
    intent: Update a mapping rule on a service
    question: How do I change the pattern of an existing mapping rule?
  phrasing_ops: 16
  slug: red-hat-3scale-gateway-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Invoice Line Items API from Red Hat 3scale — 2 operation(s) for invoice line items.
  name: Red Hat 3scale Invoice Line Items API
  phrasing_intents:
  - id: getApiInvoicesByInvoiceIdLineItemsXml
    intent: List an invoice's line items
    question: What line items make up a particular invoice?
  - id: postApiInvoicesByInvoiceIdLineItemsXml
    intent: Add a line item to an invoice
    question: How do I add a new line item to an invoice?
  - id: deleteApiInvoicesByInvoiceIdLineItems{id}Xml
    intent: Delete a line item from an invoice
    question: How do I remove a line item from an invoice?
  phrasing_ops: 3
  slug: red-hat-3scale-invoice-line-items-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Invoices by Account API from Red Hat 3scale — 2 operation(s) for invoices by account.
  name: Red Hat 3scale Invoices by Account API
  phrasing_intents:
  - id: getApiAccountsByAccountIdInvoices{id}Xml
    intent: Get one invoice for an account
    question: How do I download a single invoice for my account?
  - id: getApiAccountsByAccountIdInvoicesXml
    intent: List an account's invoices
    question: Which invoices have been issued to my account?
  phrasing_ops: 2
  slug: red-hat-3scale-invoices-by-account-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Notification Preferences API from Red Hat 3scale — 1 operation(s) for notification preferences.
  name: Red Hat 3scale Notification Preferences API
  phrasing_intents:
  - id: getAdminApiPersonalNotificationPreferencesJson
    intent: List my personal notification preferences
    question: Which notifications am I currently subscribed to as the logged-in admin?
  - id: patchAdminApiPersonalNotificationPreferencesJson
    intent: Update my notification preferences
    question: How do I stop getting email notifications for new applications?
  phrasing_ops: 2
  slug: red-hat-3scale-notification-preferences-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Object Deletion Status API from Red Hat 3scale — 1 operation(s) for object deletion status.
  name: Red Hat 3scale Object Deletion Status API
  phrasing_intents:
  - id: getAdminApiObjectsStatusJson
    intent: Check the deletion status of an object
    question: Has the service I deleted finished being removed?
  phrasing_ops: 1
  slug: red-hat-3scale-object-deletion-status-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Policies API from Red Hat 3scale — 2 operation(s) for policies.
  name: Red Hat 3scale Policies API
  phrasing_intents:
  - id: getAdminApiRegistryPoliciesJson
    intent: List APIcast policies
    question: Which APIcast policies are registered in my 3scale admin portal?
  - id: postAdminApiRegistryPoliciesJson
    intent: Create an APIcast policy
    question: How do I register a new policy in the APIcast registry?
  - id: getAdminApiRegistryPolicies{id}Json
    intent: Get an APIcast policy
    question: What does a specific APIcast policy contain?
  - id: putAdminApiRegistryPolicies{id}Json
    intent: Update an APIcast policy
    question: Can I change a policy's schema after it's created?
  - id: deleteAdminApiRegistryPolicies{id}Json
    intent: Delete an APIcast policy
    question: How do I remove a policy from the APIcast registry?
  phrasing_ops: 5
  slug: red-hat-3scale-policies-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Provider Account API from Red Hat 3scale — 1 operation(s) for provider account.
  name: Red Hat 3scale Provider Account API
  phrasing_intents:
  - id: getAdminApiProviderXml
    intent: Read my provider account
    question: What email addresses are set up for customer notifications?
  - id: putAdminApiProviderXml
    intent: Update provider account email settings
    question: How do I change the support email on my account?
  phrasing_ops: 2
  slug: red-hat-3scale-provider-account-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Provider Users API from Red Hat 3scale — 8 operation(s) for provider users.
  name: Red Hat 3scale Provider Users API
  phrasing_intents:
  - id: getAdminApiUsersXml
    intent: List provider account users
    question: Which users are members of my 3scale provider account?
  - id: postAdminApiUsersXml
    intent: Create a provider account user
    question: How do I add a new user to my provider account?
  - id: getAdminApiUsers{id}Xml
    intent: Get a provider account user
    question: What are the details of one provider account user?
  - id: putAdminApiUsers{id}Xml
    intent: Update a provider account user
    question: Can I change an existing provider user's email or password?
  - id: deleteAdminApiUsers{id}Xml
    intent: Delete a provider account user
    question: How do I remove a user from my provider account?
  - id: putAdminApiUsersByIdActivateXml
    intent: Activate a provider account user
    question: How do I activate a new provider user so they can sign in?
  - id: putAdminApiUsersByIdAdminXml
    intent: Make a provider user an admin
    question: How do I give a provider user full admin rights?
  - id: putAdminApiUsersByIdMemberXml
    intent: Make a provider user a member
    question: How do I change an admin back to a member?
  phrasing_ops: 12
  slug: red-hat-3scale-provider-users-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Proxy Configs for Provider API from Red Hat 3scale — 1 operation(s) for proxy configs for provider.
  name: Red Hat 3scale Proxy Configs for Provider API
  phrasing_intents:
  - id: getAdminApiAccountProxyConfigs{environment}Json
    intent: List the provider's proxy configs
    question: Which proxy configs does the provider have for a given environment?
  phrasing_ops: 1
  slug: red-hat-3scale-proxy-configs-for-provider-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Sections API from Red Hat 3scale — 2 operation(s) for sections.
  name: Red Hat 3scale Sections API
  phrasing_intents:
  - id: getAdminApiCmsSectionsJson
    intent: List CMS sections
    question: What sections are defined in the developer portal CMS?
  - id: postAdminApiCmsSectionsJson
    intent: Create a CMS section
    question: How do I add a new section to the developer portal CMS?
  - id: getAdminApiCmsSections{id}Json
    intent: View a CMS section
    question: What are the details of one CMS section?
  - id: putAdminApiCmsSections{id}Json
    intent: Update a CMS section
    question: Can I rename an existing CMS section?
  - id: deleteAdminApiCmsSections{id}Json
    intent: Delete a CMS section
    question: How do I remove a section from the developer portal CMS?
  phrasing_ops: 5
  slug: red-hat-3scale-sections-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Service Analytics API from Red Hat 3scale — 2 operation(s) for service analytics.
  name: Red Hat 3scale Service Analytics API
  phrasing_intents:
  - id: getStatsServicesByServiceIdUsage{format}
    intent: Get service traffic by metric
    question: How much traffic did one API service generate for a given metric?
  - id: getStatsServicesByServiceIdTopApplications{format}
    intent: Find top calling applications
    question: Which applications called an API service the most?
  phrasing_ops: 2
  slug: red-hat-3scale-service-analytics-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Service Applications API from Red Hat 3scale — 2 operation(s) for service applications.
  name: Red Hat 3scale Service Applications API
  phrasing_intents:
  - id: getAdminApiApplicationsXml
    intent: List all applications across services
    question: Which applications exist across every service in my account?
  - id: getAdminApiApplicationsFindXml
    intent: Find an application by key
    question: How do I look up an application by its user key?
  phrasing_ops: 2
  slug: red-hat-3scale-service-applications-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Service Features API from Red Hat 3scale — 2 operation(s) for service features.
  name: Red Hat 3scale Service Features API
  phrasing_intents:
  - id: getAdminApiServicesByServiceIdFeaturesXml
    intent: List a service's features
    question: What features are enabled on a service?
  - id: postAdminApiServicesByServiceIdFeaturesXml
    intent: Add a feature to a service
    question: How do I add a new feature to a service?
  - id: getAdminApiServicesByServiceIdFeatures{id}Xml
    intent: Get a service feature
    question: What are the details of one feature on a service?
  - id: putAdminApiServicesByServiceIdFeatures{id}Xml
    intent: Update a service feature
    question: Can I rename or describe a feature on a service?
  - id: deleteAdminApiServicesByServiceIdFeatures{id}Xml
    intent: Delete a service feature
    question: How do I remove a feature from a service?
  phrasing_ops: 5
  slug: red-hat-3scale-service-features-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Service Plans API from Red Hat 3scale — 6 operation(s) for service plans.
  name: Red Hat 3scale Service Plans API
  phrasing_intents:
  - id: getAdminApiServicePlansXml
    intent: List service plans across all services
    question: What service plans are available across every service in 3scale?
  - id: getAdminApiServicePlansByServicePlanIdFeaturesXml
    intent: List the features of a service plan
    question: Which features are enabled on a particular service plan?
  - id: postAdminApiServicePlansByServicePlanIdFeaturesXml
    intent: Enable a feature on a service plan
    question: How do I turn on an existing feature for a service plan?
  - id: deleteAdminApiServicePlansByServicePlanIdFeatures{id}Xml
    intent: Disable a feature on a service plan
    question: How do I turn off a feature on a service plan?
  - id: getAdminApiServicesByIdServicePlansXml
    intent: List service plans for one service
    question: What service plans are available on a single service?
  - id: postAdminApiServicesByIdServicePlansXml
    intent: Create a service plan
    question: How do I create a new service plan for a service?
  - id: getAdminApiServicesByServiceIdServicePlans{id}Xml
    intent: Get a service plan
    question: How do I look up one service plan by ID?
  - id: putAdminApiServicesByServiceIdServicePlans{id}Xml
    intent: Update a service plan
    question: How do I change the name of an existing service plan?
  phrasing_ops: 10
  slug: red-hat-3scale-service-plans-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Service Subscriptions API from Red Hat 3scale — 4 operation(s) for service subscriptions.
  name: Red Hat 3scale Service Subscriptions API
  phrasing_intents:
  - id: getAdminApiAccountsByAccountIdServiceSubscriptionsJson
    intent: List an account's service subscriptions
    question: Which API plans is a partner account subscribed to?
  - id: postAdminApiAccountsByAccountIdServiceSubscriptionsJson
    intent: Subscribe an account to an API plan
    question: How do I give a partner an API plan through the admin portal?
  - id: getAdminApiAccountsByAccountIdServiceSubscriptions{id}Json
    intent: Get a service subscription
    question: What plan and status does a specific service subscription have?
  - id: deleteAdminApiAccountsByAccountIdServiceSubscriptions{id}Json
    intent: Unsubscribe an account from an API plan
    question: How do I remove a partner's API subscription and its applications?
  - id: putAdminApiAccountsByAccountIdServiceSubscriptionsByIdApproveJson
    intent: Approve a pending service subscription
    question: How do I approve a partner's pending API subscription?
  - id: putAdminApiAccountsByAccountIdServiceSubscriptionsByIdChangePlanJson
    intent: Change a service subscription's plan
    question: Can I move a partner's API subscription to a different plan?
  phrasing_ops: 6
  slug: red-hat-3scale-service-subscriptions-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Settings API from Red Hat 3scale — 1 operation(s) for settings.
  name: Red Hat 3scale Settings API
  phrasing_intents:
  - id: getAdminApiSettingsJson
    intent: Read the account's general settings
    question: What general settings are configured on my 3scale account?
  - id: putAdminApiSettingsJson
    intent: Update the account's general settings
    question: How do I turn on developer signups for my account?
  phrasing_ops: 2
  slug: red-hat-3scale-settings-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Templates API from Red Hat 3scale — 3 operation(s) for templates.
  name: Red Hat 3scale Templates API
  phrasing_intents:
  - id: getAdminApiCmsTemplatesJson
    intent: List CMS templates
    question: What templates are available in the developer portal CMS?
  - id: postAdminApiCmsTemplatesJson
    intent: Create a CMS template
    question: How do I create a new page template for the developer portal?
  - id: getAdminApiCmsTemplates{id}Json
    intent: View a CMS template
    question: What are the details of one portal template?
  - id: putAdminApiCmsTemplates{id}Json
    intent: Update a CMS template
    question: How do I change the draft content of an existing template?
  - id: deleteAdminApiCmsTemplates{id}Json
    intent: Delete a CMS template
    question: How do I delete a layout template from the 3scale CMS?
  - id: putAdminApiCmsTemplatesByIdPublishJson
    intent: Publish a CMS template's draft
    question: How do I make my template changes live for all users?
  phrasing_ops: 6
  slug: red-hat-3scale-templates-api
- baseURL: https://master.3scale.net
  baseurl_source: declared
  description: The Tenant Billing API from Red Hat 3scale — 2 operation(s) for tenant billing.
  name: Red Hat 3scale Tenant Billing API
  phrasing_intents:
  - id: postMasterApiProvidersByProviderIdBillingJobsXml
    intent: Trigger billing for all developer accounts
    question: How do I run billing for every developer account in my tenant?
  - id: postMasterApiProvidersByProviderIdAccountsByAccountIdBillingJobsXml
    intent: Trigger billing for one developer account
    question: How do I bill just one developer account instead of all of them?
  phrasing_ops: 2
  slug: red-hat-3scale-tenant-billing-api
- baseURL: https://master.3scale.net
  baseurl_source: declared
  description: The Tenants API from Red Hat 3scale — 2 operation(s) for tenants.
  name: Red Hat 3scale Tenants API
  phrasing_intents:
  - id: postMasterApiProvidersXml
    intent: Sign up a new tenant account
    question: How do I create a new tenant account with the master API?
  - id: getMasterApiProviders{id}Xml
    intent: Show a tenant account
    question: What are the details of a tenant account?
  - id: putMasterApiProviders{id}Xml
    intent: Update a tenant's email settings
    question: How do I change the support and finance emails on a tenant?
  - id: deleteMasterApiProviders{id}Xml
    intent: Delete a tenant account
    question: How do I permanently delete a tenant account?
  phrasing_ops: 4
  slug: red-hat-3scale-tenants-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Users API from Red Hat 3scale — 7 operation(s) for users.
  name: Red Hat 3scale Users API
  phrasing_intents:
  - id: getAdminApiAccountsByAccountIdUsersXml
    intent: List users in an account
    question: Which users belong to my 3scale account?
  - id: postAdminApiAccountsByAccountIdUsersXml
    intent: Create a user in an account
    question: How do I add a new user to my 3scale account?
  - id: getAdminApiAccountsByAccountIdUsers{id}Xml
    intent: Get an account user
    question: What are the details of one user in my account?
  - id: putAdminApiAccountsByAccountIdUsers{id}Xml
    intent: Update an account user
    question: Can I change a user's email or password in my account?
  - id: deleteAdminApiAccountsByAccountIdUsers{id}Xml
    intent: Delete an account user
    question: Can I remove a user from my account?
  - id: putAdminApiAccountsByAccountIdUsersByIdActivateXml
    intent: Activate a pending user
    question: How do I activate a user who is still pending?
  - id: putAdminApiAccountsByAccountIdUsersByIdAdminXml
    intent: Make a user an admin
    question: How do I promote a user to admin in my account?
  - id: putAdminApiAccountsByAccountIdUsersByIdMemberXml
    intent: Make a user a member
    question: How do I demote an admin back to a member?
  phrasing_ops: 10
  slug: red-hat-3scale-users-api
- baseURL: https://{tenant}-admin.3scale.net
  baseurl_source: declared
  description: The Webhooks API from Red Hat 3scale — 2 operation(s) for webhooks.
  name: Red Hat 3scale Webhooks API
  phrasing_intents:
  - id: putAdminApiWebhooksJson
    intent: Update the admin webhook URL and settings
    question: How do I change the URL where 3scale sends admin webhooks?
  - id: getAdminApiWebhooksFailuresXml
    intent: List webhooks that failed delivery
    question: Which webhooks failed to deliver after five tries?
  - id: deleteAdminApiWebhooksFailuresXml
    intent: Delete failed webhook delivery records
    question: How do I clear old webhook delivery failures from the admin API?
  phrasing_ops: 3
  slug: red-hat-3scale-webhooks-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Manage developer accounts in the 3scale developer portal
  name: Red Hat 3scale Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List developer accounts (JSON)
    question: How do I list developer accounts with the JSON API?
  - id: createAccount
    intent: Create a developer account (JSON)
    question: How do I create a developer account through the JSON API?
  - id: getAccount
    intent: Get a developer account (JSON)
    question: How do I fetch a developer account with the JSON API?
  - id: updateAccount
    intent: Update a developer account's details
    question: How do I update the organization name on a developer account using the JSON endpoint?
  - id: deleteAccount
    intent: Delete a developer account and its apps
    question: How do I permanently delete a developer account and its applications via the JSON endpoint?
  - id: postAdminApiSignupXml
    intent: Create a developer account with admin user
    question: How do I create a developer account and admin user in one call?
  - id: getAdminApiAccountsXml
    intent: List developer accounts
    question: Which developer accounts exist in my 3scale portal?
  - id: getAdminApiAccounts{id}Xml
    intent: Get a developer account
    question: What are the details of one developer account?
  phrasing_ops: 21
  slug: red-hat-3scale-accounts-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Manage billing invoices for developer accounts
  name: Red Hat 3scale Invoices API
  phrasing_intents:
  - id: listAccountInvoices
    intent: List an account's invoices
    question: Which invoices belong to a particular developer account?
  - id: getAccountInvoice
    intent: Get an invoice for an account
    question: How do I view the line items and total of one invoice for a developer account?
  - id: listAllInvoices
    intent: List all invoices across accounts
    question: How do I see every invoice across all accounts?
  - id: getApiInvoicesXml
    intent: List invoices as XML
    question: How do I list all invoices as XML for a month?
  - id: postApiInvoicesXml
    intent: Create an invoice as XML
    question: How do I create a new invoice through the XML API?
  - id: getApiInvoices{id}Xml
    intent: Get an invoice as XML
    question: How do I fetch one invoice as XML by its ID?
  - id: putApiInvoices{id}Xml
    intent: Update an invoice as XML
    question: How do I change the billing period of an invoice via XML?
  - id: putApiInvoicesByIdStateXml
    intent: Change an invoice's state as XML
    question: How do I mark an XML invoice as paid or cancelled?
  phrasing_ops: 10
  slug: red-hat-3scale-invoices-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Manage applications and their API keys and credentials
  name: Red Hat 3scale Applications API
  phrasing_intents:
  - id: listApplications
    intent: List applications on a developer account
    question: Which applications belong to a particular developer account?
  - id: createApplication
    intent: Create an application on a developer account
    question: How do I create a new application for a developer account?
  - id: getApplication
    intent: Get an application's details and keys
    question: What keys and credentials does a specific application have?
  - id: updateApplication
    intent: Rename, redescribe or reassign an application
    question: Can I change the name or plan of an existing application?
  - id: getApplicationUsage
    intent: Get usage statistics for an application
    question: How many requests has a specific application made?
  phrasing_ops: 5
  slug: red-hat-3scale-applications-api
- baseURL: https://su1.3scale.net
  baseurl_source: declared
  description: Manage API services and their settings
  name: Red Hat 3scale Services API
  phrasing_intents:
  - id: listServices
    intent: List API services
    question: What API services are configured in my 3scale admin portal?
  - id: getService
    intent: Get an API service (JSON)
    question: How do I get the details of a specific API service?
  - id: getAdminApiServicesXml
    intent: List API services in XML
    question: Which API services are configured in the 3scale admin portal?
  - id: postAdminApiServicesXml
    intent: Create an API service
    question: How do I create a new API service through the XML API?
  - id: getAdminApiServices{id}Xml
    intent: Get an API service in XML
    question: How do I read one API service's details as XML?
  - id: putAdminApiServices{id}Xml
    intent: Update an API service
    question: Can I rename an existing API service?
  - id: deleteAdminApiServices{id}Xml
    intent: Delete an API service
    question: What happens to applications and subscriptions when I delete an API service?
  - id: getAdminApiServicesByServiceIdMetricsXml
    intent: List a service's metrics
    question: Which metrics are defined on a given API service?
  phrasing_ops: 19
  slug: red-hat-3scale-services-api
artifact_total: 166
asyncapis:
- description: ''
  name: Red Hat 3Scale Webhooks
  slug: red-hat-3scale-webhooks
collections:
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts API
  slug: postman-red-hat-3scale-accounts-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Applications API
  slug: postman-red-hat-3scale-applications-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Authorization API
  slug: postman-red-hat-3scale-authorization-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Configuration API
  slug: postman-red-hat-3scale-configuration-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts DNS API
  slug: postman-red-hat-3scale-dns-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Health API
  slug: postman-red-hat-3scale-health-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Initialization API
  slug: postman-red-hat-3scale-initialization-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Invoices API
  slug: postman-red-hat-3scale-invoices-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts OAuth API
  slug: postman-red-hat-3scale-oauth-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Payment Transactions API
  slug: postman-red-hat-3scale-payment-transactions-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Plans API
  slug: postman-red-hat-3scale-plans-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Reporting API
  slug: postman-red-hat-3scale-reporting-api
- collection_type: postman
  name: Red Hat 3scale Account Management Accounts Services API
  slug: postman-red-hat-3scale-services-api
- collection_type: open
  name: Red Hat 3scale Account Management API
  slug: open-red-hat-3scale-account-management
- collection_type: open
  name: Red Hat 3scale Account Management Accounts API
  slug: open-red-hat-3scale-accounts-api
- collection_type: open
  name: Red Hat 3scale Analytics API
  slug: open-red-hat-3scale-analytics
- collection_type: open
  name: Red Hat 3scale APIcast Management API
  slug: open-red-hat-3scale-apicast-management
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Applications API
  slug: open-red-hat-3scale-applications-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Authorization API
  slug: open-red-hat-3scale-authorization-api
- collection_type: open
  name: Red Hat 3scale Billing API
  slug: open-red-hat-3scale-billing
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Configuration API
  slug: open-red-hat-3scale-configuration-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts DNS API
  slug: open-red-hat-3scale-dns-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Health API
  slug: open-red-hat-3scale-health-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Initialization API
  slug: open-red-hat-3scale-initialization-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Invoices API
  slug: open-red-hat-3scale-invoices-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts OAuth API
  slug: open-red-hat-3scale-oauth-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Payment Transactions API
  slug: open-red-hat-3scale-payment-transactions-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Plans API
  slug: open-red-hat-3scale-plans-api
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Reporting API
  slug: open-red-hat-3scale-reporting-api
- collection_type: open
  name: Red Hat 3scale Service Management API
  slug: open-red-hat-3scale-service-management
- collection_type: open
  name: Red Hat 3scale Account Management Accounts Services API
  slug: open-red-hat-3scale-services-api
common:
- group: agent
  href: https://artifacts.apis.io/red-hat-3scale/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/red-hat-3scale/overlays/red-hat-3scale-access-tokens-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-3scale-access-tokens-api-phrasing-overlay.yaml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/rules/red-hat-3scale-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-3scale-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/rules/red-hat-3scale-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-3scale-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/json-ld/red-hat-3scale-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-3scale-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/asyncapi/red-hat-3scale-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/red-hat-3scale-webhooks.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/data-model/red-hat-3scale-data-model.yml
  title: ''
  type: DataModel
  url: data-model/red-hat-3scale-data-model.yml
- group: build
  href: https://artifacts.apis.io/red-hat-3scale/cli/red-hat-3scale-cli.yml
  title: ''
  type: CLI
  url: cli/red-hat-3scale-cli.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/conventions/red-hat-3scale-conventions.yml
  title: ''
  type: Conventions
  url: conventions/red-hat-3scale-conventions.yml
- group: operate
  href: https://artifacts.apis.io/red-hat-3scale/lifecycle/red-hat-3scale-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/red-hat-3scale-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/lifecycle/red-hat-3scale-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/red-hat-3scale-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/errors/red-hat-3scale-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/red-hat-3scale-problem-types.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/conformance/red-hat-3scale-conformance.yml
  title: ''
  type: Conformance
  url: conformance/red-hat-3scale-conformance.yml
- group: agent
  href: https://artifacts.apis.io/red-hat-3scale/llms/red-hat-3scale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-hat-3scale-llms.txt
- group: auth
  href: https://artifacts.apis.io/red-hat-3scale/well-known/red-hat-3scale-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/red-hat-3scale-security.txt
- group: agent
  href: https://artifacts.apis.io/red-hat-3scale/well-known/red-hat-3scale-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/red-hat-3scale-well-known.yml
- group: other
  href: https://artifacts.apis.io/red-hat-3scale/hosts/red-hat-3scale-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/red-hat-3scale-hosts.yml
- group: build
  href: https://artifacts.apis.io/red-hat-3scale/integrations/red-hat-3scale-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/red-hat-3scale-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/red-hat-3scale/vendors/red-hat-3scale-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/red-hat-3scale-vendors.yml
- group: build
  href: https://artifacts.apis.io/red-hat-3scale/packages/red-hat-3scale-packages.yml
  title: ''
  type: SDKs
  url: packages/red-hat-3scale-packages.yml
- group: build
  href: https://artifacts.apis.io/red-hat-3scale/packages/red-hat-3scale-packages.yml
  title: ''
  type: Packages
  url: packages/red-hat-3scale-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://access.redhat.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redhat.com/zh-cn/technologies/management/ansible/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.redhat.com/en/about/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://access.redhat.com/management
- group: commercial
  href: https://artifacts.apis.io/red-hat-3scale/plans/red-hat-3scale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/red-hat-3scale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/red-hat-3scale/rate-limits/red-hat-3scale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/red-hat-3scale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat-3scale/finops/red-hat-3scale-finops.yml
  title: ''
  type: FinOps
  url: finops/red-hat-3scale-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://developers.redhat.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://developers.redhat.com/blog/feed
- group: other
  href: https://artifacts.apis.io/red-hat-3scale/capabilities/red-hat-3scale-capability-edges.yml
  title: Red Hat 3scale Business Capability Map
  type: X-CapabilityMap
  url: capabilities/red-hat-3scale-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/3scale/APIcast/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/3scale/APIcast/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/3scale/APIcast/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/3scale/APIcast/blob/master/LICENSE
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.redhat.com/en/trust
- group: auth
  title: ''
  type: Compliance
  url: https://access.redhat.com/compliance/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/red-hat-3scale/overview
- group: agent
  href: https://artifacts.apis.io/red-hat-3scale/agentic-access/red-hat-3scale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/red-hat-3scale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-3scale/security/red-hat-3scale-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/red-hat-3scale-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-3scale/security/red-hat-3scale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-hat-3scale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-3scale/authentication/red-hat-3scale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/red-hat-3scale-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/3scale
- group: company
  title: ''
  type: Website
  url: https://www.redhat.com/en/technologies/jboss-middleware/3scale
- group: docs
  title: ''
  type: Documentation
  url: https://access.redhat.com/documentation/en-us/red_hat_3scale_api_management
- group: start
  title: ''
  type: GettingStarted
  url: https://access.redhat.com/documentation/en-us/red_hat_3scale_api_management/2.14/html/getting_started/index
- group: start
  title: ''
  type: Portal
  url: https://access.redhat.com/products/red-hat-3scale-api-management
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/3scale
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/3scale/APIcast
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/3scale/porta
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/3scale/3scale_toolbox
- group: operate
  title: ''
  type: Support
  url: https://access.redhat.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redhat.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://access.redhat.com/documentation/en-us/red_hat_3scale_api_management/2.14/html/release_notes/index
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/openapi/_original/red-hat-3scale-service-management-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-3scale-service-management-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/openapi/_original/red-hat-3scale-account-management-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-3scale-account-management-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/openapi/_original/red-hat-3scale-analytics-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-3scale-analytics-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/openapi/_original/red-hat-3scale-billing-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-3scale-billing-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/openapi/_original/red-hat-3scale-apicast-management-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-3scale-apicast-management-openapi.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/json-ld/red-hat-3scale-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/red-hat-3scale-context.jsonld
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/json-schema/red-hat-3scale-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red-hat-3scale-account-schema.json
- group: docs
  href: https://artifacts.apis.io/red-hat-3scale/json-schema/red-hat-3scale-application-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red-hat-3scale-application-schema.json
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/json-structure/red-hat-3scale-account-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/red-hat-3scale-account-structure.json
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/rules/red-hat-3scale-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/red-hat-3scale-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-3scale/vocabulary/red-hat-3scale-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/red-hat-3scale-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat-3scale/terms/red-hat-3scale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/red-hat-3scale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/red-hat-3scale/compliance/red-hat-3scale-compliance.yml
  title: ''
  type: Attestations
  url: compliance/red-hat-3scale-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat-3scale/data-license/red-hat-3scale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/red-hat-3scale-data-license.yml
created: '2026-03-16'
description: Red Hat 3scale API Management is an enterprise-grade API management platform that enables organizations to share, secure, distribute, control, and monetize APIs across internal and external teams. It provides a developer portal, analytics, access control, policy enforcement, and billing for REST, SOAP, GraphQL, and other API types. 3scale runs on-premises via OpenShift or as a hosted managed service, and is fully Kubernetes-native.
examples:
- key_count: 2
  name: Red Hat 3scale Authorize Transaction Example
  slug: red-hat-3scale-authorize-transaction-example
- key_count: 2
  name: Red Hat 3scale Create Account Example
  slug: red-hat-3scale-create-account-example
- key_count: 2
  name: Red Hat 3scale List Applications Example
  slug: red-hat-3scale-list-applications-example
finops:
- has_sources: true
  method: generated
  name: Red Hat 3scale Finops
  primary_unit: ''
  service_category: API Management
  slug: red-hat-3scale-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/red-hat-3scale.png
json_schemas:
- name: AccountList
  property_count: 1
  slug: red-hat-3scale-account-list
- name: Red Hat 3scale Account
  property_count: 6
  slug: red-hat-3scale-account
- name: AccountUpdateRequest
  property_count: 4
  slug: red-hat-3scale-account-update-request
- name: AccountList
  property_count: 1
  slug: red-hat-3scale-accountlist
- name: ApplicationCreateRequest
  property_count: 10
  slug: red-hat-3scale-application-create-request
- name: ApplicationList
  property_count: 1
  slug: red-hat-3scale-application-list
- name: ApplicationPlanList
  property_count: 1
  slug: red-hat-3scale-application-plan-list
- name: Red Hat 3scale Application
  property_count: 9
  slug: red-hat-3scale-application
- name: ApplicationUpdateRequest
  property_count: 7
  slug: red-hat-3scale-application-update-request
- name: ApplicationList
  property_count: 1
  slug: red-hat-3scale-applicationlist
- name: ApplicationPlan
  property_count: 7
  slug: red-hat-3scale-applicationplan
- name: ApplicationPlanList
  property_count: 1
  slug: red-hat-3scale-applicationplanlist
- name: AuthorizeResponse
  property_count: 3
  slug: red-hat-3scale-authorize-response
- name: AuthorizeErrorResponse
  property_count: 3
  slug: red-hat-3scale-authorizeerrorresponse
- name: AuthorizeResponse
  property_count: 3
  slug: red-hat-3scale-authorizeresponse
- name: BootResponse
  property_count: 2
  slug: red-hat-3scale-boot-response
- name: BootResponse
  property_count: 2
  slug: red-hat-3scale-bootresponse
- name: CreateAccountRequest
  property_count: 4
  slug: red-hat-3scale-create-account-request
- name: CreateApplicationRequest
  property_count: 3
  slug: red-hat-3scale-create-application-request
- name: CreateAccountRequest
  property_count: 4
  slug: red-hat-3scale-createaccountrequest
- name: CreateApplicationRequest
  property_count: 3
  slug: red-hat-3scale-createapplicationrequest
- name: DnsCacheResponse
  property_count: 1
  slug: red-hat-3scale-dns-cache-response
- name: DnsCacheResponse
  property_count: 1
  slug: red-hat-3scale-dnscacheresponse
- name: GatewayConfig
  property_count: 1
  slug: red-hat-3scale-gateway-config
- name: GatewayConfig
  property_count: 1
  slug: red-hat-3scale-gatewayconfig
- name: InvoiceList
  property_count: 1
  slug: red-hat-3scale-invoice-list
- name: Invoice
  property_count: 11
  slug: red-hat-3scale-invoice
- name: InvoiceLineItem
  property_count: 5
  slug: red-hat-3scale-invoicelineitem
- name: InvoiceList
  property_count: 1
  slug: red-hat-3scale-invoicelist
- name: LivenessStatus
  property_count: 1
  slug: red-hat-3scale-liveness-status
- name: LivenessStatus
  property_count: 1
  slug: red-hat-3scale-livenessstatus
- name: OAuthAuthorizeResponse
  property_count: 2
  slug: red-hat-3scale-oauth-authorize-response
- name: OAuthAuthorizeResponse
  property_count: 2
  slug: red-hat-3scale-oauthauthorizeresponse
- name: PaymentTransactionList
  property_count: 1
  slug: red-hat-3scale-payment-transaction-list
- name: PaymentTransaction
  property_count: 8
  slug: red-hat-3scale-paymenttransaction
- name: PaymentTransactionList
  property_count: 1
  slug: red-hat-3scale-paymenttransactionlist
- name: ReadinessStatus
  property_count: 2
  slug: red-hat-3scale-readiness-status
- name: ReadinessStatus
  property_count: 2
  slug: red-hat-3scale-readinessstatus
- name: ReportRequest
  property_count: 3
  slug: red-hat-3scale-report-request
- name: ReportRequest
  property_count: 3
  slug: red-hat-3scale-reportrequest
- name: ServiceCreateRequest
  property_count: 6
  slug: red-hat-3scale-service-create-request
- name: ServiceList
  property_count: 1
  slug: red-hat-3scale-service-list
- name: Service
  property_count: 6
  slug: red-hat-3scale-service
- name: ServiceUpdateRequest
  property_count: 6
  slug: red-hat-3scale-service-update-request
- name: ServiceList
  property_count: 1
  slug: red-hat-3scale-servicelist
- name: SignupExpressRequest
  property_count: 8
  slug: red-hat-3scale-signup-express-request
- name: StatusInfo
  property_count: 2
  slug: red-hat-3scale-status-info
- name: StatusInfo
  property_count: 2
  slug: red-hat-3scale-statusinfo
- name: TenantCreateRequest
  property_count: 5
  slug: red-hat-3scale-tenant-create-request
- name: TenantUpdateRequest
  property_count: 6
  slug: red-hat-3scale-tenant-update-request
- name: TopApplicationsList
  property_count: 1
  slug: red-hat-3scale-top-applications-list
- name: TopApplication
  property_count: 2
  slug: red-hat-3scale-topapplication
- name: TopApplicationsList
  property_count: 1
  slug: red-hat-3scale-topapplicationslist
- name: Transactions
  property_count: 0
  slug: red-hat-3scale-transactions
- name: TriggerBillingRequest
  property_count: 2
  slug: red-hat-3scale-trigger-billing-request
- name: UpdateAccountRequest
  property_count: 2
  slug: red-hat-3scale-update-account-request
- name: UpdateApplicationRequest
  property_count: 3
  slug: red-hat-3scale-update-application-request
- name: UpdateAccountRequest
  property_count: 2
  slug: red-hat-3scale-updateaccountrequest
- name: UpdateApplicationRequest
  property_count: 3
  slug: red-hat-3scale-updateapplicationrequest
- name: UsageStats
  property_count: 6
  slug: red-hat-3scale-usage-stats
- name: UsageReport
  property_count: 6
  slug: red-hat-3scale-usagereport
- name: UsageStats
  property_count: 6
  slug: red-hat-3scale-usagestats
- name: UserCreateRequest
  property_count: 4
  slug: red-hat-3scale-user-create-request
- name: UserUpdateRequest
  property_count: 4
  slug: red-hat-3scale-user-update-request
json_structures:
- name: Red Hat 3scale Account Structure
  property_count: 0
  slug: red-hat-3scale-account-structure
- name: Red Hat 3scale Structure
  property_count: 0
  slug: red-hat-3scale-structure
jsonld:
- class_count: 3
  name: Red Hat 3Scale Context
  property_count: 20
  slug: red-hat-3scale-context
layout: provider
modified: '2026-11-25'
name: Red Hat 3scale
nav: Providers
network: true
overview: 'Red Hat 3scale publishes 19 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Configuration API, DNS API, Health API, and 47 more. Tagged areas include API Gateway, API Management, Developer Portal, Developer Tools, and Enterprise.


  The Red Hat 3scale catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Red Hat 3scale''s developer surface includes CLI, pricing, engineering blog, authentication, documentation, getting-started guide, developer portal, and 63 more developer resources.'
plans:
- name: Red Hat 3scale Plans Pricing
  plan_count: 2
  slug: red-hat-3scale-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Red Hat 3scale Rate Limits
  slug: red-hat-3scale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Red Hat 3scale — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: red-hat-3scale-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Red Hat 3scale API Rules
  rule_count: 12
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 7
  slug: red-hat-3scale-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: base
      contribution: -1.07
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.18
  coverage:
    artifact_dirs: 46
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 75.0
    discoverability: 83.9
    operational_transparency: 61.9
  open_source:
    applies: true
    score: 50.0
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 95.5
      derived: 0
      marker_coverage: 0.0
      total: 48
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/red-hat-3scale/red-hat-3scale-2026-06-20T192716.png
security:
- kind: authentication
  name: Red Hat 3scale Authentication
  slug: red-hat-3scale-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Red Hat 3scale Domain Security
  slug: red-hat-3scale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Red Hat 3scale Vulnerability Disclosure
  slug: red-hat-3scale-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: red-hat-3scale-create-and-approve-account
  slug: red-hat-3scale-create-and-approve-account
  url: https://artifacts.apis.io/red-hat-3scale/skills/red-hat-3scale-create-and-approve-account.md
- name: red-hat-3scale-invoice-line-item-workflow
  slug: red-hat-3scale-invoice-line-item-workflow
  url: https://artifacts.apis.io/red-hat-3scale/skills/red-hat-3scale-invoice-line-item-workflow.md
- name: red-hat-3scale-invoice-list-and-view
  slug: red-hat-3scale-invoice-list-and-view
  url: https://artifacts.apis.io/red-hat-3scale/skills/red-hat-3scale-invoice-list-and-view.md
- name: red-hat-3scale-service-subscription-create-approve
  slug: red-hat-3scale-service-subscription-create-approve
  url: https://artifacts.apis.io/red-hat-3scale/skills/red-hat-3scale-service-subscription-create-approve.md
- name: red-hat-3scale-tenant-billing-trigger
  slug: red-hat-3scale-tenant-billing-trigger
  url: https://artifacts.apis.io/red-hat-3scale/skills/red-hat-3scale-tenant-billing-trigger.md
slug: red-hat-3scale
tags:
- API Gateway
- API Management
- Developer Portal
- Developer Tools
- Enterprise
- Red Hat
website: https://www.redhat.com/en/technologies/jboss-middleware/3scale
---
