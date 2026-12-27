---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 91
  human_in_the_loop: 7
  name: Tyk Agentic Access
  operation_count: 176
  slug: tyk-agentic-access
  summary_line: 176 operations · 91 acting · 7 human-in-the-loop
api_count: 4
apis:
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: These APIs helps you get,add and delete (CRUD) a list of additional (custom) permissions for your Dashboard users. You can use the created additional permissions with Open Policy Agent (OPA). <br/> On
  name: Tyk Additional Permissions API
  phrasing_intents:
  - id: listAdditionalPermissions
    intent: List additional permissions
    question: What additional permissions are defined for my organisation?
  - id: updateAdditionalPermissions
    intent: Add, update or delete additional permissions
    question: How do I add a new permission like custom_permission?
  phrasing_ops: 2
  slug: tyk-additional-permissions-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The Tyk Dashboard provides a full set of analytics functions and graphs that you can use to segment and view your API traffic and activity.
  name: Tyk Analytics API
  phrasing_intents:
  - id: getAnalyticsOfApiKey
    intent: Get analytics for an API key
    question: How many requests did a particular API key make over a date range?
  - id: getAnalyticsOfOauthClientId
    intent: Get analytics for an OAuth client
    question: Which endpoints did a given OAuth client ID use?
  phrasing_ops: 2
  slug: tyk-analytics-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: An API template is an asset managed by Tyk Dashboard that is used as the starting point - a blueprint - from which you can create a new Tyk OAS API definition. <br/> Templates are used only during the
  name: Tyk Assets API
  phrasing_intents:
  - id: listAssets
    intent: List API definition assets
    question: What API definition assets are stored in the dashboard?
  - id: addAsset
    intent: Create an API definition asset
    question: How do I save an API definition blueprint to the dashboard?
  - id: deleteAsset
    intent: Delete an API definition asset
    question: How do I remove an API definition asset?
  - id: getAsset
    intent: Retrieve an API definition asset
    question: How do I fetch one API definition asset by ID?
  - id: updateAsset
    intent: Update an API definition asset
    question: How do I edit an existing API definition asset?
  phrasing_ops: 5
  slug: tyk-assets-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: An API request made using Basic Authentication will have an Authorization header that contains the API key. The value of the Authorization header will be in the form:</br> `Basic base64Encode(username
  name: Tyk Basic Authentication API
  phrasing_intents:
  - id: createBasicAuthUser
    intent: Create a Basic Auth user
    question: How do I create a Basic Auth user for my Tyk APIs?
  phrasing_ops: 1
  slug: tyk-basic-authentication-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Tyk supports batch requests, so a client makes a single request to the API but gets a compound response object back. This is especially handy if clients have complex requests that have multiple synchr
  name: Tyk Batch Requests API
  phrasing_intents:
  - id: batch
    intent: Run a batch of requests against an API
    question: How do I send several requests to an API in one call?
  phrasing_ops: 1
  slug: tyk-batch-requests-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Sometimes a cache might contain stale data, or it may just need to be cleared because of an invalid configuration. This call will purge all keys associated with a cache on an API-by-API basis.
  name: Tyk Cache Invalidation API
  phrasing_intents:
  - id: invalidateCache
    intent: Invalidate an API's cache
    question: How do I clear the cached responses for an API?
  phrasing_ops: 1
  slug: tyk-cache-invalidation-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Use the endpoints under this tag to manage your certificates. You can add, delete and list certificates using these endpoints.
  name: Tyk Certificates API
  phrasing_intents:
  - id: listCertificates
    intent: List certificates in the org store
    question: Which SSL certificates are stored in my Tyk organization?
  - id: createCertificates
    intent: Upload an SSL certificate
    question: How do I upload a new SSL certificate to the organization store?
  - id: deleteCertificates
    intent: Delete a certificate
    question: How do I remove a certificate from the organization store?
  - id: getCertificate
    intent: Get a certificate by ID
    question: What are the details of a specific certificate?
  - id: deleteCertificateDependencies
    intent: Remove a certificate from all APIs
    question: How do I detach a certificate from every API that uses it?
  - id: getCertificateDependencies
    intent: Find APIs using a certificate
    question: Which APIs use a given certificate as an upstream or client certificate?
  - id: listDetailedCertificates
    intent: List all certificate details
    question: Can I get the full details of every certificate in the org?
  phrasing_ops: 7
  slug: tyk-certificates-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Use the endpoints under this tag to manage your certificates. You can add, delete and list certificates using these endpoints.
  name: Tyk Certs API
  phrasing_intents:
  - id: listCerts
    intent: List certificates in the gateway
    question: Which TLS certificates are installed on my Tyk gateway?
  - id: addCert
    intent: Add a certificate to the gateway
    question: How do I upload a new TLS certificate to the gateway?
  - id: deleteCerts
    intent: Delete a certificate from the gateway
    question: How do I remove a TLS certificate from the gateway?
  phrasing_ops: 3
  slug: tyk-certs-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The CertsTag API from Tyk — 1 operation(s) for certstag.
  name: Tyk CertsTag API
  phrasing_intents:
  - id: listCertsWithIDs
    intent: List certificates by ID
    question: How do I look up several certificates in the gateway at once?
  phrasing_ops: 1
  slug: tyk-certstag-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The Config API from Tyk — 1 operation(s) for config.
  name: Tyk Config API
  phrasing_intents:
  - id: configGet
    intent: Get the current configuration status
    question: What is the current configuration status of my system?
  phrasing_ops: 1
  slug: tyk-config-api
- baseURL: http://localhost/
  baseurl_source: spec
  description: Since the Dashboard can have multiple URLs associated with it. It is possible to force a URL reload by calling an API endpoint of the Dashboard API.
  name: Tyk Dashboard URL Reload API
  phrasing_intents:
  - id: reloadURLs
    intent: Reload dashboard URLs
    question: How do I reload the dashboard URLs after changing them?
  phrasing_ops: 1
  slug: tyk-dashboard-url-reload-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The Debug API from Tyk — 3 operation(s) for debug.
  name: Tyk Debug API
  phrasing_intents:
  - id: debugApiDefinition
    intent: Test an API definition with a sample request
    question: Can I send a sample request to test how an API definition responds?
  - id: debugPprofProfileGet
    intent: Get CPU profiling data
    question: Where can I get CPU profiling data for the gateway?
  - id: debugPprofProfileTypeGet
    intent: Get pprof profiling data for a type
    question: Can I fetch heap or goroutine profiling data from the gateway?
  phrasing_ops: 3
  slug: tyk-debug-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The Env API from Tyk — 1 operation(s) for env.
  name: Tyk Env API
  phrasing_intents:
  - id: envGet
    intent: Get the system configuration status
    question: What is the current configuration status of my system?
  phrasing_ops: 1
  slug: tyk-env-api
- baseURL: http://localhost/
  baseurl_source: spec
  description: To make Tyk installations more portable, the Export API enables you to export key configuration objects required to back-up and re-deploy a basic Tyk Pro installation.
  name: Tyk Export API
  phrasing_intents:
  - id: exportOrgs
    intent: Export one organisation
    question: How do I get the details of a single organisation?
  phrasing_ops: 1
  slug: tyk-export-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The Health API from Tyk — 1 operation(s) for health.
  name: Tyk Health API
  phrasing_intents:
  - id: healthGet
    intent: Check the service is up
    question: Is the service up and running?
  phrasing_ops: 1
  slug: tyk-health-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Check health status of the Tyk Gateway and loaded APIs.
  name: Tyk Health Checking API
  phrasing_intents:
  - id: hello
    intent: Check the health of the Tyk gateway
    question: Is the Tyk gateway up and responding?
  phrasing_ops: 1
  slug: tyk-health-checking-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Force restart of the Gateway or whole cluster.
  name: Tyk Hot Reload API
  phrasing_intents:
  - id: hotReload
    intent: Reload the gateway configuration without downtime
    question: Can I reload the gateway configuration without restarting the server?
  - id: hotReloadGroup
    intent: Reload a group of nodes
    question: How do I reload all nodes in a cluster at once?
  phrasing_ops: 2
  slug: tyk-hot-reload-api
- baseURL: http://localhost/
  baseurl_source: spec
  description: The import API enables you to add Organisations, APIs and Policies back into a Tyk installation while retaining their base IDs so that they work together.
  name: Tyk Import API
  phrasing_intents:
  - id: importOrgs
    intent: Import organisations
    question: How do I bulk import organisations into a Tyk dashboard?
  - id: importAPIs
    intent: Import APIs
    question: How do I import a list of APIs into the dashboard?
  - id: importPolocies
    intent: Import policies
    question: How do I bulk import policies into the dashboard?
  phrasing_ops: 3
  slug: tyk-import-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: All keys that are used to access services via Tyk correspond to a session object that informs Tyk about the context of this particular token, like access rules and rate/quota allowance.
  name: Tyk Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List keys for an API
    question: Which API keys grant access to a particular API?
  - id: deleteApiKeyDetail
    intent: Delete an API key
    question: How do I permanently remove an API key?
  - id: getApiKeyDetail
    intent: Get an API key's details
    question: What are the access rights and rate limits on a specific API key?
  - id: updateApiKeyDetail
    intent: Update an API key's settings
    question: How do I change the rate limit on an API key?
  - id: SearchKeys
    intent: Search API keys by text
    question: Can I find API keys whose ID contains a certain word?
  - id: listKeys
    intent: List all API keys across APIs
    question: What keys exist across all my APIs?
  - id: addKey
    intent: Create an API key
    question: How do I generate a new API key for an API?
  - id: deleteKey
    intent: Delete a key
    question: How do I permanently remove a key?
  phrasing_ops: 22
  slug: tyk-keys-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The Liveness API from Tyk — 1 operation(s) for liveness.
  name: Tyk Liveness API
  phrasing_intents:
  - id: livenessGet
    intent: Check the service liveness status
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: tyk-liveness-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Tyk allows you to work with APIs that you ve designed with the OpenAPI Specification version 3.0.x, making it even easier to get your API up and running. Use the endpoints in this tag to create,delete
  name: Tyk OAS APIs API
  phrasing_intents:
  - id: createApiOAS
    intent: Create an OpenAPI API definition
    question: How do I import an OpenAPI spec as an API in Tyk?
  - id: deleteOASApi
    intent: Delete an OAS API definition
    question: How do I remove an OAS API definition from the dashboard?
  - id: getOASAPIDetails
    intent: Get an OAS API definition
    question: What does the OpenAPI spec of an OAS API contain?
  - id: patchApiOAS
    intent: Patch an OAS API's OpenAPI part
    question: Can I change just the OpenAPI part of an OAS API without touching the Tyk extension?
  - id: updateApiOAS
    intent: Replace an OpenAPI API definition
    question: Can I push a changed OpenAPI spec to an existing API without redeploying?
  - id: getApiCategories
    intent: List categories of an OAS API
    question: Which categories are assigned to an OAS API?
  - id: updateApiCategories
    intent: Set categories on an OAS API
    question: How do I change the categories on an OAS API?
  - id: downloadApiOASPublic
    intent: Export an OAS API without the Tyk extension
    question: Can I export an OAS API without the x-tyk-api-gateway part?
  phrasing_ops: 11
  slug: tyk-oas-apis-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: 'The Tyk Dashboard permission system can be extended by writing custom rules using an Open Policy Agent (OPA). The rules engine works on top of your Dashboard API, which means you can control not only '
  name: Tyk Open Policy Agent API
  phrasing_intents:
  - id: getOPARules
    intent: List Open Policy Agent rules
    question: What OPA rules are configured for my organisation?
  - id: updateOrgOPARules
    intent: Update Open Policy Agent rules
    question: How do I change the OPA rules my organisation uses?
  phrasing_ops: 2
  slug: tyk-open-policy-agent-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: It is possible to force API quota and rate limit across all keys that belong to a specific organisation ID. Rate limiting at an organisation level is useful for creating tiered access levels and trial
  name: Tyk Organisation Quotas API
  phrasing_intents:
  - id: listOrgKeys
    intent: List organisation keys
    question: Which organisation keys are set up for rate limiting?
  - id: deleteOrgKey
    intent: Delete an organisation key
    question: How do I remove the rate limits from an organisation key?
  - id: getOrgKey
    intent: Get an organisation key
    question: What rate limit and quota usage does a given organisation key have?
  - id: addOrgKey
    intent: Create an organisation key
    question: How do I create a new organisation key with a quota?
  - id: updateOrgKey
    intent: Update an organisation key
    question: How do I change the rate limit on an organisation key?
  phrasing_ops: 5
  slug: tyk-organisation-quotas-api
- baseURL: http://localhost/
  baseurl_source: spec
  description: The organisations API gives the ability to manage your Tyk organisation(s).
  name: Tyk Organisations API
  phrasing_intents:
  - id: getOrg
    intent: Get one organisation
    question: How do I look up a single organisation by ID?
  - id: updateOrg
    intent: Update an organisation
    question: How do I change an organisation's details like its owner or APIs?
  - id: deleteOrg
    intent: Delete an organisation
    question: How do I delete an organisation through the admin API?
  - id: getOrgs
    intent: List organisations
    question: Which organisations are defined in my Tyk analytics setup?
  - id: createOrg
    intent: Create an organisation
    question: How do I add a new customer organisation through the admin API?
  phrasing_ops: 5
  slug: tyk-organisations-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: 'Policies are a template that enable you to create access rules, usage quota and rate limits that can be applied to multiple keys. They are a useful way to manage large groups of users, and to enforce '
  name: Tyk Policies API
  phrasing_intents:
  - id: getPolicies
    intent: List portal policies
    question: Which policies are defined in the portal?
  - id: postPolicies
    intent: Create a portal policy
    question: How do I create a new policy definition in the portal?
  - id: deletePolicy
    intent: Delete a portal policy
    question: How do I remove a policy definition from the portal?
  - id: getPolicy
    intent: Get a portal policy
    question: What rate limit and quota does a given portal policy have?
  - id: putPolicies
    intent: Update a portal policy
    question: How do I change the rate limit on an existing portal policy?
  - id: searchPolicies
    intent: Search portal policies
    question: Can I find a portal policy by name?
  - id: listPolicies
    intent: List all policies
    question: What policies exist in my Tyk instance?
  - id: addPolicy
    intent: Create a policy
    question: Can I create a policy to limit how many requests an API key can make?
  phrasing_ops: 11
  slug: tyk-policies-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The Readiness API from Tyk — 1 operation(s) for readiness.
  name: Tyk Readiness API
  phrasing_intents:
  - id: readinessGet
    intent: Check system readiness
    question: Are the essential services and dependencies ready to handle requests?
  phrasing_ops: 1
  slug: tyk-readiness-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Get OAS schema.
  name: Tyk Schema API
  phrasing_intents:
  - id: getSchema
    intent: Get the OpenAPI schema
    question: Where can I download the OpenAPI schema for my Tyk API?
  - id: getTykSchema
    intent: Get the Tyk OAS schema definition
    question: How do I get the Tyk-specific OpenAPI schema definition?
  phrasing_ops: 2
  slug: tyk-schema-api
- baseURL: http://localhost/
  baseurl_source: spec
  description: The Dashboard SSO API allows you to implement custom authentication schemes for the Dashboard and Portal. Our Tyk Identity Broker (TIB) internally also uses this API.
  name: Tyk Single Sign On API
  phrasing_intents:
  - id: generateAuthToken
    intent: Generate a dashboard SSO token
    question: How do I get a temporary admin token for the Tyk dashboard?
  - id: postApiSso
    intent: Generate an API SSO token
    question: Can I generate a token for a user to log in to the API dashboard?
  phrasing_ops: 2
  slug: tyk-single-sign-on-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The Streams APIs API from Tyk — 2 operation(s) for streams apis.
  name: Tyk Streams APIs API
  phrasing_intents:
  - id: createStreamsApi
    intent: Create a Streams API definition
    question: Can I create an API definition for streaming data?
  - id: deleteStreamsApi
    intent: Delete a Streams API definition
    question: How do I remove a Streams API definition from the file store?
  - id: getStreamsAPIDetails
    intent: Get a Streams API definition
    question: What does a particular Streams API definition contain?
  - id: patchApiStreams
    intent: Patch a Streams API's OAS part
    question: Can I update just the OpenAPI part of a Streams API?
  - id: updateStreamsApi
    intent: Update a Streams API definition
    question: Can I replace an existing streaming API definition?
  phrasing_ops: 5
  slug: tyk-streams-apis-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: System API.
  name: Tyk System API
  phrasing_intents:
  - id: getSystemStats
    intent: Get system usage and license stats
    question: How many licenses are used on my Tyk system each day?
  phrasing_ops: 1
  slug: tyk-system-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The Tyk API from Tyk — 3 operation(s) for tyk.
  name: Tyk API
  phrasing_intents:
  - id: listApis
    intent: List all APIs on the gateway
    question: Which APIs are defined on my Tyk gateway?
  - id: createApi
    intent: Create an API definition
    question: How do I add a new API definition to the gateway?
  - id: deleteApi
    intent: Delete an API definition
    question: How do I remove an API definition from the gateway?
  - id: getApi
    intent: Get an API definition
    question: What are the settings of one API definition?
  - id: updateApi
    intent: Update an API definition
    question: How do I change an existing API definition?
  - id: listApiVersions
    intent: List versions of an API
    question: What versions exist for a given API?
  phrasing_ops: 6
  slug: tyk-tyk-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: '**Note: Applies only to Tyk Gateway Community Edition** <br/>'
  name: Tyk OAS APIs
  phrasing_intents:
  - id: listApisOAS
    intent: List all OAS-formatted APIs
    question: Which OpenAPI Specification APIs are configured on my Tyk Gateway?
  - id: createApiOAS
    intent: Create an API from an OAS definition
    question: How do I import an OpenAPI spec as a new API on the gateway?
  - id: deleteOASApi
    intent: Delete an OAS API definition
    question: How do I remove an API definition from the file store?
  - id: getOASApi
    intent: Get an OAS-formatted API definition
    question: What does the OpenAPI spec of one API look like?
  - id: patchApiOAS
    intent: Patch an OAS API's configuration
    question: Can I change just the upstream URL of an API without resending its whole spec?
  - id: updateApiOAS
    intent: Replace an OAS API definition
    question: How do I overwrite an API's full OpenAPI definition?
  - id: downloadApiOASPublic
    intent: Download an OAS API without Tyk extensions
    question: Can I export an API's OpenAPI spec without the x-tyk-api-gateway part?
  - id: listOASApiVersions
    intent: List versions of an OAS API
    question: Which versions exist for an OAS-formatted API?
  phrasing_ops: 10
  slug: tyk-tyk-oas-apis-api
- baseURL: http://localhost/
  baseurl_source: spec
  description: The admin portion of the users API gives you the ability to manage password reset policies for your Dashboard users.
  name: Tyk Users API
  phrasing_intents:
  - id: allowResetPassword
    intent: Allow a user to reset their password
    question: How do I let a user reset their password through the admin API?
  - id: disallowResetPassword
    intent: Disallow a user from resetting their password
    question: How do I stop a user from resetting their password?
  - id: getUsers
    intent: List dashboard users
    question: Who are the users in the dashboard?
  - id: addUser
    intent: Create a dashboard user
    question: How do I create a new user in the dashboard?
  - id: deleteUser
    intent: Delete a dashboard user
    question: How do I remove a user from the dashboard?
  - id: getUser
    intent: Get a dashboard user's details
    question: What are the details of a specific dashboard user?
  - id: updateUser
    intent: Update a dashboard user
    question: How do I deactivate a user so they log out of the dashboard?
  - id: resetUserKey
    intent: Reset a user's dashboard API key
    question: How do I rotate a user's dashboard API access key?
  phrasing_ops: 13
  slug: tyk-users-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Webhooks are a great way to let external applications know about the status of a user, an API or an event that has occurred in the Tyk gateway <br/> You can create webhooks that you can then re-use in
  name: Tyk Webhooks API
  phrasing_intents:
  - id: getWebhookList
    intent: List webhooks
    question: Which webhooks are configured in my Tyk dashboard?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send a notification to a URL when a key is revoked?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: getWebhookDetail
    intent: Get a webhook
    question: What URL and method does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  phrasing_ops: 5
  slug: tyk-webhooks-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Use the endpoints under this tags to update,add ,delete and fetch the classic APIs.
  name: Tyk APIs API
  phrasing_intents:
  - id: getApis
    intent: List all API definitions
    question: Which APIs are defined in my Tyk dashboard?
  - id: postApis
    intent: Create an API definition
    question: How do I define a new API in the dashboard?
  - id: getApiAccessRights
    intent: List who has access to an API
    question: Which users and user groups have access to a given API?
  - id: updateApiAccessRights
    intent: Set who has access to an API
    question: How do I restrict an API to specific users or user groups?
  - id: deleteApi
    intent: Delete an API definition
    question: How do I remove an API from the dashboard?
  - id: getApi
    intent: Get one API definition
    question: What are the settings of a specific API?
  - id: putApi
    intent: Update an API definition
    question: How do I change an existing API's definition?
  - id: getApiUrl
    intent: Get an API's base path and host
    question: What base path and host does a given API use?
  phrasing_ops: 13
  slug: tyk-apis-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: Use the endpoints in this tag to manage OAuth flow.
  name: Tyk OAUTH API
  phrasing_intents:
  - id: getOathClientsList
    intent: List OAuth clients for an API
    question: Which OAuth client apps are registered on my Tyk instance for an API?
  - id: createNewClientApp
    intent: Create an OAuth client app
    question: How do I register a new OAuth client app with a redirect URI?
  - id: deleteOathClient
    intent: Delete an OAuth client
    question: Can I delete an OAuth client app I no longer use?
  - id: getOAuthClientDetail
    intent: Get an OAuth client's details
    question: What redirect URI and policy does a specific OAuth client have?
  - id: getClientTokens
    intent: List tokens issued to an OAuth client
    question: Which access and refresh tokens exist for an OAuth client?
  - id: listOAuthClients
    intent: List OAuth clients for an API
    question: Which OAuth clients are registered against my API?
  - id: deleteOAuthClient
    intent: Delete an OAuth client
    question: What happens to tokens already issued by an OAuth client after I delete it?
  - id: getOAuthClient
    intent: Get an OAuth client's details
    question: What policy ID, redirect URI and description are set on an OAuth client?
  phrasing_ops: 17
  slug: tyk-oauth-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The Audit Logs API from Tyk — 1 operation(s) for audit logs.
  name: Tyk Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit logs
    question: Who changed what in the Tyk dashboard last week?
  phrasing_ops: 1
  slug: tyk-audit-logs-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: The data planes API from Tyk — 1 operation(s) for data planes.
  name: Tyk data planes API
  phrasing_intents:
  - id: dataplanesGet
    intent: List connected data plane nodes
    question: Which data plane nodes are connected to my MDCB?
  phrasing_ops: 1
  slug: tyk-data-planes-api
- baseURL_template: https://{tenant}
  baseurl_source: spec_template
  description: 'When you have a large number of users and teams with different access requirements, instead of setting permissions per user, you can create a user group and configure the permissions for all users in '
  name: Tyk User Group API
  phrasing_intents:
  - id: listUserGroups
    intent: List user groups
    question: Which user groups are defined in my organization?
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a group of users with the same permissions?
  - id: deleteUserGroup
    intent: Delete a user group
    question: How do I remove a user group I no longer need?
  - id: getUserGroup
    intent: Get a user group
    question: What permissions does a particular user group have?
  - id: updateUserGroup
    intent: Update a user group
    question: How do I change the permissions of an existing user group?
  phrasing_ops: 5
  slug: tyk-user-group-api
artifact_total: 863
asyncapis:
- description: ''
  name: Tyk Webhooks
  slug: tyk-webhooks
collections:
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions API
  slug: postman-tyk-additional-permissions-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Analytics API
  slug: postman-tyk-analytics-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions APIs API
  slug: postman-tyk-apis-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Assets API
  slug: postman-tyk-assets-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions AuditLogs API
  slug: postman-tyk-auditlogs-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Basic Authentication API
  slug: postman-tyk-basic-authentication-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Batch Requests API
  slug: postman-tyk-batch-requests-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Cache Invalidation API
  slug: postman-tyk-cache-invalidation-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Certificates API
  slug: postman-tyk-certificates-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Certs API
  slug: postman-tyk-certs-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions CertsTag API
  slug: postman-tyk-certstag-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Config API
  slug: postman-tyk-config-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Dashboard URL Reload API
  slug: postman-tyk-dashboard-url-reload-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Dataplanes API
  slug: postman-tyk-dataplanes-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Debug API
  slug: postman-tyk-debug-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Env API
  slug: postman-tyk-env-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Export API
  slug: postman-tyk-export-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Health API
  slug: postman-tyk-health-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Health Checking API
  slug: postman-tyk-health-checking-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Hot Reload API
  slug: postman-tyk-hot-reload-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Import API
  slug: postman-tyk-import-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Keys API
  slug: postman-tyk-keys-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Liveness API
  slug: postman-tyk-liveness-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions OAS APIs API
  slug: postman-tyk-oas-apis-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Oauth API
  slug: postman-tyk-oauth-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Open Policy Agent API
  slug: postman-tyk-open-policy-agent-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Organisation Quotas API
  slug: postman-tyk-organisation-quotas-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Organisations API
  slug: postman-tyk-organisations-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Policies API
  slug: postman-tyk-policies-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Readiness API
  slug: postman-tyk-readiness-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Schema API
  slug: postman-tyk-schema-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Single Sign On API
  slug: postman-tyk-single-sign-on-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Streams APIs API
  slug: postman-tyk-streams-apis-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions System API
  slug: postman-tyk-system-api
- collection_type: postman
  name: Dashboard Admin Additional Permissions Tyk API
  slug: postman-tyk-tyk-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Tyk OAS APIs API
  slug: postman-tyk-tyk-oas-apis-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions UserGroup API
  slug: postman-tyk-usergroup-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Users API
  slug: postman-tyk-users-api
- collection_type: postman
  name: Tyk Dashboard Admin Additional Permissions Webhooks API
  slug: postman-tyk-webhooks-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions API
  slug: open-tyk-additional-permissions-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Analytics API
  slug: open-tyk-analytics-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions APIs API
  slug: open-tyk-apis-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Assets API
  slug: open-tyk-assets-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions AuditLogs API
  slug: open-tyk-auditlogs-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Basic Authentication API
  slug: open-tyk-basic-authentication-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Batch Requests API
  slug: open-tyk-batch-requests-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Cache Invalidation API
  slug: open-tyk-cache-invalidation-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Certificates API
  slug: open-tyk-certificates-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Certs API
  slug: open-tyk-certs-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions CertsTag API
  slug: open-tyk-certstag-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Config API
  slug: open-tyk-config-api
- collection_type: open
  name: Tyk Dashboard Admin API
  slug: open-tyk-dashboard-admin-api
- collection_type: open
  name: Tyk Dashboard API
  slug: open-tyk-dashboard-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Dashboard URL Reload API
  slug: open-tyk-dashboard-url-reload-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Dataplanes API
  slug: open-tyk-dataplanes-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Debug API
  slug: open-tyk-debug-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Env API
  slug: open-tyk-env-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Export API
  slug: open-tyk-export-api
- collection_type: open
  name: Tyk Gateway API
  slug: open-tyk-gateway-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Health API
  slug: open-tyk-health-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Health Checking API
  slug: open-tyk-health-checking-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Hot Reload API
  slug: open-tyk-hot-reload-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Import API
  slug: open-tyk-import-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Keys API
  slug: open-tyk-keys-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Liveness API
  slug: open-tyk-liveness-api
- collection_type: open
  name: Tyk MDCB Data Planes and Diagnostics API
  slug: open-tyk-mdcb-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions OAS APIs API
  slug: open-tyk-oas-apis-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Oauth API
  slug: open-tyk-oauth-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Open Policy Agent API
  slug: open-tyk-open-policy-agent-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Organisation Quotas API
  slug: open-tyk-organisation-quotas-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Organisations API
  slug: open-tyk-organisations-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Policies API
  slug: open-tyk-policies-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Readiness API
  slug: open-tyk-readiness-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Schema API
  slug: open-tyk-schema-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Single Sign On API
  slug: open-tyk-single-sign-on-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Streams APIs API
  slug: open-tyk-streams-apis-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions System API
  slug: open-tyk-system-api
- collection_type: open
  name: Dashboard Admin Additional Permissions Tyk API
  slug: open-tyk-tyk-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Tyk OAS APIs API
  slug: open-tyk-tyk-oas-apis-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions UserGroup API
  slug: open-tyk-usergroup-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Users API
  slug: open-tyk-users-api
- collection_type: open
  name: Tyk Dashboard Admin Additional Permissions Webhooks API
  slug: open-tyk-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/tyk/plans/tyk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tyk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tyk/rate-limits/tyk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tyk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tyk/finops/tyk-finops.yml
  title: ''
  type: FinOps
  url: finops/tyk-finops.yml
- group: other
  href: https://artifacts.apis.io/tyk/vendor-facets/tyk-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/tyk-vendor-facets.yml
- group: commercial
  title: MPL-2.0
  type: License
  url: https://github.com/TykTechnologies/tyk/blob/master/LICENSE.md
- group: company
  title: ''
  type: Website
  url: https://www.tyk.io/
- group: other
  href: https://artifacts.apis.io/tyk/capabilities/tyk-capability-edges.yml
  title: Tyk Business Capability Map
  type: CapabilityMap
  url: capabilities/tyk-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/TykTechnologies/tyk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/TykTechnologies/tyk/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/TykTechnologies/tyk/blob/master/CONTRIBUTING.md
- group: auth
  title: ''
  type: Security
  url: https://tyk.io/responsible-disclosure/
- group: auth
  title: ''
  type: Compliance
  url: https://tyk.io/gdpr
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tyk.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tyk.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tyk.io/terms-conditions
- group: start
  title: ''
  type: Signup
  url: https://tyk.io/sign-up/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tyk/overview
- group: agent
  href: https://artifacts.apis.io/tyk/agentic-access/tyk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tyk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tyk/security/tyk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tyk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tyk/security/tyk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tyk/authentication/tyk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tyk-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tyk
- group: start
  title: ''
  type: Portal
  url: https://tyk.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tyk.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://tyk.io/docs/getting-started/
- group: auth
  title: ''
  type: Authentication
  url: https://tyk.io/docs/basic-config-and-security/security/authentication-authorization/
- group: company
  title: ''
  type: Blog
  url: https://tyk.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tyk.io/docs/developer-support/release-notes/dashboard
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TykTechnologies
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/TykTechnologies/tyk
- group: operate
  title: ''
  type: Support
  url: https://community.tyk.io/
- group: operate
  title: ''
  type: FAQ
  url: https://tyk.io/docs/frequently-asked-questions/
- group: commercial
  title: ''
  type: Pricing
  url: https://tyk.io/price-comparison/
- group: build
  title: ''
  type: CLI
  url: https://github.com/TykTechnologies/tyk-cli
- group: build
  title: Go Gateway SDK
  type: SDKs
  url: https://github.com/TykTechnologies/tyk
- group: design
  href: https://artifacts.apis.io/tyk/rules/tyk-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tyk-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tyk/vocabulary/tyk-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/tyk-vocabulary.yaml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/TykTechnologies/tyk-dashboard-mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://tyk.io/docs/llms.txt
- group: commercial
  href: https://artifacts.apis.io/tyk/terms/tyk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tyk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tyk/privacy/tyk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tyk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tyk/compliance/tyk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tyk-compliance.yml
- group: other
  href: https://artifacts.apis.io/tyk/eligibility/tyk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tyk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tyk/ai-preferences/tyk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tyk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tyk/data-license/tyk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tyk-data-license.yml
created: '2026-03-18'
description: Tyk is an open-source API gateway and management platform supporting REST, GraphQL, gRPC, and Async APIs with a developer portal, analytics, and flexible deployment across cloud, on-premise, and hybrid environments.
examples:
- key_count: 9
  name: Tyk Gateway Access Definition Example
  slug: tyk-gateway-access-definition-example
- key_count: 2
  name: Tyk Gateway Access Spec Example
  slug: tyk-gateway-access-spec-example
- key_count: 2
  name: Tyk Gateway Allowance Example
  slug: tyk-gateway-allowance-example
- key_count: 3
  name: Tyk Gateway Analytics Plugin Config Example
  slug: tyk-gateway-analytics-plugin-config-example
- key_count: 1
  name: Tyk Gateway Api All Certificate Basics Example
  slug: tyk-gateway-api-all-certificate-basics-example
- key_count: 1
  name: Tyk Gateway Api All Certificates Example
  slug: tyk-gateway-api-all-certificates-example
- key_count: 1
  name: Tyk Gateway Api All Keys Example
  slug: tyk-gateway-api-all-keys-example
- key_count: 3
  name: Tyk Gateway Api Certificate Status Message Example
  slug: tyk-gateway-api-certificate-status-message-example
- key_count: 74
  name: Tyk Gateway Api Definition Example
  slug: tyk-gateway-api-definition-example
- key_count: 9
  name: Tyk Gateway Api Limit Example
  slug: tyk-gateway-api-limit-example
- key_count: 4
  name: Tyk Gateway Api Modify Key Success Example
  slug: tyk-gateway-api-modify-key-success-example
- key_count: 2
  name: Tyk Gateway Api Status Message Example
  slug: tyk-gateway-api-status-message-example
- key_count: 9
  name: Tyk Gateway Auth Config Example
  slug: tyk-gateway-auth-config-example
- key_count: 3
  name: Tyk Gateway Auth Provider Meta Example
  slug: tyk-gateway-auth-provider-meta-example
- key_count: 2
  name: Tyk Gateway Auth Source Example
  slug: tyk-gateway-auth-source-example
- key_count: 0
  name: Tyk Gateway Auth Sources Example
  slug: tyk-gateway-auth-sources-example
- key_count: 3
  name: Tyk Gateway Authentication Example
  slug: tyk-gateway-authentication-example
- key_count: 4
  name: Tyk Gateway Authentication Plugin Example
  slug: tyk-gateway-authentication-plugin-example
- key_count: 2
  name: Tyk Gateway Basic Auth Data Example
  slug: tyk-gateway-basic-auth-data-example
- key_count: 3
  name: Tyk Gateway Batch Reply Unit Example
  slug: tyk-gateway-batch-reply-unit-example
- key_count: 2
  name: Tyk Gateway Batch Request Structure Example
  slug: tyk-gateway-batch-request-structure-example
- key_count: 0
  name: Tyk Gateway Boolean Query Param Example
  slug: tyk-gateway-boolean-query-param-example
- key_count: 7
  name: Tyk Gateway Cache Example
  slug: tyk-gateway-cache-example
- key_count: 6
  name: Tyk Gateway Cache Meta Example
  slug: tyk-gateway-cache-meta-example
- key_count: 7
  name: Tyk Gateway Cache Options Example
  slug: tyk-gateway-cache-options-example
- key_count: 4
  name: Tyk Gateway Cache Plugin Example
  slug: tyk-gateway-cache-plugin-example
- key_count: 1
  name: Tyk Gateway Certificate Pinning Example
  slug: tyk-gateway-certificate-pinning-example
- key_count: 8
  name: Tyk Gateway Certs Certificate Basics Example
  slug: tyk-gateway-certs-certificate-basics-example
- key_count: 7
  name: Tyk Gateway Certs Certificate Meta Example
  slug: tyk-gateway-certs-certificate-meta-example
- key_count: 2
  name: Tyk Gateway Check Command Example
  slug: tyk-gateway-check-command-example
- key_count: 5
  name: Tyk Gateway Circuit Breaker Example
  slug: tyk-gateway-circuit-breaker-example
- key_count: 7
  name: Tyk Gateway Circuit Breaker Meta Example
  slug: tyk-gateway-circuit-breaker-meta-example
- key_count: 2
  name: Tyk Gateway Client Certificates Example
  slug: tyk-gateway-client-certificates-example
- key_count: 2
  name: Tyk Gateway Client To Policy Example
  slug: tyk-gateway-client-to-policy-example
- key_count: 1
  name: Tyk Gateway Context Variables Example
  slug: tyk-gateway-context-variables-example
- key_count: 9
  name: Tyk Gateway Cors Config Example
  slug: tyk-gateway-cors-config-example
- key_count: 9
  name: Tyk Gateway Cors Example
  slug: tyk-gateway-cors-example
- key_count: 1
  name: Tyk Gateway Custom Plugin Authentication Example
  slug: tyk-gateway-custom-plugin-authentication-example
- key_count: 5
  name: Tyk Gateway Custom Plugin Example
  slug: tyk-gateway-custom-plugin-example
- key_count: 0
  name: Tyk Gateway Custom Plugins Example
  slug: tyk-gateway-custom-plugins-example
- key_count: 2
  name: Tyk Gateway Datasource Mapping Configuration Example
  slug: tyk-gateway-datasource-mapping-configuration-example
- key_count: 2
  name: Tyk Gateway Datasource Source Config Example
  slug: tyk-gateway-datasource-source-config-example
- key_count: 2
  name: Tyk Gateway Datasource Type Field Configuration Example
  slug: tyk-gateway-datasource-type-field-configuration-example
- key_count: 1
  name: Tyk Gateway Detailed Activity Logs Example
  slug: tyk-gateway-detailed-activity-logs-example
- key_count: 1
  name: Tyk Gateway Detailed Tracing Example
  slug: tyk-gateway-detailed-tracing-example
- key_count: 3
  name: Tyk Gateway Domain Example
  slug: tyk-gateway-domain-example
- key_count: 2
  name: Tyk Gateway Domain To Certificate Example
  slug: tyk-gateway-domain-to-certificate-example
- key_count: 5
  name: Tyk Gateway End Point Meta Example
  slug: tyk-gateway-end-point-meta-example
- key_count: 1
  name: Tyk Gateway Endpoint Example
  slug: tyk-gateway-endpoint-example
- key_count: 1
  name: Tyk Gateway Endpoint Method Example
  slug: tyk-gateway-endpoint-method-example
- key_count: 4
  name: Tyk Gateway Endpoint Method Meta Example
  slug: tyk-gateway-endpoint-method-meta-example
- key_count: 0
  name: Tyk Gateway Endpoint Methods Example
  slug: tyk-gateway-endpoint-methods-example
- key_count: 4
  name: Tyk Gateway Endpoint Post Plugin Example
  slug: tyk-gateway-endpoint-post-plugin-example
- key_count: 0
  name: Tyk Gateway Endpoint Post Plugins Example
  slug: tyk-gateway-endpoint-post-plugins-example
- key_count: 0
  name: Tyk Gateway Endpoints Example
  slug: tyk-gateway-endpoints-example
- key_count: 2
  name: Tyk Gateway Enforce Timeout Example
  slug: tyk-gateway-enforce-timeout-example
- key_count: 5
  name: Tyk Gateway Event Handler Example
  slug: tyk-gateway-event-handler-example
- key_count: 1
  name: Tyk Gateway Event Handler Meta Config Example
  slug: tyk-gateway-event-handler-meta-config-example
- key_count: 2
  name: Tyk Gateway Event Handler Trigger Config Example
  slug: tyk-gateway-event-handler-trigger-config-example
- key_count: 0
  name: Tyk Gateway Event Handlers Example
  slug: tyk-gateway-event-handlers-example
- key_count: 26
  name: Tyk Gateway Extended Paths Set Example
  slug: tyk-gateway-extended-paths-set-example
- key_count: 2
  name: Tyk Gateway External O Auth Example
  slug: tyk-gateway-external-o-auth-example
- key_count: 2
  name: Tyk Gateway Field Access Definition Example
  slug: tyk-gateway-field-access-definition-example
- key_count: 1
  name: Tyk Gateway Field Limits Example
  slug: tyk-gateway-field-limits-example
- key_count: 4
  name: Tyk Gateway From Oas Examples Example
  slug: tyk-gateway-from-oas-examples-example
- key_count: 2
  name: Tyk Gateway Gateway Tags Example
  slug: tyk-gateway-gateway-tags-example
- key_count: 0
  name: Tyk Gateway Global Example
  slug: tyk-gateway-global-example
- key_count: 3
  name: Tyk Gateway Global Rate Limit Example
  slug: tyk-gateway-global-rate-limit-example
- key_count: 5
  name: Tyk Gateway Go Plugin Meta Example
  slug: tyk-gateway-go-plugin-meta-example
- key_count: 0
  name: Tyk Gateway Graph Access Definition Example
  slug: tyk-gateway-graph-access-definition-example
- key_count: 6
  name: Tyk Gateway Graph Ql Config Example
  slug: tyk-gateway-graph-ql-config-example
- key_count: 3
  name: Tyk Gateway Graph Ql Engine Config Example
  slug: tyk-gateway-graph-ql-engine-config-example
- key_count: 5
  name: Tyk Gateway Graph Ql Engine Data Source Example
  slug: tyk-gateway-graph-ql-engine-data-source-example
- key_count: 4
  name: Tyk Gateway Graph Ql Field Config Example
  slug: tyk-gateway-graph-ql-field-config-example
- key_count: 1
  name: Tyk Gateway Graph Ql Introspection Config Example
  slug: tyk-gateway-graph-ql-introspection-config-example
- key_count: 2
  name: Tyk Gateway Graph Ql Playground Example
  slug: tyk-gateway-graph-ql-playground-example
- key_count: 4
  name: Tyk Gateway Graph Ql Proxy Config Example
  slug: tyk-gateway-graph-ql-proxy-config-example
- key_count: 1
  name: Tyk Gateway Graph Ql Proxy Features Config Example
  slug: tyk-gateway-graph-ql-proxy-features-config-example
- key_count: 1
  name: Tyk Gateway Graph Ql Response Extensions Example
  slug: tyk-gateway-graph-ql-response-extensions-example
- key_count: 1
  name: Tyk Gateway Graph Ql Subgraph Config Example
  slug: tyk-gateway-graph-ql-subgraph-config-example
- key_count: 6
  name: Tyk Gateway Graph Ql Subgraph Entity Example
  slug: tyk-gateway-graph-ql-subgraph-entity-example
- key_count: 5
  name: Tyk Gateway Graph Ql Supergraph Config Example
  slug: tyk-gateway-graph-ql-supergraph-config-example
- key_count: 2
  name: Tyk Gateway Graph Ql Type Fields Example
  slug: tyk-gateway-graph-ql-type-fields-example
- key_count: 2
  name: Tyk Gateway Graphql Type Example
  slug: tyk-gateway-graphql-type-example
- key_count: 4
  name: Tyk Gateway Hard Timeout Meta Example
  slug: tyk-gateway-hard-timeout-meta-example
- key_count: 2
  name: Tyk Gateway Header Example
  slug: tyk-gateway-header-example
- key_count: 6
  name: Tyk Gateway Header Injection Meta Example
  slug: tyk-gateway-header-injection-meta-example
- key_count: 0
  name: Tyk Gateway Headers Example
  slug: tyk-gateway-headers-example
- key_count: 5
  name: Tyk Gateway Health Check Item Example
  slug: tyk-gateway-health-check-item-example
- key_count: 5
  name: Tyk Gateway Health Check Response Example
  slug: tyk-gateway-health-check-response-example
- key_count: 3
  name: Tyk Gateway Hmac Example
  slug: tyk-gateway-hmac-example
- key_count: 8
  name: Tyk Gateway Host Check Object Example
  slug: tyk-gateway-host-check-object-example
- key_count: 0
  name: Tyk Gateway Http Header Example
  slug: tyk-gateway-http-header-example
- key_count: 5
  name: Tyk Gateway Id Extractor Config Example
  slug: tyk-gateway-id-extractor-config-example
- key_count: 3
  name: Tyk Gateway Id Extractor Example
  slug: tyk-gateway-id-extractor-example
- key_count: 5
  name: Tyk Gateway Info Example
  slug: tyk-gateway-info-example
- key_count: 1
  name: Tyk Gateway Internal Example
  slug: tyk-gateway-internal-example
- key_count: 3
  name: Tyk Gateway Internal Meta Example
  slug: tyk-gateway-internal-meta-example
- key_count: 2
  name: Tyk Gateway Introspection Cache Example
  slug: tyk-gateway-introspection-cache-example
- key_count: 5
  name: Tyk Gateway Introspection Example
  slug: tyk-gateway-introspection-example
- key_count: 1
  name: Tyk Gateway Jwt Data Example
  slug: tyk-gateway-jwt-data-example
- key_count: 7
  name: Tyk Gateway Jwt Validation Example
  slug: tyk-gateway-jwt-validation-example
- key_count: 2
  name: Tyk Gateway Listen Path Example
  slug: tyk-gateway-listen-path-example
- key_count: 4
  name: Tyk Gateway Method Transform Meta Example
  slug: tyk-gateway-method-transform-meta-example
- key_count: 5
  name: Tyk Gateway Middleware Definition Example
  slug: tyk-gateway-middleware-definition-example
- key_count: 0
  name: Tyk Gateway Middleware Example
  slug: tyk-gateway-middleware-example
- key_count: 4
  name: Tyk Gateway Middleware Id Extractor Example
  slug: tyk-gateway-middleware-id-extractor-example
- key_count: 5
  name: Tyk Gateway Middleware Section Example
  slug: tyk-gateway-middleware-section-example
- key_count: 3
  name: Tyk Gateway Mock Response Example
  slug: tyk-gateway-mock-response-example
- key_count: 7
  name: Tyk Gateway Mock Response Meta Example
  slug: tyk-gateway-mock-response-meta-example
- key_count: 1
  name: Tyk Gateway Monitor Example
  slug: tyk-gateway-monitor-example
- key_count: 2
  name: Tyk Gateway Mutual Tls Example
  slug: tyk-gateway-mutual-tls-example
- key_count: 7
  name: Tyk Gateway New Client Request Example
  slug: tyk-gateway-new-client-request-example
- key_count: 2
  name: Tyk Gateway Notifications Manager Example
  slug: tyk-gateway-notifications-manager-example
- key_count: 2
  name: Tyk Gateway O Auth Client Token Example
  slug: tyk-gateway-o-auth-client-token-example
- key_count: 3
  name: Tyk Gateway Oas Schema Response Example
  slug: tyk-gateway-oas-schema-response-example
- key_count: 2
  name: Tyk Gateway Oid Provider Config Example
  slug: tyk-gateway-oid-provider-config-example
- key_count: 3
  name: Tyk Gateway Oidc Example
  slug: tyk-gateway-oidc-example
- key_count: 2
  name: Tyk Gateway Open Id Options Example
  slug: tyk-gateway-open-id-options-example
- key_count: 0
  name: Tyk Gateway Operation Example
  slug: tyk-gateway-operation-example
- key_count: 0
  name: Tyk Gateway Operations Example
  slug: tyk-gateway-operations-example
- key_count: 1
  name: Tyk Gateway Paginated O Auth Client Tokens Example
  slug: tyk-gateway-paginated-o-auth-client-tokens-example
- key_count: 3
  name: Tyk Gateway Pagination Status Example
  slug: tyk-gateway-pagination-status-example
- key_count: 4
  name: Tyk Gateway Persist Graph Ql Meta Example
  slug: tyk-gateway-persist-graph-ql-meta-example
- key_count: 2
  name: Tyk Gateway Pinned Public Key Example
  slug: tyk-gateway-pinned-public-key-example
- key_count: 0
  name: Tyk Gateway Pinned Public Keys Example
  slug: tyk-gateway-pinned-public-keys-example
- key_count: 0
  name: Tyk Gateway Pkix Name Example
  slug: tyk-gateway-pkix-name-example
- key_count: 2
  name: Tyk Gateway Plugin Bundle Example
  slug: tyk-gateway-plugin-bundle-example
- key_count: 2
  name: Tyk Gateway Plugin Config Data Example
  slug: tyk-gateway-plugin-config-data-example
- key_count: 1
  name: Tyk Gateway Plugin Config Example
  slug: tyk-gateway-plugin-config-example
- key_count: 21
  name: Tyk Gateway Policy Example
  slug: tyk-gateway-policy-example
- key_count: 5
  name: Tyk Gateway Policy Partitions Example
  slug: tyk-gateway-policy-partitions-example
- key_count: 2
  name: Tyk Gateway Policy Update Obj Example
  slug: tyk-gateway-policy-update-obj-example
- key_count: 0
  name: Tyk Gateway Post Authentication Plugin Example
  slug: tyk-gateway-post-authentication-plugin-example
- key_count: 0
  name: Tyk Gateway Post Plugin Example
  slug: tyk-gateway-post-plugin-example
- key_count: 0
  name: Tyk Gateway Pre Plugin Example
  slug: tyk-gateway-pre-plugin-example
- key_count: 0
  name: Tyk Gateway Provider Example
  slug: tyk-gateway-provider-example
- key_count: 2
  name: Tyk Gateway Provider Type2 Example
  slug: tyk-gateway-provider-type2-example
- key_count: 9
  name: Tyk Gateway Proxy Config Example
  slug: tyk-gateway-proxy-config-example
- key_count: 3
  name: Tyk Gateway Rate Limit Endpoint Example
  slug: tyk-gateway-rate-limit-endpoint-example
- key_count: 3
  name: Tyk Gateway Rate Limit Example
  slug: tyk-gateway-rate-limit-example
- key_count: 5
  name: Tyk Gateway Rate Limit Meta Example
  slug: tyk-gateway-rate-limit-meta-example
- key_count: 5
  name: Tyk Gateway Rate Limit Smoothing Example
  slug: tyk-gateway-rate-limit-smoothing-example
- key_count: 2
  name: Tyk Gateway Rate Limit Type2 Example
  slug: tyk-gateway-rate-limit-type2-example
- key_count: 4
  name: Tyk Gateway Request Definition Example
  slug: tyk-gateway-request-definition-example
- key_count: 2
  name: Tyk Gateway Request Headers Rewrite Config Example
  slug: tyk-gateway-request-headers-rewrite-config-example
- key_count: 7
  name: Tyk Gateway Request Signing Meta Example
  slug: tyk-gateway-request-signing-meta-example
- key_count: 2
  name: Tyk Gateway Request Size Limit Example
  slug: tyk-gateway-request-size-limit-example
- key_count: 4
  name: Tyk Gateway Request Size Meta Example
  slug: tyk-gateway-request-size-meta-example
- key_count: 0
  name: Tyk Gateway Response Plugin Example
  slug: tyk-gateway-response-plugin-example
- key_count: 2
  name: Tyk Gateway Response Processor Example
  slug: tyk-gateway-response-processor-example
- key_count: 2
  name: Tyk Gateway Routing Trigger Example
  slug: tyk-gateway-routing-trigger-example
- key_count: 5
  name: Tyk Gateway Routing Trigger Options Example
  slug: tyk-gateway-routing-trigger-options-example
- key_count: 2
  name: Tyk Gateway Scope Claim Example
  slug: tyk-gateway-scope-claim-example
- key_count: 2
  name: Tyk Gateway Scope To Policy Example
  slug: tyk-gateway-scope-to-policy-example
- key_count: 0
  name: Tyk Gateway Scopes Example
  slug: tyk-gateway-scopes-example
- key_count: 2
  name: Tyk Gateway Scopes Type2 Example
  slug: tyk-gateway-scopes-type2-example
- key_count: 0
  name: Tyk Gateway Security Schemes Example
  slug: tyk-gateway-security-schemes-example
- key_count: 0
  name: Tyk Gateway Server Example
  slug: tyk-gateway-server-example
- key_count: 2
  name: Tyk Gateway Service Discovery Cache Example
  slug: tyk-gateway-service-discovery-cache-example
- key_count: 11
  name: Tyk Gateway Service Discovery Configuration Example
  slug: tyk-gateway-service-discovery-configuration-example
- key_count: 10
  name: Tyk Gateway Service Discovery Example
  slug: tyk-gateway-service-discovery-example
- key_count: 3
  name: Tyk Gateway Session Provider Meta Example
  slug: tyk-gateway-session-provider-meta-example
- key_count: 34
  name: Tyk Gateway Session State Example
  slug: tyk-gateway-session-state-example
- key_count: 8
  name: Tyk Gateway Signature Config Example
  slug: tyk-gateway-signature-config-example
- key_count: 2
  name: Tyk Gateway State Example
  slug: tyk-gateway-state-example
- key_count: 2
  name: Tyk Gateway String Regex Map Example
  slug: tyk-gateway-string-regex-map-example
- key_count: 4
  name: Tyk Gateway Template Data Example
  slug: tyk-gateway-template-data-example
- key_count: 3
  name: Tyk Gateway Template Meta Example
  slug: tyk-gateway-template-meta-example
- key_count: 0
  name: Tyk Gateway Test Example
  slug: tyk-gateway-test-example
- key_count: 3
  name: Tyk Gateway Trace Http Request Example
  slug: tyk-gateway-trace-http-request-example
- key_count: 0
  name: Tyk Gateway Trace Request Example
  slug: tyk-gateway-trace-request-example
- key_count: 3
  name: Tyk Gateway Trace Response Example
  slug: tyk-gateway-trace-response-example
- key_count: 1
  name: Tyk Gateway Track Endpoint Example
  slug: tyk-gateway-track-endpoint-example
- key_count: 3
  name: Tyk Gateway Track Endpoint Meta Example
  slug: tyk-gateway-track-endpoint-meta-example
- key_count: 1
  name: Tyk Gateway Traffic Logs Example
  slug: tyk-gateway-traffic-logs-example
- key_count: 4
  name: Tyk Gateway Transform Body Example
  slug: tyk-gateway-transform-body-example
- key_count: 2
  name: Tyk Gateway Transform Headers Example
  slug: tyk-gateway-transform-headers-example
- key_count: 3
  name: Tyk Gateway Transform Jq Meta Example
  slug: tyk-gateway-transform-jq-meta-example
- key_count: 2
  name: Tyk Gateway Transform Request Method Example
  slug: tyk-gateway-transform-request-method-example
- key_count: 2
  name: Tyk Gateway Udg Global Header Example
  slug: tyk-gateway-udg-global-header-example
- key_count: 1
  name: Tyk Gateway Upstream Example
  slug: tyk-gateway-upstream-example
- key_count: 2
  name: Tyk Gateway Uptime Tests Config Example
  slug: tyk-gateway-uptime-tests-config-example
- key_count: 1
  name: Tyk Gateway Uptime Tests Example
  slug: tyk-gateway-uptime-tests-example
- key_count: 4
  name: Tyk Gateway Url Rewrite Example
  slug: tyk-gateway-url-rewrite-example
- key_count: 6
  name: Tyk Gateway Url Rewrite Meta Example
  slug: tyk-gateway-url-rewrite-meta-example
- key_count: 4
  name: Tyk Gateway Url Rewrite Rule Example
  slug: tyk-gateway-url-rewrite-rule-example
- key_count: 3
  name: Tyk Gateway Url Rewrite Trigger Example
  slug: tyk-gateway-url-rewrite-trigger-example
- key_count: 6
  name: Tyk Gateway Validate Path Meta Example
  slug: tyk-gateway-validate-path-meta-example
- key_count: 2
  name: Tyk Gateway Validate Request Example
  slug: tyk-gateway-validate-request-example
- key_count: 4
  name: Tyk Gateway Validate Request Meta Example
  slug: tyk-gateway-validate-request-meta-example
- key_count: 3
  name: Tyk Gateway Version Data Example
  slug: tyk-gateway-version-data-example
- key_count: 10
  name: Tyk Gateway Version Definition Example
  slug: tyk-gateway-version-definition-example
- key_count: 13
  name: Tyk Gateway Version Info Example
  slug: tyk-gateway-version-info-example
- key_count: 6
  name: Tyk Gateway Version Meta Example
  slug: tyk-gateway-version-meta-example
- key_count: 2
  name: Tyk Gateway Version Metas Example
  slug: tyk-gateway-version-metas-example
- key_count: 2
  name: Tyk Gateway Version To Id Example
  slug: tyk-gateway-version-to-id-example
- key_count: 9
  name: Tyk Gateway Versioning Example
  slug: tyk-gateway-versioning-example
- key_count: 7
  name: Tyk Gateway Virtual Endpoint Example
  slug: tyk-gateway-virtual-endpoint-example
- key_count: 8
  name: Tyk Gateway Virtual Meta Example
  slug: tyk-gateway-virtual-meta-example
- key_count: 0
  name: Tyk Gateway X Tyk Api Gateway Example
  slug: tyk-gateway-x-tyk-api-gateway-example
- key_count: 3
  name: Tyk Mdcb Component Readiness Example
  slug: tyk-mdcb-component-readiness-example
- key_count: 3
  name: Tyk Mdcb Component Readiness Failure Example
  slug: tyk-mdcb-component-readiness-failure-example
- key_count: 3
  name: Tyk Mdcb Component Status Example
  slug: tyk-mdcb-component-status-example
- key_count: 30
  name: Tyk Mdcb Config Status Example
  slug: tyk-mdcb-config-status-example
- key_count: 1
  name: Tyk Mdcb Error Example
  slug: tyk-mdcb-error-example
- key_count: 0
  name: Tyk Mdcb Health Example
  slug: tyk-mdcb-health-example
- key_count: 3
  name: Tyk Mdcb Host Details Example
  slug: tyk-mdcb-host-details-example
- key_count: 2
  name: Tyk Mdcb Liveness Status Example
  slug: tyk-mdcb-liveness-status-example
- key_count: 6
  name: Tyk Mdcb Node Example
  slug: tyk-mdcb-node-example
- key_count: 3
  name: Tyk Mdcb Readiness Failure Example
  slug: tyk-mdcb-readiness-failure-example
- key_count: 3
  name: Tyk Mdcb Readiness Status Example
  slug: tyk-mdcb-readiness-status-example
- key_count: 2
  name: Tyk Mdcb Stats Example
  slug: tyk-mdcb-stats-example
features:
- description: High-performance, open-source API gateway supporting REST, GraphQL, gRPC, TCP, and async APIs with low-latency request proxying.
  name: API Gateway
- description: Configurable rate limiting and throttling policies to protect backend services from traffic spikes and abuse.
  name: Rate Limiting
- description: Multiple authentication methods including API keys, JWT, OAuth 2.0, mutual TLS, OpenID Connect, and basic auth.
  name: Authentication
- description: Real-time API analytics, traffic monitoring, and detailed logging with export to multiple backend stores.
  name: Analytics and Monitoring
- description: Customizable developer portal for API documentation, key management, and developer onboarding.
  name: Developer Portal
- description: Native GraphQL proxy and Universal Data Graph for federating REST and GraphQL APIs into a single graph endpoint.
  name: GraphQL Support
- description: Built-in support for API versioning with URL, header, and query parameter-based version routing.
  name: API Versioning
- description: Centralized access control policies for managing rate limits, quotas, and access rights across multiple APIs.
  name: Policy Management
- description: MDCB enables synchronization of API configurations and keys across geographically distributed gateway clusters.
  name: Multi Data Center
- description: Extensible middleware plugin system supporting Go, Python, JavaScript, Lua, and gRPC-based custom plugins.
  name: Plugin System
- description: Tyk AI Studio provides an AI gateway for managing, governing, and interacting with AI models across your organization.
  name: AI Gateway
finops:
- has_sources: true
  method: generated
  name: Tyk Finops
  primary_unit: ''
  service_category: API Management
  slug: tyk-finops
  template: false
image: /assets/icons/tyk.png
integrations:
- description: Tyk Operator provides native Kubernetes integration for managing API definitions and policies as custom resources.
  name: Kubernetes
- description: Infrastructure-as-code provider for managing Tyk configurations through Terraform.
  name: Terraform
- description: Integration with Keycloak for OAuth 2.0 and OpenID Connect authentication flows.
  name: Keycloak
- description: Support for Auth0 as an identity provider for JWT validation and OAuth 2.0 token management.
  name: Auth0
- description: Export gateway metrics to Prometheus for monitoring and alerting with Grafana dashboards.
  name: Prometheus
- description: Distributed tracing integration with OpenTelemetry for end-to-end request visibility.
  name: OpenTelemetry
- description: Backstage plugin for viewing and managing Tyk API definitions from within the Backstage developer portal.
  name: Backstage
- description: CI/CD integration for automated API deployment and configuration updates through Jenkins pipelines.
  name: Jenkins
- description: Ansible playbooks for automated Tyk gateway and dashboard provisioning and configuration.
  name: Ansible
- description: Official Helm charts for deploying Tyk components on Kubernetes clusters.
  name: Helm Charts
json_schemas:
- name: AccessManagementPayload
  property_count: 2
  slug: tyk-access-management-payload
- name: AggregateAnalyticsData
  property_count: 2
  slug: tyk-aggregate-analytics-data
- name: AllCategoriesResponse
  property_count: 1
  slug: tyk-all-categories-response
- name: ApiDefinitionWrapper
  property_count: 11
  slug: tyk-api-definition-wrapper
- name: ApiDefinitionsResponse
  property_count: 2
  slug: tyk-api-definitions-response
- name: ApiModifyKeySuccess
  property_count: 4
  slug: tyk-api-modify-key-success
- name: ApiResponse
  property_count: 4
  slug: tyk-api-response
- name: ApiStatusMessage
  property_count: 2
  slug: tyk-api-status-message
- name: APIAllCertificateBasics
  property_count: 1
  slug: tyk-apiall-certificate-basics
- name: APIAllCertificates
  property_count: 1
  slug: tyk-apiall-certificates
- name: APICertificateStatusMessage
  property_count: 3
  slug: tyk-apicertificate-status-message
- name: APIDefinition represents the configuration for a single proxied API and it's versions.
  property_count: 69
  slug: tyk-apidefinition
- name: Asset
  property_count: 8
  slug: tyk-asset
- name: AuditLogs
  property_count: 2
  slug: tyk-audit-logs
- name: BatchReplyUnit
  property_count: 4
  slug: tyk-batch-reply-unit
- name: BatchRequestStructure
  property_count: 2
  slug: tyk-batch-request-structure
- name: CategoriesPayload
  property_count: 1
  slug: tyk-categories-payload
- name: CertificateBasics
  property_count: 2
  slug: tyk-certificate-basics
- name: CertificateDependencies
  property_count: 6
  slug: tyk-certificate-dependencies
- name: CertificateDetailedList
  property_count: 2
  slug: tyk-certificate-detailed-list
- name: CertsCertificateMeta
  property_count: 9
  slug: tyk-certs-certificate-meta
- name: ConfigStatus
  property_count: 30
  slug: tyk-config-status
- name: DetailedExampleAPIMetadata
  property_count: 8
  slug: tyk-detailed-example-apimetadata
- name: DryRunRequest
  property_count: 2
  slug: tyk-dry-run-request
- name: ExampleAPIMetadata
  property_count: 3
  slug: tyk-example-apimetadata
- name: FormDataFile
  property_count: 1
  slug: tyk-form-data-file
- name: AccessDefinition
  property_count: 9
  slug: tyk-gateway-access-definition
- name: AccessSpec
  property_count: 2
  slug: tyk-gateway-access-spec
- name: Allowance
  property_count: 2
  slug: tyk-gateway-allowance
- name: AnalyticsPluginConfig
  property_count: 3
  slug: tyk-gateway-analytics-plugin-config
- name: APIAllCertificateBasics
  property_count: 1
  slug: tyk-gateway-api-all-certificate-basics
- name: APIAllCertificates
  property_count: 1
  slug: tyk-gateway-api-all-certificates
- name: ApiAllKeys
  property_count: 1
  slug: tyk-gateway-api-all-keys
- name: APICertificateStatusMessage
  property_count: 3
  slug: tyk-gateway-api-certificate-status-message
- name: APIDefinition
  property_count: 74
  slug: tyk-gateway-api-definition
- name: APILimit
  property_count: 9
  slug: tyk-gateway-api-limit
- name: ApiModifyKeySuccess
  property_count: 4
  slug: tyk-gateway-api-modify-key-success
- name: ApiStatusMessage
  property_count: 2
  slug: tyk-gateway-api-status-message
- name: AuthConfig
  property_count: 9
  slug: tyk-gateway-auth-config
- name: AuthProviderMeta
  property_count: 3
  slug: tyk-gateway-auth-provider-meta
- name: AuthSource
  property_count: 2
  slug: tyk-gateway-auth-source
- name: AuthSources
  property_count: 0
  slug: tyk-gateway-auth-sources
- name: AuthenticationPlugin
  property_count: 4
  slug: tyk-gateway-authentication-plugin
- name: Authentication
  property_count: 3
  slug: tyk-gateway-authentication
- name: BasicAuthData
  property_count: 2
  slug: tyk-gateway-basic-auth-data
- name: BatchReplyUnit
  property_count: 3
  slug: tyk-gateway-batch-reply-unit
- name: BatchRequestStructure
  property_count: 2
  slug: tyk-gateway-batch-request-structure
- name: BooleanQueryParam
  property_count: 0
  slug: tyk-gateway-boolean-query-param
- name: CacheMeta
  property_count: 6
  slug: tyk-gateway-cache-meta
- name: CacheOptions
  property_count: 7
  slug: tyk-gateway-cache-options
- name: CachePlugin
  property_count: 4
  slug: tyk-gateway-cache-plugin
- name: Cache
  property_count: 7
  slug: tyk-gateway-cache
- name: CertificatePinning
  property_count: 1
  slug: tyk-gateway-certificate-pinning
- name: CertsCertificateBasics
  property_count: 8
  slug: tyk-gateway-certs-certificate-basics
- name: CertsCertificateMeta
  property_count: 7
  slug: tyk-gateway-certs-certificate-meta
- name: CheckCommand
  property_count: 2
  slug: tyk-gateway-check-command
- name: CircuitBreakerMeta
  property_count: 7
  slug: tyk-gateway-circuit-breaker-meta
- name: CircuitBreaker
  property_count: 5
  slug: tyk-gateway-circuit-breaker
- name: ClientCertificates
  property_count: 2
  slug: tyk-gateway-client-certificates
- name: ClientToPolicy
  property_count: 2
  slug: tyk-gateway-client-to-policy
- name: ContextVariables
  property_count: 1
  slug: tyk-gateway-context-variables
- name: CORSConfig
  property_count: 9
  slug: tyk-gateway-cors-config
- name: CORS
  property_count: 9
  slug: tyk-gateway-cors
- name: CustomPluginAuthentication
  property_count: 1
  slug: tyk-gateway-custom-plugin-authentication
- name: CustomPlugin
  property_count: 5
  slug: tyk-gateway-custom-plugin
- name: CustomPlugins
  property_count: 0
  slug: tyk-gateway-custom-plugins
- name: DatasourceMappingConfiguration
  property_count: 2
  slug: tyk-gateway-datasource-mapping-configuration
- name: DatasourceSourceConfig
  property_count: 2
  slug: tyk-gateway-datasource-source-config
- name: DatasourceTypeFieldConfiguration
  property_count: 2
  slug: tyk-gateway-datasource-type-field-configuration
- name: DetailedActivityLogs
  property_count: 1
  slug: tyk-gateway-detailed-activity-logs
- name: DetailedTracing
  property_count: 1
  slug: tyk-gateway-detailed-tracing
- name: Domain
  property_count: 3
  slug: tyk-gateway-domain
- name: DomainToCertificate
  property_count: 2
  slug: tyk-gateway-domain-to-certificate
- name: EndPointMeta
  property_count: 5
  slug: tyk-gateway-end-point-meta
- name: EndpointMethodMeta
  property_count: 4
  slug: tyk-gateway-endpoint-method-meta
- name: EndpointMethod
  property_count: 1
  slug: tyk-gateway-endpoint-method
- name: EndpointMethods
  property_count: 0
  slug: tyk-gateway-endpoint-methods
- name: EndpointPostPlugin
  property_count: 4
  slug: tyk-gateway-endpoint-post-plugin
- name: EndpointPostPlugins
  property_count: 0
  slug: tyk-gateway-endpoint-post-plugins
- name: Endpoint
  property_count: 1
  slug: tyk-gateway-endpoint
- name: Endpoints
  property_count: 0
  slug: tyk-gateway-endpoints
- name: EnforceTimeout
  property_count: 2
  slug: tyk-gateway-enforce-timeout
- name: EventHandlerMetaConfig
  property_count: 1
  slug: tyk-gateway-event-handler-meta-config
- name: EventHandler
  property_count: 5
  slug: tyk-gateway-event-handler
- name: EventHandlerTriggerConfig
  property_count: 2
  slug: tyk-gateway-event-handler-trigger-config
- name: EventHandlers
  property_count: 0
  slug: tyk-gateway-event-handlers
- name: ExtendedPathsSet
  property_count: 26
  slug: tyk-gateway-extended-paths-set
- name: ExternalOAuth
  property_count: 2
  slug: tyk-gateway-external-o-auth
- name: FieldAccessDefinition
  property_count: 2
  slug: tyk-gateway-field-access-definition
- name: FieldLimits
  property_count: 1
  slug: tyk-gateway-field-limits
- name: FromOASExamples
  property_count: 4
  slug: tyk-gateway-from-oas-examples
- name: GatewayTags
  property_count: 2
  slug: tyk-gateway-gateway-tags
- name: GlobalRateLimit
  property_count: 3
  slug: tyk-gateway-global-rate-limit
- name: Global
  property_count: 0
  slug: tyk-gateway-global
- name: GoPluginMeta
  property_count: 5
  slug: tyk-gateway-go-plugin-meta
- name: GraphAccessDefinition
  property_count: 0
  slug: tyk-gateway-graph-access-definition
- name: GraphQLConfig
  property_count: 6
  slug: tyk-gateway-graph-ql-config
- name: GraphQLEngineConfig
  property_count: 3
  slug: tyk-gateway-graph-ql-engine-config
- name: GraphQLEngineDataSource
  property_count: 5
  slug: tyk-gateway-graph-ql-engine-data-source
- name: GraphQLFieldConfig
  property_count: 4
  slug: tyk-gateway-graph-ql-field-config
- name: GraphQLIntrospectionConfig
  property_count: 1
  slug: tyk-gateway-graph-ql-introspection-config
- name: GraphQLPlayground
  property_count: 2
  slug: tyk-gateway-graph-ql-playground
- name: GraphQLProxyConfig
  property_count: 4
  slug: tyk-gateway-graph-ql-proxy-config
- name: GraphQLProxyFeaturesConfig
  property_count: 1
  slug: tyk-gateway-graph-ql-proxy-features-config
- name: GraphQLResponseExtensions
  property_count: 1
  slug: tyk-gateway-graph-ql-response-extensions
- name: GraphQLSubgraphConfig
  property_count: 1
  slug: tyk-gateway-graph-ql-subgraph-config
- name: GraphQLSubgraphEntity
  property_count: 6
  slug: tyk-gateway-graph-ql-subgraph-entity
- name: GraphQLSupergraphConfig
  property_count: 5
  slug: tyk-gateway-graph-ql-supergraph-config
- name: GraphQLTypeFields
  property_count: 2
  slug: tyk-gateway-graph-ql-type-fields
- name: GraphqlType
  property_count: 2
  slug: tyk-gateway-graphql-type
- name: HardTimeoutMeta
  property_count: 4
  slug: tyk-gateway-hard-timeout-meta
- name: HeaderInjectionMeta
  property_count: 6
  slug: tyk-gateway-header-injection-meta
- name: Header
  property_count: 2
  slug: tyk-gateway-header
- name: Headers
  property_count: 0
  slug: tyk-gateway-headers
- name: HealthCheckItem
  property_count: 5
  slug: tyk-gateway-health-check-item
- name: HealthCheckResponse
  property_count: 5
  slug: tyk-gateway-health-check-response
- name: HMAC
  property_count: 3
  slug: tyk-gateway-hmac
- name: HostCheckObject
  property_count: 8
  slug: tyk-gateway-host-check-object
- name: HttpHeader
  property_count: 0
  slug: tyk-gateway-http-header
- name: IDExtractorConfig
  property_count: 5
  slug: tyk-gateway-id-extractor-config
- name: IDExtractor
  property_count: 3
  slug: tyk-gateway-id-extractor
- name: Info
  property_count: 5
  slug: tyk-gateway-info
- name: InternalMeta
  property_count: 3
  slug: tyk-gateway-internal-meta
- name: Internal
  property_count: 1
  slug: tyk-gateway-internal
- name: IntrospectionCache
  property_count: 2
  slug: tyk-gateway-introspection-cache
- name: Introspection
  property_count: 5
  slug: tyk-gateway-introspection
- name: JWTData
  property_count: 1
  slug: tyk-gateway-jwt-data
- name: JWTValidation
  property_count: 7
  slug: tyk-gateway-jwt-validation
- name: ListenPath
  property_count: 2
  slug: tyk-gateway-listen-path
- name: MethodTransformMeta
  property_count: 4
  slug: tyk-gateway-method-transform-meta
- name: MiddlewareDefinition
  property_count: 5
  slug: tyk-gateway-middleware-definition
- name: MiddlewareIdExtractor
  property_count: 4
  slug: tyk-gateway-middleware-id-extractor
- name: Middleware
  property_count: 0
  slug: tyk-gateway-middleware
- name: MiddlewareSection
  property_count: 5
  slug: tyk-gateway-middleware-section
- name: MockResponseMeta
  property_count: 7
  slug: tyk-gateway-mock-response-meta
- name: MockResponse
  property_count: 3
  slug: tyk-gateway-mock-response
- name: Monitor
  property_count: 1
  slug: tyk-gateway-monitor
- name: MutualTLS
  property_count: 2
  slug: tyk-gateway-mutual-tls
- name: NewClientRequest
  property_count: 7
  slug: tyk-gateway-new-client-request
- name: NotificationsManager
  property_count: 2
  slug: tyk-gateway-notifications-manager
- name: OAuthClientToken
  property_count: 2
  slug: tyk-gateway-o-auth-client-token
- name: OASSchemaResponse
  property_count: 3
  slug: tyk-gateway-oas-schema-response
- name: OIDProviderConfig
  property_count: 2
  slug: tyk-gateway-oid-provider-config
- name: OIDC
  property_count: 3
  slug: tyk-gateway-oidc
- name: OpenIDOptions
  property_count: 2
  slug: tyk-gateway-open-id-options
- name: Operation
  property_count: 0
  slug: tyk-gateway-operation
- name: Operations
  property_count: 0
  slug: tyk-gateway-operations
- name: PaginatedOAuthClientTokens
  property_count: 1
  slug: tyk-gateway-paginated-o-auth-client-tokens
- name: PaginationStatus
  property_count: 3
  slug: tyk-gateway-pagination-status
- name: PersistGraphQLMeta
  property_count: 4
  slug: tyk-gateway-persist-graph-ql-meta
- name: PinnedPublicKey
  property_count: 2
  slug: tyk-gateway-pinned-public-key
- name: PinnedPublicKeys
  property_count: 0
  slug: tyk-gateway-pinned-public-keys
- name: PkixName
  property_count: 0
  slug: tyk-gateway-pkix-name
- name: PluginBundle
  property_count: 2
  slug: tyk-gateway-plugin-bundle
- name: PluginConfigData
  property_count: 2
  slug: tyk-gateway-plugin-config-data
- name: PluginConfig
  property_count: 1
  slug: tyk-gateway-plugin-config
- name: PolicyPartitions
  property_count: 5
  slug: tyk-gateway-policy-partitions
- name: Policy
  property_count: 21
  slug: tyk-gateway-policy
- name: PolicyUpdateObj
  property_count: 2
  slug: tyk-gateway-policy-update-obj
- name: PostAuthenticationPlugin
  property_count: 0
  slug: tyk-gateway-post-authentication-plugin
- name: PostPlugin
  property_count: 0
  slug: tyk-gateway-post-plugin
- name: PrePlugin
  property_count: 0
  slug: tyk-gateway-pre-plugin
- name: Provider
  property_count: 0
  slug: tyk-gateway-provider
- name: ProviderType2
  property_count: 2
  slug: tyk-gateway-provider-type2
- name: ProxyConfig
  property_count: 9
  slug: tyk-gateway-proxy-config
- name: RateLimitEndpoint
  property_count: 3
  slug: tyk-gateway-rate-limit-endpoint
- name: RateLimitMeta
  property_count: 5
  slug: tyk-gateway-rate-limit-meta
- name: RateLimit
  property_count: 3
  slug: tyk-gateway-rate-limit
- name: RateLimitSmoothing
  property_count: 5
  slug: tyk-gateway-rate-limit-smoothing
- name: RateLimitType2
  property_count: 2
  slug: tyk-gateway-rate-limit-type2
- name: RequestDefinition
  property_count: 4
  slug: tyk-gateway-request-definition
- name: RequestHeadersRewriteConfig
  property_count: 2
  slug: tyk-gateway-request-headers-rewrite-config
- name: RequestSigningMeta
  property_count: 7
  slug: tyk-gateway-request-signing-meta
- name: RequestSizeLimit
  property_count: 2
  slug: tyk-gateway-request-size-limit
- name: RequestSizeMeta
  property_count: 4
  slug: tyk-gateway-request-size-meta
- name: ResponsePlugin
  property_count: 0
  slug: tyk-gateway-response-plugin
- name: ResponseProcessor
  property_count: 2
  slug: tyk-gateway-response-processor
- name: RoutingTriggerOptions
  property_count: 5
  slug: tyk-gateway-routing-trigger-options
- name: RoutingTrigger
  property_count: 2
  slug: tyk-gateway-routing-trigger
- name: ScopeClaim
  property_count: 2
  slug: tyk-gateway-scope-claim
- name: ScopeToPolicy
  property_count: 2
  slug: tyk-gateway-scope-to-policy
- name: Scopes
  property_count: 0
  slug: tyk-gateway-scopes
- name: ScopesType2
  property_count: 2
  slug: tyk-gateway-scopes-type2
- name: SecuritySchemes
  property_count: 0
  slug: tyk-gateway-security-schemes
- name: Server
  property_count: 0
  slug: tyk-gateway-server
- name: ServiceDiscoveryCache
  property_count: 2
  slug: tyk-gateway-service-discovery-cache
- name: ServiceDiscoveryConfiguration
  property_count: 11
  slug: tyk-gateway-service-discovery-configuration
- name: ServiceDiscovery
  property_count: 10
  slug: tyk-gateway-service-discovery
- name: SessionProviderMeta
  property_count: 3
  slug: tyk-gateway-session-provider-meta
- name: SessionState
  property_count: 34
  slug: tyk-gateway-session-state
- name: SignatureConfig
  property_count: 8
  slug: tyk-gateway-signature-config
- name: State
  property_count: 2
  slug: tyk-gateway-state
- name: StringRegexMap
  property_count: 2
  slug: tyk-gateway-string-regex-map
- name: TemplateData
  property_count: 4
  slug: tyk-gateway-template-data
- name: TemplateMeta
  property_count: 3
  slug: tyk-gateway-template-meta
- name: Test
  property_count: 0
  slug: tyk-gateway-test
- name: TraceHttpRequest
  property_count: 3
  slug: tyk-gateway-trace-http-request
- name: TraceRequest
  property_count: 0
  slug: tyk-gateway-trace-request
- name: TraceResponse
  property_count: 3
  slug: tyk-gateway-trace-response
- name: TrackEndpointMeta
  property_count: 3
  slug: tyk-gateway-track-endpoint-meta
- name: TrackEndpoint
  property_count: 1
  slug: tyk-gateway-track-endpoint
- name: TrafficLogs
  property_count: 1
  slug: tyk-gateway-traffic-logs
- name: TransformBody
  property_count: 4
  slug: tyk-gateway-transform-body
- name: TransformHeaders
  property_count: 2
  slug: tyk-gateway-transform-headers
- name: TransformJQMeta
  property_count: 3
  slug: tyk-gateway-transform-jq-meta
- name: TransformRequestMethod
  property_count: 2
  slug: tyk-gateway-transform-request-method
- name: UDGGlobalHeader
  property_count: 2
  slug: tyk-gateway-udg-global-header
- name: Upstream
  property_count: 1
  slug: tyk-gateway-upstream
- name: UptimeTestsConfig
  property_count: 2
  slug: tyk-gateway-uptime-tests-config
- name: UptimeTests
  property_count: 1
  slug: tyk-gateway-uptime-tests
- name: URLRewriteMeta
  property_count: 6
  slug: tyk-gateway-url-rewrite-meta
- name: URLRewriteRule
  property_count: 4
  slug: tyk-gateway-url-rewrite-rule
- name: URLRewrite
  property_count: 4
  slug: tyk-gateway-url-rewrite
- name: URLRewriteTrigger
  property_count: 3
  slug: tyk-gateway-url-rewrite-trigger
- name: ValidatePathMeta
  property_count: 6
  slug: tyk-gateway-validate-path-meta
- name: ValidateRequestMeta
  property_count: 4
  slug: tyk-gateway-validate-request-meta
- name: ValidateRequest
  property_count: 2
  slug: tyk-gateway-validate-request
- name: VersionData
  property_count: 3
  slug: tyk-gateway-version-data
- name: VersionDefinition
  property_count: 10
  slug: tyk-gateway-version-definition
- name: VersionInfo
  property_count: 13
  slug: tyk-gateway-version-info
- name: VersionMeta
  property_count: 6
  slug: tyk-gateway-version-meta
- name: VersionMetas
  property_count: 2
  slug: tyk-gateway-version-metas
- name: VersionToID
  property_count: 2
  slug: tyk-gateway-version-to-id
- name: Versioning
  property_count: 9
  slug: tyk-gateway-versioning
- name: VirtualEndpoint
  property_count: 7
  slug: tyk-gateway-virtual-endpoint
- name: VirtualMeta
  property_count: 8
  slug: tyk-gateway-virtual-meta
- name: XTykAPIGateway
  property_count: 0
  slug: tyk-gateway-x-tyk-api-gateway
- name: HealthCheckResponse
  property_count: 5
  slug: tyk-health-check-response
- name: JSONRawMessage
  property_count: 0
  slug: tyk-jsonraw-message
- name: LivenessStatus
  property_count: 2
  slug: tyk-liveness-status
- name: ComponentReadinessFailure
  property_count: 3
  slug: tyk-mdcb-component-readiness-failure
- name: ComponentReadiness
  property_count: 3
  slug: tyk-mdcb-component-readiness
- name: ComponentStatus
  property_count: 3
  slug: tyk-mdcb-component-status
- name: ConfigStatus
  property_count: 30
  slug: tyk-mdcb-config-status
- name: Error
  property_count: 1
  slug: tyk-mdcb-error
- name: Health
  property_count: 0
  slug: tyk-mdcb-health
- name: HostDetails
  property_count: 3
  slug: tyk-mdcb-host-details
- name: LivenessStatus
  property_count: 2
  slug: tyk-mdcb-liveness-status
- name: Node
  property_count: 6
  slug: tyk-mdcb-node
- name: ReadinessFailure
  property_count: 3
  slug: tyk-mdcb-readiness-failure
- name: ReadinessStatus
  property_count: 3
  slug: tyk-mdcb-readiness-status
- name: Stats
  property_count: 2
  slug: tyk-mdcb-stats
- name: NewAdditionalPermissions
  property_count: 1
  slug: tyk-new-additional-permissions
- name: NewClientRequest_2
  property_count: 7
  slug: tyk-new-client-request-2
- name: NewClientRequest
  property_count: 9
  slug: tyk-new-client-request
- name: NewOPARules
  property_count: 1
  slug: tyk-new-oparules
- name: Node
  property_count: 9
  slug: tyk-node
- name: OASSchemaResponse_2
  property_count: 3
  slug: tyk-oasschema-response-2
- name: OASSchemaResponse
  property_count: 3
  slug: tyk-oasschema-response
- name: OAuthApps
  property_count: 2
  slug: tyk-oauth-apps
- name: OAuthClient
  property_count: 8
  slug: tyk-oauth-client
- name: OrganisationDocument
  property_count: 15
  slug: tyk-organisation-document
- name: PaginatedOAuthClientTokens
  property_count: 2
  slug: tyk-paginated-oauth-client-tokens
- name: ReadinessStatus
  property_count: 3
  slug: tyk-readiness-status
- name: SSOAccessData
  property_count: 7
  slug: tyk-ssoaccess-data
- name: SystemStatsResp
  property_count: 3
  slug: tyk-system-stats-resp
- name: TraceRequest
  property_count: 2
  slug: tyk-trace-request
- name: TraceResponse
  property_count: 3
  slug: tyk-trace-response
- name: UserGroup
  property_count: 7
  slug: tyk-user-group
- name: UserGroups
  property_count: 2
  slug: tyk-user-groups
- name: UserPassword
  property_count: 3
  slug: tyk-user-password
- name: UserPermissionObject
  property_count: 0
  slug: tyk-user-permission-object
- name: User
  property_count: 14
  slug: tyk-user
- name: UserSearchPayload
  property_count: 1
  slug: tyk-user-search-payload
- name: Users
  property_count: 2
  slug: tyk-users
- name: VersionMetas
  property_count: 2
  slug: tyk-version-metas
- name: WebHookHandlerConf
  property_count: 10
  slug: tyk-web-hook-handler-conf
- name: WebHooks
  property_count: 2
  slug: tyk-web-hooks
- name: XTykApiGateway
  property_count: 1
  slug: tyk-xtyk-api-gateway
- name: XTykAPIGateway
  property_count: 4
  slug: tyk-xtyk-apigateway
- name: XTykStreaming
  property_count: 1
  slug: tyk-xtyk-streaming
json_structures:
- name: Tyk Gateway Access Definition Structure
  property_count: 9
  slug: tyk-gateway-access-definition-structure
- name: Tyk Gateway Access Spec Structure
  property_count: 2
  slug: tyk-gateway-access-spec-structure
- name: Tyk Gateway Allowance Structure
  property_count: 2
  slug: tyk-gateway-allowance-structure
- name: Tyk Gateway Analytics Plugin Config Structure
  property_count: 3
  slug: tyk-gateway-analytics-plugin-config-structure
- name: Tyk Gateway Api All Certificate Basics Structure
  property_count: 1
  slug: tyk-gateway-api-all-certificate-basics-structure
- name: Tyk Gateway Api All Certificates Structure
  property_count: 1
  slug: tyk-gateway-api-all-certificates-structure
- name: Tyk Gateway Api All Keys Structure
  property_count: 1
  slug: tyk-gateway-api-all-keys-structure
- name: Tyk Gateway Api Certificate Status Message Structure
  property_count: 3
  slug: tyk-gateway-api-certificate-status-message-structure
- name: Tyk Gateway Api Definition Structure
  property_count: 74
  slug: tyk-gateway-api-definition-structure
- name: Tyk Gateway Api Limit Structure
  property_count: 9
  slug: tyk-gateway-api-limit-structure
- name: Tyk Gateway Api Modify Key Success Structure
  property_count: 4
  slug: tyk-gateway-api-modify-key-success-structure
- name: Tyk Gateway Api Status Message Structure
  property_count: 2
  slug: tyk-gateway-api-status-message-structure
- name: Tyk Gateway Auth Config Structure
  property_count: 9
  slug: tyk-gateway-auth-config-structure
- name: Tyk Gateway Auth Provider Meta Structure
  property_count: 3
  slug: tyk-gateway-auth-provider-meta-structure
- name: Tyk Gateway Auth Source Structure
  property_count: 2
  slug: tyk-gateway-auth-source-structure
- name: Tyk Gateway Auth Sources Structure
  property_count: 0
  slug: tyk-gateway-auth-sources-structure
- name: Tyk Gateway Authentication Plugin Structure
  property_count: 4
  slug: tyk-gateway-authentication-plugin-structure
- name: Tyk Gateway Authentication Structure
  property_count: 3
  slug: tyk-gateway-authentication-structure
- name: Tyk Gateway Basic Auth Data Structure
  property_count: 2
  slug: tyk-gateway-basic-auth-data-structure
- name: Tyk Gateway Batch Reply Unit Structure
  property_count: 3
  slug: tyk-gateway-batch-reply-unit-structure
- name: Tyk Gateway Batch Request Structure Structure
  property_count: 2
  slug: tyk-gateway-batch-request-structure-structure
- name: Tyk Gateway Boolean Query Param Structure
  property_count: 0
  slug: tyk-gateway-boolean-query-param-structure
- name: Tyk Gateway Cache Meta Structure
  property_count: 6
  slug: tyk-gateway-cache-meta-structure
- name: Tyk Gateway Cache Options Structure
  property_count: 7
  slug: tyk-gateway-cache-options-structure
- name: Tyk Gateway Cache Plugin Structure
  property_count: 4
  slug: tyk-gateway-cache-plugin-structure
- name: Tyk Gateway Cache Structure
  property_count: 7
  slug: tyk-gateway-cache-structure
- name: Tyk Gateway Certificate Pinning Structure
  property_count: 1
  slug: tyk-gateway-certificate-pinning-structure
- name: Tyk Gateway Certs Certificate Basics Structure
  property_count: 8
  slug: tyk-gateway-certs-certificate-basics-structure
- name: Tyk Gateway Certs Certificate Meta Structure
  property_count: 7
  slug: tyk-gateway-certs-certificate-meta-structure
- name: Tyk Gateway Check Command Structure
  property_count: 2
  slug: tyk-gateway-check-command-structure
- name: Tyk Gateway Circuit Breaker Meta Structure
  property_count: 7
  slug: tyk-gateway-circuit-breaker-meta-structure
- name: Tyk Gateway Circuit Breaker Structure
  property_count: 5
  slug: tyk-gateway-circuit-breaker-structure
- name: Tyk Gateway Client Certificates Structure
  property_count: 2
  slug: tyk-gateway-client-certificates-structure
- name: Tyk Gateway Client To Policy Structure
  property_count: 2
  slug: tyk-gateway-client-to-policy-structure
- name: Tyk Gateway Context Variables Structure
  property_count: 1
  slug: tyk-gateway-context-variables-structure
- name: Tyk Gateway Cors Config Structure
  property_count: 9
  slug: tyk-gateway-cors-config-structure
- name: Tyk Gateway Cors Structure
  property_count: 9
  slug: tyk-gateway-cors-structure
- name: Tyk Gateway Custom Plugin Authentication Structure
  property_count: 1
  slug: tyk-gateway-custom-plugin-authentication-structure
- name: Tyk Gateway Custom Plugin Structure
  property_count: 5
  slug: tyk-gateway-custom-plugin-structure
- name: Tyk Gateway Custom Plugins Structure
  property_count: 0
  slug: tyk-gateway-custom-plugins-structure
- name: Tyk Gateway Datasource Mapping Configuration Structure
  property_count: 2
  slug: tyk-gateway-datasource-mapping-configuration-structure
- name: Tyk Gateway Datasource Source Config Structure
  property_count: 2
  slug: tyk-gateway-datasource-source-config-structure
- name: Tyk Gateway Datasource Type Field Configuration Structure
  property_count: 2
  slug: tyk-gateway-datasource-type-field-configuration-structure
- name: Tyk Gateway Detailed Activity Logs Structure
  property_count: 1
  slug: tyk-gateway-detailed-activity-logs-structure
- name: Tyk Gateway Detailed Tracing Structure
  property_count: 1
  slug: tyk-gateway-detailed-tracing-structure
- name: Tyk Gateway Domain Structure
  property_count: 3
  slug: tyk-gateway-domain-structure
- name: Tyk Gateway Domain To Certificate Structure
  property_count: 2
  slug: tyk-gateway-domain-to-certificate-structure
- name: Tyk Gateway End Point Meta Structure
  property_count: 5
  slug: tyk-gateway-end-point-meta-structure
- name: Tyk Gateway Endpoint Method Meta Structure
  property_count: 4
  slug: tyk-gateway-endpoint-method-meta-structure
- name: Tyk Gateway Endpoint Method Structure
  property_count: 1
  slug: tyk-gateway-endpoint-method-structure
- name: Tyk Gateway Endpoint Methods Structure
  property_count: 0
  slug: tyk-gateway-endpoint-methods-structure
- name: Tyk Gateway Endpoint Post Plugin Structure
  property_count: 4
  slug: tyk-gateway-endpoint-post-plugin-structure
- name: Tyk Gateway Endpoint Post Plugins Structure
  property_count: 0
  slug: tyk-gateway-endpoint-post-plugins-structure
- name: Tyk Gateway Endpoint Structure
  property_count: 1
  slug: tyk-gateway-endpoint-structure
- name: Tyk Gateway Endpoints Structure
  property_count: 0
  slug: tyk-gateway-endpoints-structure
- name: Tyk Gateway Enforce Timeout Structure
  property_count: 2
  slug: tyk-gateway-enforce-timeout-structure
- name: Tyk Gateway Event Handler Meta Config Structure
  property_count: 1
  slug: tyk-gateway-event-handler-meta-config-structure
- name: Tyk Gateway Event Handler Structure
  property_count: 5
  slug: tyk-gateway-event-handler-structure
- name: Tyk Gateway Event Handler Trigger Config Structure
  property_count: 2
  slug: tyk-gateway-event-handler-trigger-config-structure
- name: Tyk Gateway Event Handlers Structure
  property_count: 0
  slug: tyk-gateway-event-handlers-structure
- name: Tyk Gateway Extended Paths Set Structure
  property_count: 26
  slug: tyk-gateway-extended-paths-set-structure
- name: Tyk Gateway External O Auth Structure
  property_count: 2
  slug: tyk-gateway-external-o-auth-structure
- name: Tyk Gateway Field Access Definition Structure
  property_count: 2
  slug: tyk-gateway-field-access-definition-structure
- name: Tyk Gateway Field Limits Structure
  property_count: 1
  slug: tyk-gateway-field-limits-structure
- name: Tyk Gateway From Oas Examples Structure
  property_count: 4
  slug: tyk-gateway-from-oas-examples-structure
- name: Tyk Gateway Gateway Tags Structure
  property_count: 2
  slug: tyk-gateway-gateway-tags-structure
- name: Tyk Gateway Global Rate Limit Structure
  property_count: 3
  slug: tyk-gateway-global-rate-limit-structure
- name: Tyk Gateway Global Structure
  property_count: 0
  slug: tyk-gateway-global-structure
- name: Tyk Gateway Go Plugin Meta Structure
  property_count: 5
  slug: tyk-gateway-go-plugin-meta-structure
- name: Tyk Gateway Graph Access Definition Structure
  property_count: 0
  slug: tyk-gateway-graph-access-definition-structure
- name: Tyk Gateway Graph Ql Config Structure
  property_count: 6
  slug: tyk-gateway-graph-ql-config-structure
- name: Tyk Gateway Graph Ql Engine Config Structure
  property_count: 3
  slug: tyk-gateway-graph-ql-engine-config-structure
- name: Tyk Gateway Graph Ql Engine Data Source Structure
  property_count: 5
  slug: tyk-gateway-graph-ql-engine-data-source-structure
- name: Tyk Gateway Graph Ql Field Config Structure
  property_count: 4
  slug: tyk-gateway-graph-ql-field-config-structure
- name: Tyk Gateway Graph Ql Introspection Config Structure
  property_count: 1
  slug: tyk-gateway-graph-ql-introspection-config-structure
- name: Tyk Gateway Graph Ql Playground Structure
  property_count: 2
  slug: tyk-gateway-graph-ql-playground-structure
- name: Tyk Gateway Graph Ql Proxy Config Structure
  property_count: 4
  slug: tyk-gateway-graph-ql-proxy-config-structure
- name: Tyk Gateway Graph Ql Proxy Features Config Structure
  property_count: 1
  slug: tyk-gateway-graph-ql-proxy-features-config-structure
- name: Tyk Gateway Graph Ql Response Extensions Structure
  property_count: 1
  slug: tyk-gateway-graph-ql-response-extensions-structure
- name: Tyk Gateway Graph Ql Subgraph Config Structure
  property_count: 1
  slug: tyk-gateway-graph-ql-subgraph-config-structure
- name: Tyk Gateway Graph Ql Subgraph Entity Structure
  property_count: 6
  slug: tyk-gateway-graph-ql-subgraph-entity-structure
- name: Tyk Gateway Graph Ql Supergraph Config Structure
  property_count: 5
  slug: tyk-gateway-graph-ql-supergraph-config-structure
- name: Tyk Gateway Graph Ql Type Fields Structure
  property_count: 2
  slug: tyk-gateway-graph-ql-type-fields-structure
- name: Tyk Gateway Graphql Type Structure
  property_count: 2
  slug: tyk-gateway-graphql-type-structure
- name: Tyk Gateway Hard Timeout Meta Structure
  property_count: 4
  slug: tyk-gateway-hard-timeout-meta-structure
- name: Tyk Gateway Header Injection Meta Structure
  property_count: 6
  slug: tyk-gateway-header-injection-meta-structure
- name: Tyk Gateway Header Structure
  property_count: 2
  slug: tyk-gateway-header-structure
- name: Tyk Gateway Headers Structure
  property_count: 0
  slug: tyk-gateway-headers-structure
- name: Tyk Gateway Health Check Item Structure
  property_count: 5
  slug: tyk-gateway-health-check-item-structure
- name: Tyk Gateway Health Check Response Structure
  property_count: 5
  slug: tyk-gateway-health-check-response-structure
- name: Tyk Gateway Hmac Structure
  property_count: 3
  slug: tyk-gateway-hmac-structure
- name: Tyk Gateway Host Check Object Structure
  property_count: 8
  slug: tyk-gateway-host-check-object-structure
- name: Tyk Gateway Http Header Structure
  property_count: 0
  slug: tyk-gateway-http-header-structure
- name: Tyk Gateway Id Extractor Config Structure
  property_count: 5
  slug: tyk-gateway-id-extractor-config-structure
- name: Tyk Gateway Id Extractor Structure
  property_count: 3
  slug: tyk-gateway-id-extractor-structure
- name: Tyk Gateway Info Structure
  property_count: 5
  slug: tyk-gateway-info-structure
- name: Tyk Gateway Internal Meta Structure
  property_count: 3
  slug: tyk-gateway-internal-meta-structure
- name: Tyk Gateway Internal Structure
  property_count: 1
  slug: tyk-gateway-internal-structure
- name: Tyk Gateway Introspection Cache Structure
  property_count: 2
  slug: tyk-gateway-introspection-cache-structure
- name: Tyk Gateway Introspection Structure
  property_count: 5
  slug: tyk-gateway-introspection-structure
- name: Tyk Gateway Jwt Data Structure
  property_count: 1
  slug: tyk-gateway-jwt-data-structure
- name: Tyk Gateway Jwt Validation Structure
  property_count: 7
  slug: tyk-gateway-jwt-validation-structure
- name: Tyk Gateway Listen Path Structure
  property_count: 2
  slug: tyk-gateway-listen-path-structure
- name: Tyk Gateway Method Transform Meta Structure
  property_count: 4
  slug: tyk-gateway-method-transform-meta-structure
- name: Tyk Gateway Middleware Definition Structure
  property_count: 5
  slug: tyk-gateway-middleware-definition-structure
- name: Tyk Gateway Middleware Id Extractor Structure
  property_count: 4
  slug: tyk-gateway-middleware-id-extractor-structure
- name: Tyk Gateway Middleware Section Structure
  property_count: 5
  slug: tyk-gateway-middleware-section-structure
- name: Tyk Gateway Middleware Structure
  property_count: 0
  slug: tyk-gateway-middleware-structure
- name: Tyk Gateway Mock Response Meta Structure
  property_count: 7
  slug: tyk-gateway-mock-response-meta-structure
- name: Tyk Gateway Mock Response Structure
  property_count: 3
  slug: tyk-gateway-mock-response-structure
- name: Tyk Gateway Monitor Structure
  property_count: 1
  slug: tyk-gateway-monitor-structure
- name: Tyk Gateway Mutual Tls Structure
  property_count: 2
  slug: tyk-gateway-mutual-tls-structure
- name: Tyk Gateway New Client Request Structure
  property_count: 7
  slug: tyk-gateway-new-client-request-structure
- name: Tyk Gateway Notifications Manager Structure
  property_count: 2
  slug: tyk-gateway-notifications-manager-structure
- name: Tyk Gateway O Auth Client Token Structure
  property_count: 2
  slug: tyk-gateway-o-auth-client-token-structure
- name: Tyk Gateway Oas Schema Response Structure
  property_count: 3
  slug: tyk-gateway-oas-schema-response-structure
- name: Tyk Gateway Oid Provider Config Structure
  property_count: 2
  slug: tyk-gateway-oid-provider-config-structure
- name: Tyk Gateway Oidc Structure
  property_count: 3
  slug: tyk-gateway-oidc-structure
- name: Tyk Gateway Open Id Options Structure
  property_count: 2
  slug: tyk-gateway-open-id-options-structure
- name: Tyk Gateway Operation Structure
  property_count: 0
  slug: tyk-gateway-operation-structure
- name: Tyk Gateway Operations Structure
  property_count: 0
  slug: tyk-gateway-operations-structure
- name: Tyk Gateway Paginated O Auth Client Tokens Structure
  property_count: 1
  slug: tyk-gateway-paginated-o-auth-client-tokens-structure
- name: Tyk Gateway Pagination Status Structure
  property_count: 3
  slug: tyk-gateway-pagination-status-structure
- name: Tyk Gateway Persist Graph Ql Meta Structure
  property_count: 4
  slug: tyk-gateway-persist-graph-ql-meta-structure
- name: Tyk Gateway Pinned Public Key Structure
  property_count: 2
  slug: tyk-gateway-pinned-public-key-structure
- name: Tyk Gateway Pinned Public Keys Structure
  property_count: 0
  slug: tyk-gateway-pinned-public-keys-structure
- name: Tyk Gateway Pkix Name Structure
  property_count: 0
  slug: tyk-gateway-pkix-name-structure
- name: Tyk Gateway Plugin Bundle Structure
  property_count: 2
  slug: tyk-gateway-plugin-bundle-structure
- name: Tyk Gateway Plugin Config Data Structure
  property_count: 2
  slug: tyk-gateway-plugin-config-data-structure
- name: Tyk Gateway Plugin Config Structure
  property_count: 1
  slug: tyk-gateway-plugin-config-structure
- name: Tyk Gateway Policy Partitions Structure
  property_count: 5
  slug: tyk-gateway-policy-partitions-structure
- name: Tyk Gateway Policy Structure
  property_count: 21
  slug: tyk-gateway-policy-structure
- name: Tyk Gateway Policy Update Obj Structure
  property_count: 2
  slug: tyk-gateway-policy-update-obj-structure
- name: Tyk Gateway Post Authentication Plugin Structure
  property_count: 0
  slug: tyk-gateway-post-authentication-plugin-structure
- name: Tyk Gateway Post Plugin Structure
  property_count: 0
  slug: tyk-gateway-post-plugin-structure
- name: Tyk Gateway Pre Plugin Structure
  property_count: 0
  slug: tyk-gateway-pre-plugin-structure
- name: Tyk Gateway Provider Structure
  property_count: 0
  slug: tyk-gateway-provider-structure
- name: Tyk Gateway Provider Type2 Structure
  property_count: 2
  slug: tyk-gateway-provider-type2-structure
- name: Tyk Gateway Proxy Config Structure
  property_count: 9
  slug: tyk-gateway-proxy-config-structure
- name: Tyk Gateway Rate Limit Endpoint Structure
  property_count: 3
  slug: tyk-gateway-rate-limit-endpoint-structure
- name: Tyk Gateway Rate Limit Meta Structure
  property_count: 5
  slug: tyk-gateway-rate-limit-meta-structure
- name: Tyk Gateway Rate Limit Smoothing Structure
  property_count: 5
  slug: tyk-gateway-rate-limit-smoothing-structure
- name: Tyk Gateway Rate Limit Structure
  property_count: 3
  slug: tyk-gateway-rate-limit-structure
- name: Tyk Gateway Rate Limit Type2 Structure
  property_count: 2
  slug: tyk-gateway-rate-limit-type2-structure
- name: Tyk Gateway Request Definition Structure
  property_count: 4
  slug: tyk-gateway-request-definition-structure
- name: Tyk Gateway Request Headers Rewrite Config Structure
  property_count: 2
  slug: tyk-gateway-request-headers-rewrite-config-structure
- name: Tyk Gateway Request Signing Meta Structure
  property_count: 7
  slug: tyk-gateway-request-signing-meta-structure
- name: Tyk Gateway Request Size Limit Structure
  property_count: 2
  slug: tyk-gateway-request-size-limit-structure
- name: Tyk Gateway Request Size Meta Structure
  property_count: 4
  slug: tyk-gateway-request-size-meta-structure
- name: Tyk Gateway Response Plugin Structure
  property_count: 0
  slug: tyk-gateway-response-plugin-structure
- name: Tyk Gateway Response Processor Structure
  property_count: 2
  slug: tyk-gateway-response-processor-structure
- name: Tyk Gateway Routing Trigger Options Structure
  property_count: 5
  slug: tyk-gateway-routing-trigger-options-structure
- name: Tyk Gateway Routing Trigger Structure
  property_count: 2
  slug: tyk-gateway-routing-trigger-structure
- name: Tyk Gateway Scope Claim Structure
  property_count: 2
  slug: tyk-gateway-scope-claim-structure
- name: Tyk Gateway Scope To Policy Structure
  property_count: 2
  slug: tyk-gateway-scope-to-policy-structure
- name: Tyk Gateway Scopes Structure
  property_count: 0
  slug: tyk-gateway-scopes-structure
- name: Tyk Gateway Scopes Type2 Structure
  property_count: 2
  slug: tyk-gateway-scopes-type2-structure
- name: Tyk Gateway Security Schemes Structure
  property_count: 0
  slug: tyk-gateway-security-schemes-structure
- name: Tyk Gateway Server Structure
  property_count: 0
  slug: tyk-gateway-server-structure
- name: Tyk Gateway Service Discovery Cache Structure
  property_count: 2
  slug: tyk-gateway-service-discovery-cache-structure
- name: Tyk Gateway Service Discovery Configuration Structure
  property_count: 11
  slug: tyk-gateway-service-discovery-configuration-structure
- name: Tyk Gateway Service Discovery Structure
  property_count: 10
  slug: tyk-gateway-service-discovery-structure
- name: Tyk Gateway Session Provider Meta Structure
  property_count: 3
  slug: tyk-gateway-session-provider-meta-structure
- name: Tyk Gateway Session State Structure
  property_count: 34
  slug: tyk-gateway-session-state-structure
- name: Tyk Gateway Signature Config Structure
  property_count: 8
  slug: tyk-gateway-signature-config-structure
- name: Tyk Gateway State Structure
  property_count: 2
  slug: tyk-gateway-state-structure
- name: Tyk Gateway String Regex Map Structure
  property_count: 2
  slug: tyk-gateway-string-regex-map-structure
- name: Tyk Gateway Template Data Structure
  property_count: 4
  slug: tyk-gateway-template-data-structure
- name: Tyk Gateway Template Meta Structure
  property_count: 3
  slug: tyk-gateway-template-meta-structure
- name: Tyk Gateway Test Structure
  property_count: 0
  slug: tyk-gateway-test-structure
- name: Tyk Gateway Trace Http Request Structure
  property_count: 3
  slug: tyk-gateway-trace-http-request-structure
- name: Tyk Gateway Trace Request Structure
  property_count: 0
  slug: tyk-gateway-trace-request-structure
- name: Tyk Gateway Trace Response Structure
  property_count: 3
  slug: tyk-gateway-trace-response-structure
- name: Tyk Gateway Track Endpoint Meta Structure
  property_count: 3
  slug: tyk-gateway-track-endpoint-meta-structure
- name: Tyk Gateway Track Endpoint Structure
  property_count: 1
  slug: tyk-gateway-track-endpoint-structure
- name: Tyk Gateway Traffic Logs Structure
  property_count: 1
  slug: tyk-gateway-traffic-logs-structure
- name: Tyk Gateway Transform Body Structure
  property_count: 4
  slug: tyk-gateway-transform-body-structure
- name: Tyk Gateway Transform Headers Structure
  property_count: 2
  slug: tyk-gateway-transform-headers-structure
- name: Tyk Gateway Transform Jq Meta Structure
  property_count: 3
  slug: tyk-gateway-transform-jq-meta-structure
- name: Tyk Gateway Transform Request Method Structure
  property_count: 2
  slug: tyk-gateway-transform-request-method-structure
- name: Tyk Gateway Udg Global Header Structure
  property_count: 2
  slug: tyk-gateway-udg-global-header-structure
- name: Tyk Gateway Upstream Structure
  property_count: 1
  slug: tyk-gateway-upstream-structure
- name: Tyk Gateway Uptime Tests Config Structure
  property_count: 2
  slug: tyk-gateway-uptime-tests-config-structure
- name: Tyk Gateway Uptime Tests Structure
  property_count: 1
  slug: tyk-gateway-uptime-tests-structure
- name: Tyk Gateway Url Rewrite Meta Structure
  property_count: 6
  slug: tyk-gateway-url-rewrite-meta-structure
- name: Tyk Gateway Url Rewrite Rule Structure
  property_count: 4
  slug: tyk-gateway-url-rewrite-rule-structure
- name: Tyk Gateway Url Rewrite Structure
  property_count: 4
  slug: tyk-gateway-url-rewrite-structure
- name: Tyk Gateway Url Rewrite Trigger Structure
  property_count: 3
  slug: tyk-gateway-url-rewrite-trigger-structure
- name: Tyk Gateway Validate Path Meta Structure
  property_count: 6
  slug: tyk-gateway-validate-path-meta-structure
- name: Tyk Gateway Validate Request Meta Structure
  property_count: 4
  slug: tyk-gateway-validate-request-meta-structure
- name: Tyk Gateway Validate Request Structure
  property_count: 2
  slug: tyk-gateway-validate-request-structure
- name: Tyk Gateway Version Data Structure
  property_count: 3
  slug: tyk-gateway-version-data-structure
- name: Tyk Gateway Version Definition Structure
  property_count: 10
  slug: tyk-gateway-version-definition-structure
- name: Tyk Gateway Version Info Structure
  property_count: 13
  slug: tyk-gateway-version-info-structure
- name: Tyk Gateway Version Meta Structure
  property_count: 6
  slug: tyk-gateway-version-meta-structure
- name: Tyk Gateway Version Metas Structure
  property_count: 2
  slug: tyk-gateway-version-metas-structure
- name: Tyk Gateway Version To Id Structure
  property_count: 2
  slug: tyk-gateway-version-to-id-structure
- name: Tyk Gateway Versioning Structure
  property_count: 9
  slug: tyk-gateway-versioning-structure
- name: Tyk Gateway Virtual Endpoint Structure
  property_count: 7
  slug: tyk-gateway-virtual-endpoint-structure
- name: Tyk Gateway Virtual Meta Structure
  property_count: 8
  slug: tyk-gateway-virtual-meta-structure
- name: Tyk Gateway X Tyk Api Gateway Structure
  property_count: 0
  slug: tyk-gateway-x-tyk-api-gateway-structure
- name: Tyk Mdcb Component Readiness Failure Structure
  property_count: 3
  slug: tyk-mdcb-component-readiness-failure-structure
- name: Tyk Mdcb Component Readiness Structure
  property_count: 3
  slug: tyk-mdcb-component-readiness-structure
- name: Tyk Mdcb Component Status Structure
  property_count: 3
  slug: tyk-mdcb-component-status-structure
- name: Tyk Mdcb Config Status Structure
  property_count: 30
  slug: tyk-mdcb-config-status-structure
- name: Tyk Mdcb Error Structure
  property_count: 1
  slug: tyk-mdcb-error-structure
- name: Tyk Mdcb Health Structure
  property_count: 0
  slug: tyk-mdcb-health-structure
- name: Tyk Mdcb Host Details Structure
  property_count: 3
  slug: tyk-mdcb-host-details-structure
- name: Tyk Mdcb Liveness Status Structure
  property_count: 2
  slug: tyk-mdcb-liveness-status-structure
- name: Tyk Mdcb Node Structure
  property_count: 6
  slug: tyk-mdcb-node-structure
- name: Tyk Mdcb Readiness Failure Structure
  property_count: 3
  slug: tyk-mdcb-readiness-failure-structure
- name: Tyk Mdcb Readiness Status Structure
  property_count: 3
  slug: tyk-mdcb-readiness-status-structure
- name: Tyk Mdcb Stats Structure
  property_count: 2
  slug: tyk-mdcb-stats-structure
jsonld:
- class_count: 120
  name: Tyk Context
  property_count: 463
  slug: tyk-context
- class_count: 0
  name: Tyk Gateway Context
  property_count: 0
  slug: tyk-gateway-context
- class_count: 0
  name: Tyk Mdcb Context
  property_count: 0
  slug: tyk-mdcb-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Tyk
nav: Providers
network: true
overview: 'Tyk publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Additional Permissions API, Analytics API, Assets API, and 36 more. Tagged areas include API Gateway, API Management, GraphQL, and Open Source.


  The Tyk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 3 Spectral governance rulesets.


  Tyk''s developer surface includes signup flow, authentication, developer portal, documentation, getting-started guide, engineering blog, changelog, and 38 more developer resources.'
plans:
- name: Tyk Plans Pricing
  plan_count: 5
  slug: tyk-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Tyk Rate Limits
  slug: tyk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tyk — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tyk-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Tyk API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 8
  slug: tyk-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Tyk API Rules
  rule_count: 16
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 8
  slug: tyk-spectral-rules
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: base
      contribution: -0.23
      facet: open_source
      score: 60.9
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.86
  coverage:
    artifact_dirs: 48
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 74.8
    developer_ergonomics: 66.3
    discoverability: 73.3
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 60.9
  previous_composite: 65.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 39
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tyk/tyk-2026-06-20T195900.png
security:
- kind: authentication
  name: Tyk Authentication
  slug: tyk-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Tyk Domain Security
  slug: tyk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tyk Vulnerability Disclosure
  slug: tyk-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: tyk-create-and-retrieve-apis
  slug: tyk-create-and-retrieve-apis
  url: https://artifacts.apis.io/tyk/skills/tyk-create-and-retrieve-apis.md
- name: tyk-list-apis
  slug: tyk-list-apis
  url: https://artifacts.apis.io/tyk/skills/tyk-list-apis.md
- name: tyk-manage-streams-api
  slug: tyk-manage-streams-api
  url: https://artifacts.apis.io/tyk/skills/tyk-manage-streams-api.md
slug: tyk
tags:
- API Gateway
- API Management
- GraphQL
- Open Source
use_cases:
- description: Enable API-as-a-product strategies with tiered plans, usage tracking, and developer self-service through the portal.
  name: API Monetization
- description: Centralize traffic management, authentication, and observability for microservices architectures.
  name: Microservices Gateway
- description: Deploy gateways across cloud, on-premise, and hybrid environments with centralized management.
  name: Multi-Cloud API Management
- description: Wrap legacy SOAP and XML APIs with modern REST or GraphQL interfaces using Tyk's transformation middleware.
  name: Legacy API Modernization
- description: Manage third-party developer access with fine-grained policies, quota management, and analytics per consumer.
  name: Partner API Program
- description: Govern and manage AI model APIs with rate limiting, access control, and usage analytics through Tyk AI Studio.
  name: AI API Management
website: https://www.tyk.io/
---
