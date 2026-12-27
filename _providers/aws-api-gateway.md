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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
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
- acting_count: 87
  human_in_the_loop: 2
  name: Amazon API Gateway Agentic Access
  operation_count: 152
  slug: aws-api-gateway-agentic-access
  summary_line: 152 operations · 87 acting · 2 human-in-the-loop
api_count: 39
apis:
- description: The API Gateway Portals control plane (introduced November 19, 2025) lets you create branded developer portals that catalog REST APIs. A portal contains PortalProducts (logical groupings of REST APIs)
  name: Amazon API Gateway Portals
  slug: aws-api-gateway-portals
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage authorizers
  name: Amazon API Gateway Authorizers API
  slug: aws-api-gateway-authorizers-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage and message active WebSocket connections
  name: Amazon API Gateway Connections API
  slug: aws-api-gateway-connections-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage API deployments
  name: Amazon API Gateway Deployments API
  slug: aws-api-gateway-deployments-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage backend integrations
  name: Amazon API Gateway Integrations API
  slug: aws-api-gateway-integrations-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage HTTP methods on resources
  name: Amazon API Gateway Methods API
  slug: aws-api-gateway-methods-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage resources within a REST API
  name: Amazon API Gateway Resources API
  slug: aws-api-gateway-resources-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage routes within an API
  name: Amazon API Gateway Routes API
  slug: aws-api-gateway-routes-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Manage deployment stages
  name: Amazon API Gateway Stages API
  slug: aws-api-gateway-stages-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Build real-time two-way communication applications with WebSocket APIs.
  name: Amazon API Gateway WebSocket API
  slug: websocket-api
- description: Lower latency and lower cost alternative to REST APIs with essential features for building HTTP-based APIs.
  name: Amazon API Gateway HTTP API
  slug: http-api
- description: API for directly managing runtime aspects of deployed APIs, including sending data to connected WebSocket clients via the @connections endpoint and managing connection state.
  name: Amazon API Gateway Management API
  slug: management-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing API keys
  name: Amazon API Gateway API Keys API
  phrasing_intents:
  - id: CreateApiKey
    intent: Create an API key
    question: How do I issue a new API key for a client of my API?
  - id: GetApiKeys
    intent: List API keys
    question: What API keys exist in my API Gateway account?
  phrasing_ops: 2
  slug: aws-api-gateway-api-keys-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing base path mappings
  name: Amazon API Gateway Base Path Mappings API
  slug: aws-api-gateway-base-path-mappings-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing API documentation
  name: Amazon API Gateway Documentation API
  slug: aws-api-gateway-documentation-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing custom domain names
  name: Amazon API Gateway Domain Names API
  phrasing_intents:
  - id: CreateDomainName
    intent: Set up a custom domain name
    question: How do I serve my API from my own domain like api.example.com?
  - id: GetDomainNames
    intent: List custom domain names
    question: Which custom domains are set up in my API Gateway account?
  phrasing_ops: 2
  slug: aws-api-gateway-domain-names-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing gateway responses
  name: Amazon API Gateway Gateway Responses API
  slug: aws-api-gateway-gateway-responses-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing API data models
  name: Amazon API Gateway Models API
  slug: aws-api-gateway-models-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing request validators
  name: Amazon API Gateway Request Validators API
  slug: aws-api-gateway-request-validators-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing usage plans and throttling
  name: Amazon API Gateway Usage Plans API
  phrasing_intents:
  - id: CreateUsagePlan
    intent: Create a usage plan
    question: How do I set throttling and quota limits for my API consumers?
  - id: GetUsagePlans
    intent: List usage plans
    question: What usage plans have I set up for my APIs?
  phrasing_ops: 2
  slug: aws-api-gateway-usage-plans-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Apis API from Amazon API Gateway — 2 operation(s) for apis.
  name: Amazon API Gateway APIS API
  phrasing_intents:
  - id: CreateApi
    intent: Create an HTTP or WebSocket API
    question: How do I create a new WebSocket API?
  - id: GetApis
    intent: List HTTP and WebSocket APIs
    question: What HTTP and WebSocket APIs do I have in API Gateway?
  phrasing_ops: 2
  slug: aws-api-gateway-apis-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing REST APIs
  name: Amazon API Gateway REST APIs API
  phrasing_intents:
  - id: CreateRestApi
    intent: Create a REST API
    question: How do I create a new REST API in API Gateway?
  - id: GetRestApis
    intent: List REST APIs
    question: What REST APIs do I have in API Gateway?
  phrasing_ops: 2
  slug: aws-api-gateway-rest-apis-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: Operations for managing VPC links
  name: Amazon API Gateway Vpclinks API
  phrasing_intents:
  - id: CreateVpcLink
    intent: Create a VPC link
    question: How do I connect API Gateway to a private load balancer in my VPC?
  - id: GetVpcLinks
    intent: List VPC links
    question: What VPC links connect my APIs to private resources?
  phrasing_ops: 2
  slug: aws-api-gateway-vpclinks-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Apimappings API from Amazon API Gateway — 2 operation(s) for api gateway apimappings.
  name: Amazon API Gateway Api Gateway Apimappings API
  phrasing_intents:
  - id: CreateApiMapping
    intent: Map a custom domain key to an API stage
    question: How do I point a custom domain name to an API stage?
  - id: GetApiMappings
    intent: List API mappings for a domain
    question: Which API is mapped to each key on my custom domain?
  - id: DeleteApiMapping
    intent: Remove a custom domain API mapping
    question: How do I stop a custom domain key from routing to an API?
  - id: GetApiMapping
    intent: Get one API mapping
    question: What API and stage does a particular domain mapping point to?
  - id: UpdateApiMapping
    intent: Change an API mapping's API or stage
    question: Can I point an existing domain mapping at a different API stage?
  phrasing_ops: 5
  slug: aws-api-gateway-apimappings-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Cache API from Amazon API Gateway — 3 operation(s) for api gateway cache.
  name: Amazon API Gateway Api Gateway Cache API
  phrasing_intents:
  - id: FlushStageAuthorizersCache
    intent: Flush authorizer cache on a REST stage
    question: How do I clear the cached authorizer responses for a REST API stage?
  - id: FlushStageCache
    intent: Flush a stage's cache
    question: How do I clear cached stage responses?
  - id: ResetAuthorizersCache
    intent: Reset authorizer cache on an HTTP stage
    question: How do I reset the authorizer cache for an HTTP API stage?
  phrasing_ops: 3
  slug: aws-api-gateway-cache-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Clientcertificates API from Amazon API Gateway — 2 operation(s) for api gateway clientcertificates.
  name: Amazon API Gateway Api Gateway Clientcertificates API
  phrasing_intents:
  - id: DeleteClientCertificate
    intent: Delete a client certificate
    question: How do I remove a client certificate from API Gateway?
  - id: GetClientCertificate
    intent: Get a client certificate
    question: How do I look up the details of a client certificate by its ID?
  - id: UpdateClientCertificate
    intent: Update a client certificate
    question: How do I change the description of an existing client certificate?
  - id: GenerateClientCertificate
    intent: Create a client certificate
    question: How do I generate a new client certificate for an API?
  - id: GetClientCertificates
    intent: List client certificates
    question: Which client certificates are registered in my API Gateway?
  phrasing_ops: 5
  slug: aws-api-gateway-clientcertificates-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Domainnameaccessassociations API from Amazon API Gateway — 2 operation(s) for api gateway domainnameaccessassociations.
  name: Amazon API Gateway Api Gateway Domainnameaccessassociations API
  phrasing_intents:
  - id: CreateDomainNameAccessAssociation
    intent: Grant access to a private custom domain
    question: How do I let another account access my private custom domain?
  - id: GetDomainNameAccessAssociations
    intent: List domain name access associations
    question: Which accounts have access to my private custom domain?
  - id: DeleteDomainNameAccessAssociation
    intent: Revoke a domain access association
    question: Can I revoke an account's access to my private custom domain?
  phrasing_ops: 3
  slug: aws-api-gateway-domainnameaccessassociations-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Integrationresponses API from Amazon API Gateway — 2 operation(s) for api gateway integrationresponses.
  name: Amazon API Gateway Api Gateway Integrationresponses API
  phrasing_intents:
  - id: CreateIntegrationResponse
    intent: Add a response mapping to an integration
    question: How do I map a backend response to a method response for an HTTP integration?
  - id: GetIntegrationResponses
    intent: List an integration's response mappings
    question: Which response mappings are set up on an HTTP integration?
  - id: DeleteIntegrationResponse
    intent: Remove a response mapping from an integration
    question: How do I remove a response mapping from an HTTP integration?
  - id: GetIntegrationResponse
    intent: Get one integration response
    question: What response mapping does a specific integration response ID have?
  - id: UpdateIntegrationResponse
    intent: Update a response mapping on an integration
    question: Can I change the response template on an existing integration response?
  phrasing_ops: 5
  slug: aws-api-gateway-integrationresponses-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Keys API from Amazon API Gateway — 2 operation(s) for api gateway keys.
  name: Amazon API Gateway Api Gateway Keys API
  phrasing_intents:
  - id: CreateUsagePlanKey
    intent: Add an API key to a usage plan
    question: How do I attach an existing API key to a usage plan?
  - id: GetUsagePlanKeys
    intent: List API keys on a usage plan
    question: Which API keys are attached to a usage plan?
  - id: DeleteUsagePlanKey
    intent: Remove an API key from a usage plan
    question: How do I remove an API key from a usage plan?
  - id: GetUsagePlanKey
    intent: Get one API key on a usage plan
    question: What type is a specific key on a usage plan?
  phrasing_ops: 4
  slug: aws-api-gateway-keys-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Operations API from Amazon API Gateway — 17 operation(s) for api gateway operations.
  name: Amazon API Gateway Api Gateway Operations API
  phrasing_intents:
  - id: GetAccount
    intent: Get the current API Gateway account
    question: What are the details of my current API Gateway account?
  - id: UpdateAccount
    intent: Update the current API Gateway account
    question: How do I change the settings on my current API Gateway account?
  - id: GetExport
    intent: Export a REST API stage as OpenAPI or Swagger
    question: How do I export a deployed REST API stage as OpenAPI 3.0?
  - id: ExportApi
    intent: Export a v2 HTTP API as OpenAPI
    question: How do I export an HTTP API as OpenAPI 3.0?
  - id: GetModelTemplate
    intent: Generate a model mapping template
    question: How do I generate an example mapping template for a model in a REST API?
  - id: GetSdk
    intent: Generate a client SDK for a REST API stage
    question: How do I generate a client SDK for a REST API stage?
  - id: GetSdkType
    intent: Get a supported SDK type
    question: What details are available for one SDK type?
  - id: GetSdkTypes
    intent: List supported SDK types
    question: Which programming languages can I generate client SDKs for?
  phrasing_ops: 19
  slug: aws-api-gateway-operations-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Portalproducts API from Amazon API Gateway — 2 operation(s) for api gateway portalproducts.
  name: Amazon API Gateway Api Gateway Portalproducts API
  phrasing_intents:
  - id: CreatePortalProduct
    intent: Create a product for the developer portal
    question: How do I add a new product to the developer portal?
  - id: ListPortalProducts
    intent: List products in the developer portal
    question: Which products are available in the developer portal?
  - id: DeletePortalProduct
    intent: Delete a portal product
    question: How do I remove a product from the developer portal?
  - id: GetPortalProduct
    intent: Get a portal product
    question: What is the display name and description of a portal product?
  - id: UpdatePortalProduct
    intent: Update a portal product
    question: Can I rename a product already in the developer portal?
  phrasing_ops: 5
  slug: aws-api-gateway-portalproducts-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Portals API from Amazon API Gateway — 2 operation(s) for api gateway portals.
  name: Amazon API Gateway Api Gateway Portals API
  phrasing_intents:
  - id: CreatePortal
    intent: Create a developer portal
    question: How do I launch a new developer portal?
  - id: ListPortals
    intent: List developer portals
    question: Which developer portals exist in my account?
  - id: DeletePortal
    intent: Delete a developer portal
    question: How do I delete a portal I no longer need?
  - id: GetPortal
    intent: Get a developer portal
    question: What are the details of one portal?
  - id: UpdatePortal
    intent: Update a developer portal
    question: Can I change the logo or included products of an existing portal?
  phrasing_ops: 5
  slug: aws-api-gateway-portals-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Productpages API from Amazon API Gateway — 2 operation(s) for api gateway productpages.
  name: Amazon API Gateway Api Gateway Productpages API
  phrasing_intents:
  - id: CreateProductPage
    intent: Add a page to a product portal
    question: How do I add a new page to a product portal?
  - id: ListProductPages
    intent: List a portal product's product pages
    question: What pages are on a product portal?
  - id: DeleteProductPage
    intent: Delete a product page from a portal product
    question: How do I remove a page from a product portal?
  - id: GetProductPage
    intent: Get one product page of a portal product
    question: What does a specific product page on a portal contain?
  - id: UpdateProductPage
    intent: Update a product page of a portal product
    question: Can I change the content of an existing product page?
  phrasing_ops: 5
  slug: aws-api-gateway-productpages-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Productrestendpointpages API from Amazon API Gateway — 2 operation(s) for api gateway productrestendpointpages.
  name: Amazon API Gateway Api Gateway Productrestendpointpages API
  phrasing_intents:
  - id: CreateProductRestEndpointPage
    intent: Add a REST endpoint page to a portal product
    question: How do I add a REST endpoint page to an API Portal product?
  - id: ListProductRestEndpointPages
    intent: List REST endpoint pages of a portal product
    question: Which REST endpoint pages are in my API Portal product?
  - id: DeleteProductRestEndpointPage
    intent: Delete a REST endpoint page from a portal product
    question: How do I remove a REST endpoint page from an API Portal product?
  - id: GetProductRestEndpointPage
    intent: Get a REST endpoint page of a portal product
    question: What does one REST endpoint page of my portal product contain?
  - id: UpdateProductRestEndpointPage
    intent: Update a REST endpoint page of a portal product
    question: Can I change the display content of a portal REST endpoint page?
  phrasing_ops: 5
  slug: aws-api-gateway-productrestendpointpages-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Responses API from Amazon API Gateway — 1 operation(s) for api gateway responses.
  name: Amazon API Gateway Api Gateway Responses API
  phrasing_intents:
  - id: DeleteMethodResponse
    intent: Delete a method's response settings
    question: How do I remove a response parameter from a method's status code?
  - id: GetMethodResponse
    intent: Get a method's response settings
    question: How do I see the response parameters and models set on a method's status code?
  - id: PutMethodResponse
    intent: Set a method's response parameters and models
    question: How do I tell API Gateway which headers a method should return for a status code?
  - id: UpdateMethodResponse
    intent: Patch a method's response settings
    question: How do I change just one response parameter on a method without resending the rest?
  phrasing_ops: 4
  slug: aws-api-gateway-responses-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Routeresponses API from Amazon API Gateway — 2 operation(s) for api gateway routeresponses.
  name: Amazon API Gateway Api Gateway Routeresponses API
  phrasing_intents:
  - id: CreateRouteResponse
    intent: Add a route response
    question: How do I add a response to a route?
  - id: GetRouteResponses
    intent: List route responses for a route
    question: What route responses are configured on a route?
  - id: DeleteRouteResponse
    intent: Delete a route response
    question: How do I remove a route response?
  - id: GetRouteResponse
    intent: Get one route response
    question: What models and parameters does a specific route response have?
  - id: UpdateRouteResponse
    intent: Update a route response
    question: Can I change the models on an existing route response?
  phrasing_ops: 5
  slug: aws-api-gateway-routeresponses-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Routingrules API from Amazon API Gateway — 2 operation(s) for api gateway routingrules.
  name: Amazon API Gateway Api Gateway Routingrules API
  phrasing_intents:
  - id: CreateRoutingRule
    intent: Create a routing rule on a custom domain
    question: How do I route traffic to a backend based on headers or base paths?
  - id: ListRoutingRules
    intent: List routing rules on a custom domain
    question: Which routing rules are set up on my custom domain name?
  - id: DeleteRoutingRule
    intent: Delete a routing rule from a custom domain
    question: How do I remove a routing rule from my custom domain?
  - id: GetRoutingRule
    intent: Get a routing rule on a custom domain
    question: What conditions and actions does one routing rule have?
  - id: PutRoutingRule
    intent: Update a routing rule on a custom domain
    question: How do I change the conditions of an existing routing rule?
  phrasing_ops: 5
  slug: aws-api-gateway-routingrules-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Sharingpolicy API from Amazon API Gateway — 1 operation(s) for api gateway sharingpolicy.
  name: Amazon API Gateway Api Gateway Sharingpolicy API
  phrasing_intents:
  - id: DeletePortalProductSharingPolicy
    intent: Remove a portal product's sharing policy
    question: Can I remove the sharing policy from a portal product?
  - id: GetPortalProductSharingPolicy
    intent: Get a portal product's sharing policy
    question: Who is currently allowed to share this API portal product?
  - id: PutPortalProductSharingPolicy
    intent: Update a portal product's sharing policy
    question: How do I change who can share a portal product?
  phrasing_ops: 3
  slug: aws-api-gateway-sharingpolicy-api
- baseURL: https://apigateway.{region}.amazonaws.com
  baseurl_source: declared
  description: The Api Gateway Tags API from Amazon API Gateway — 2 operation(s) for api gateway tags.
  name: Amazon API Gateway Api Gateway Tags API
  phrasing_intents:
  - id: GetTags
    intent: List tags on an API Gateway resource
    question: Which tags are attached to a given API Gateway stage or deployment?
  - id: TagResource
    intent: Add or update tags on a resource
    question: How do I add a tag to an API Gateway stage?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove a tag from an API Gateway stage?
  - id: GetTags
    intent: List tag resources for a resource
    question: What tag resources exist for a given API Gateway resource?
  - id: TagResource
    intent: Create a tag resource for a resource
    question: How do I create a tag resource for an API Gateway stage?
  - id: UntagResource
    intent: Delete a tag resource
    question: How do I delete a tag resource from an API Gateway stage?
  phrasing_ops: 6
  slug: aws-api-gateway-tags-api
arazzos:
- description: Verify a REST API exists, attach a method to one of its resources, and publish a fresh deployment.
  name: AWS API Gateway Add a Method and Redeploy
  slug: aws-api-gateway-add-method-and-redeploy-workflow
- description: Confirm an HTTP API and enumerate its routes, integrations, and stages in a single read-only pass.
  name: AWS API Gateway Audit an HTTP API Surface
  slug: aws-api-gateway-audit-http-api-workflow
- description: Create an HTTP API, attach a backend integration, wire a route to it, and publish a stage.
  name: AWS API Gateway Build an HTTP API
  slug: aws-api-gateway-build-http-api-workflow
- description: Create a WebSocket API, add an integration, and wire the $connect route to it.
  name: AWS API Gateway Build a WebSocket API
  slug: aws-api-gateway-build-websocket-api-workflow
- description: Create an API key, create a throttled and quota-limited usage plan, and confirm the plan was registered.
  name: AWS API Gateway Create an API Key and Usage Plan
  slug: aws-api-gateway-create-api-key-and-usage-plan-workflow
- description: Confirm an HTTP API, check for published stages, and delete the API when it is safe to remove.
  name: AWS API Gateway Decommission an HTTP API
  slug: aws-api-gateway-decommission-http-api-workflow
- description: Confirm an HTTP API, create a deployment, and publish it to a new stage bound to that deployment.
  name: AWS API Gateway Deploy an HTTP API to a New Stage
  slug: aws-api-gateway-deploy-http-api-stage-workflow
- description: Confirm a REST API, list its resources, and read the method configuration for a chosen resource and verb.
  name: AWS API Gateway Inspect a REST API Method
  slug: aws-api-gateway-inspect-rest-api-method-workflow
- description: Create a REST API with a key-protected method and branch into usage-plan setup when an API key is required.
  name: AWS API Gateway Provision a Metered REST API
  slug: aws-api-gateway-metered-rest-api-workflow
- description: Create a REST API, configure a method on its root resource, deploy it, and confirm the stage.
  name: AWS API Gateway Provision and Deploy a REST API
  slug: aws-api-gateway-provision-rest-api-workflow
- description: Confirm a REST API, review its existing deployments, and publish a fresh deployment to a stage.
  name: AWS API Gateway Redeploy a REST API Stage
  slug: aws-api-gateway-redeploy-rest-api-stage-workflow
- description: Create an HTTP API, attach an authorizer, and add a route that uses it.
  name: AWS API Gateway Secure an HTTP API with an Authorizer
  slug: aws-api-gateway-secure-http-api-authorizer-workflow
artifact_total: 405
asyncapis:
- description: Amazon API Gateway WebSocket APIs enable real-time two-way communication between clients and backend services. Clients connect via WebSocket protocol and exchange messages through routes that map to L
  name: Amazon API Gateway WebSocket API
  slug: amazon-api-gateway-websocket-asyncapi
- description: AsyncAPI description of the *platform protocol* exposed by Amazon API Gateway WebSocket APIs. Customer-deployed WebSocket APIs are message-routed based on a route selection expression evaluated agains
  name: Amazon API Gateway WebSocket API Protocol
  slug: aws-api-gateway-asyncapi
collections:
- collection_type: postman
  name: Amazon API Gateway Management API
  slug: postman-aws-api-gateway-management
- collection_type: postman
  name: Amazon API Gateway V1 (REST)
  slug: postman-aws-api-gateway-v1
- collection_type: postman
  name: Amazon API Gateway V2 (HTTP and WebSocket)
  slug: postman-aws-api-gateway-v2
- collection_type: open
  name: Amazon API Gateway Management ApiKeys API
  slug: open-aws-api-gateway-apikeys-api
- collection_type: open
  name: Amazon API Gateway Management ApiKeys Apis API
  slug: open-aws-api-gateway-apis-api
- collection_type: open
  name: Amazon API Gateway Management ApiKeys Authorizers API
  slug: open-aws-api-gateway-authorizers-api
- collection_type: open
  name: Amazon API Gateway Management ApiKeys Connections API
  slug: open-aws-api-gateway-connections-api
- collection_type: open
  name: Amazon API Gateway Management ApiKeys Deployments API
  slug: open-aws-api-gateway-deployments-api
- collection_type: open
  name: Amazon API Gateway Management ApiKeys Integrations API
  slug: open-aws-api-gateway-integrations-api
- collection_type: open
  name: Amazon API Gateway Management API
  slug: open-aws-api-gateway-management
- collection_type: open
  name: Amazon API Gateway Management ApiKeys Methods API
  slug: open-aws-api-gateway-methods-api
- collection_type: open
  name: Amazon API Gateway Management ApiKeys Resources API
  slug: open-aws-api-gateway-resources-api
- collection_type: open
  name: Amazon API Gateway Management ApiKeys RestApis API
  slug: open-aws-api-gateway-restapis-api
- collection_type: open
  name: Amazon API Gateway Management ApiKeys Routes API
  slug: open-aws-api-gateway-routes-api
- collection_type: open
  name: Amazon API Gateway Management ApiKeys Stages API
  slug: open-aws-api-gateway-stages-api
- collection_type: open
  name: Amazon API Gateway Management ApiKeys UsagePlans API
  slug: open-aws-api-gateway-usageplans-api
- collection_type: open
  name: Amazon API Gateway V1 (REST)
  slug: open-aws-api-gateway-v1
- collection_type: open
  name: Amazon API Gateway V2 (HTTP and WebSocket)
  slug: open-aws-api-gateway-v2
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: operate
  href: https://artifacts.apis.io/aws-api-gateway/rate-limits/aws-api-gateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aws-api-gateway-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/rules/aws-api-gateway-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-api-gateway-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/rules/aws-api-gateway-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-api-gateway-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/rules/aws-api-gateway-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-api-gateway-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/rules/aws-api-gateway-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-api-gateway-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-stages-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-stages-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-stage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-stage-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-routes-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-routes-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-route-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-route-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-integrations-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-integrations-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-integration-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-integration-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-deployments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-deployments-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-deployment-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-deployment-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-create-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-create-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-authorizers-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-authorizers-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-authorizer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-authorizer-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-apis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-apis-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v2-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v2-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-usage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-usage-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-throttle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-throttle-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-stages-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-stages-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-stage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-stage-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-rest-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-resources-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-resources-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-resource-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-resource-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-quota-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-quota-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-put-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-put-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-method-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-method-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-endpoint-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-endpoint-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-deployments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-deployments-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-deployment-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-deployment-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-create-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-create-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-v1-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-v1-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-management-identity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-management-identity-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-management-connection-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-management-connection-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/json-ld/aws-api-gateway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-api-gateway-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/vocabulary/aws-api-gateway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-api-gateway-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aws-api-gateway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/data-model/aws-api-gateway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aws-api-gateway-data-model.yml
- group: build
  href: https://artifacts.apis.io/aws-api-gateway/cli/aws-api-gateway-cli.yml
  title: ''
  type: CLI
  url: cli/aws-api-gateway-cli.yml
- group: operate
  href: https://artifacts.apis.io/aws-api-gateway/changelog/aws-api-gateway-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aws-api-gateway-changelog.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/conventions/aws-api-gateway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aws-api-gateway-conventions.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/lifecycle/aws-api-gateway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aws-api-gateway-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/errors/aws-api-gateway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-api-gateway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/conformance/aws-api-gateway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aws-api-gateway-conformance.yml
- group: other
  href: https://artifacts.apis.io/aws-api-gateway/overlays/aws-api-gateway-api-keys-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aws-api-gateway-api-keys-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aws-api-gateway/llms/aws-api-gateway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-api-gateway-llms.txt
- group: agent
  href: https://artifacts.apis.io/aws-api-gateway/mcp/aws-api-gateway-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aws-api-gateway-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aws-api-gateway/well-known/aws-api-gateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-api-gateway-security.txt
- group: agent
  href: https://artifacts.apis.io/aws-api-gateway/well-known/aws-api-gateway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aws-api-gateway-well-known.yml
- group: other
  href: https://artifacts.apis.io/aws-api-gateway/hosts/aws-api-gateway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aws-api-gateway-hosts.yml
- group: build
  href: https://artifacts.apis.io/aws-api-gateway/integrations/aws-api-gateway-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aws-api-gateway-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aws-api-gateway/vendors/aws-api-gateway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aws-api-gateway-vendors.yml
- group: build
  href: https://artifacts.apis.io/aws-api-gateway/packages/aws-api-gateway-packages.yml
  title: ''
  type: Packages
  url: packages/aws-api-gateway-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: other
  href: https://artifacts.apis.io/aws-api-gateway/capabilities/aws-api-gateway-capability-edges.yml
  title: Amazon API Gateway Business Capability Map
  type: CapabilityMap
  url: capabilities/aws-api-gateway-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/aws-api-gateway/vendor-facets/aws-api-gateway-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/aws-api-gateway-vendor-facets.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/apigateway/api-reference/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc1=f_cc
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/?nc2=h_dsc_aa_cmp
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: agent
  href: https://artifacts.apis.io/aws-api-gateway/agentic-access/aws-api-gateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aws-api-gateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aws-api-gateway/security/aws-api-gateway-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aws-api-gateway-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aws-api-gateway/security/aws-api-gateway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aws-api-gateway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aws-api-gateway/security/aws-api-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aws-api-gateway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aws-api-gateway/authentication/aws-api-gateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aws-api-gateway-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-api-gateway/overview
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-add-method-and-redeploy-workflow.yml
  title: AWS API Gateway Add a Method and Redeploy
  type: Arazzo
  url: arazzo/aws-api-gateway-add-method-and-redeploy-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-audit-http-api-workflow.yml
  title: AWS API Gateway Audit an HTTP API Surface
  type: Arazzo
  url: arazzo/aws-api-gateway-audit-http-api-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-build-http-api-workflow.yml
  title: AWS API Gateway Build an HTTP API
  type: Arazzo
  url: arazzo/aws-api-gateway-build-http-api-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-build-websocket-api-workflow.yml
  title: AWS API Gateway Build a WebSocket API
  type: Arazzo
  url: arazzo/aws-api-gateway-build-websocket-api-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-create-api-key-and-usage-plan-workflow.yml
  title: AWS API Gateway Create an API Key and Usage Plan
  type: Arazzo
  url: arazzo/aws-api-gateway-create-api-key-and-usage-plan-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-decommission-http-api-workflow.yml
  title: AWS API Gateway Decommission an HTTP API
  type: Arazzo
  url: arazzo/aws-api-gateway-decommission-http-api-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-deploy-http-api-stage-workflow.yml
  title: AWS API Gateway Deploy an HTTP API to a New Stage
  type: Arazzo
  url: arazzo/aws-api-gateway-deploy-http-api-stage-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-inspect-rest-api-method-workflow.yml
  title: AWS API Gateway Inspect a REST API Method
  type: Arazzo
  url: arazzo/aws-api-gateway-inspect-rest-api-method-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-metered-rest-api-workflow.yml
  title: AWS API Gateway Provision a Metered REST API
  type: Arazzo
  url: arazzo/aws-api-gateway-metered-rest-api-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-provision-rest-api-workflow.yml
  title: AWS API Gateway Provision and Deploy a REST API
  type: Arazzo
  url: arazzo/aws-api-gateway-provision-rest-api-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-redeploy-rest-api-stage-workflow.yml
  title: AWS API Gateway Redeploy a REST API Stage
  type: Arazzo
  url: arazzo/aws-api-gateway-redeploy-rest-api-stage-workflow.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/arazzo/aws-api-gateway-secure-http-api-authorizer-workflow.yml
  title: AWS API Gateway Secure an HTTP API with an Authorizer
  type: Arazzo
  url: arazzo/aws-api-gateway-secure-http-api-authorizer-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/api-gateway/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/apigateway/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/api-gateway/pricing/
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.aws.amazon.com/apigateway/latest/developerguide/limits.html
- group: build
  title: AWS SDKs
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/apigateway/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aws.amazon.com/apigateway/latest/developerguide/history.html
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/apigateway/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: build
  title: AWS Samples (121+ API Gateway sample repos)
  type: GitHubOrganization
  url: https://github.com/aws-samples
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-api-gateway
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/rules/aws-api-gateway-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/aws-api-gateway-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-api-gateway/vocabulary/aws-api-gateway-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-api-gateway-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/aws-api-gateway/plans/aws-api-gateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aws-api-gateway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aws-api-gateway/rate-limits/aws-api-gateway-rate-limits.yml
  title: ''
  type: RateLimitsArtifact
  url: rate-limits/aws-api-gateway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aws-api-gateway/finops/aws-api-gateway-finops.yml
  title: ''
  type: FinOps
  url: finops/aws-api-gateway-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/aws-api-gateway/terms/aws-api-gateway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aws-api-gateway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aws-api-gateway/compliance/aws-api-gateway-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aws-api-gateway-compliance.yml
- group: other
  href: https://artifacts.apis.io/aws-api-gateway/eligibility/aws-api-gateway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aws-api-gateway-eligibility.yml
created: '2026-03-27'
description: Amazon API Gateway is a fully managed service that makes it easy to create, publish, maintain, monitor, and secure APIs at any scale. It acts as the front door for applications to access backend services, supporting REST APIs, HTTP APIs, and WebSocket APIs with built-in traffic management, authorization, monitoring, and API version management. API Gateway integrates natively with AWS Lambda, CloudWatch, CloudFront, IAM, and Cognito, and (as of December 2025) can expose REST APIs as MCP-compatible tools for Amazon Bedrock AgentCore Gateway for agent-driven API consumption.
examples:
- key_count: 3
  name: Management Connection Example
  slug: management-connection-example
- key_count: 2
  name: Management Identity Example
  slug: management-identity-example
- key_count: 4
  name: V1 Api Key Example
  slug: v1-api-key-example
- key_count: 1
  name: V1 Api Keys Example
  slug: v1-api-keys-example
- key_count: 3
  name: V1 Create Api Key Request Example
  slug: v1-create-api-key-request-example
- key_count: 2
  name: V1 Create Deployment Request Example
  slug: v1-create-deployment-request-example
- key_count: 4
  name: V1 Create Rest Api Request Example
  slug: v1-create-rest-api-request-example
- key_count: 4
  name: V1 Create Usage Plan Request Example
  slug: v1-create-usage-plan-request-example
- key_count: 3
  name: V1 Deployment Example
  slug: v1-deployment-example
- key_count: 1
  name: V1 Deployments Example
  slug: v1-deployments-example
- key_count: 1
  name: V1 Endpoint Configuration Example
  slug: v1-endpoint-configuration-example
- key_count: 3
  name: V1 Method Example
  slug: v1-method-example
- key_count: 2
  name: V1 Put Method Request Example
  slug: v1-put-method-request-example
- key_count: 2
  name: V1 Quota Settings Example
  slug: v1-quota-settings-example
- key_count: 4
  name: V1 Resource Example
  slug: v1-resource-example
- key_count: 1
  name: V1 Resources Example
  slug: v1-resources-example
- key_count: 6
  name: V1 Rest Api Example
  slug: v1-rest-api-example
- key_count: 1
  name: V1 Rest Apis Example
  slug: v1-rest-apis-example
- key_count: 3
  name: V1 Stage Example
  slug: v1-stage-example
- key_count: 1
  name: V1 Stages Example
  slug: v1-stages-example
- key_count: 2
  name: V1 Throttle Settings Example
  slug: v1-throttle-settings-example
- key_count: 4
  name: V1 Usage Plan Example
  slug: v1-usage-plan-example
- key_count: 1
  name: V1 Usage Plans Example
  slug: v1-usage-plans-example
- key_count: 6
  name: V2 Api Example
  slug: v2-api-example
- key_count: 1
  name: V2 Apis Example
  slug: v2-apis-example
- key_count: 4
  name: V2 Authorizer Example
  slug: v2-authorizer-example
- key_count: 1
  name: V2 Authorizers Example
  slug: v2-authorizers-example
- key_count: 5
  name: V2 Create Api Request Example
  slug: v2-create-api-request-example
- key_count: 4
  name: V2 Create Authorizer Request Example
  slug: v2-create-authorizer-request-example
- key_count: 2
  name: V2 Create Deployment Request Example
  slug: v2-create-deployment-request-example
- key_count: 3
  name: V2 Create Integration Request Example
  slug: v2-create-integration-request-example
- key_count: 3
  name: V2 Create Route Request Example
  slug: v2-create-route-request-example
- key_count: 3
  name: V2 Create Stage Request Example
  slug: v2-create-stage-request-example
- key_count: 4
  name: V2 Deployment Example
  slug: v2-deployment-example
- key_count: 1
  name: V2 Deployments Example
  slug: v2-deployments-example
- key_count: 4
  name: V2 Integration Example
  slug: v2-integration-example
- key_count: 1
  name: V2 Integrations Example
  slug: v2-integrations-example
- key_count: 4
  name: V2 Route Example
  slug: v2-route-example
- key_count: 1
  name: V2 Routes Example
  slug: v2-routes-example
- key_count: 4
  name: V2 Stage Example
  slug: v2-stage-example
- key_count: 1
  name: V2 Stages Example
  slug: v2-stages-example
features:
- description: Create, deploy, and manage REST APIs with full lifecycle control including stages, deployments, and versioning.
  name: REST API Management
- description: Build lightweight HTTP APIs optimized for serverless workloads at up to 71% lower cost than REST APIs.
  name: HTTP API Support
- description: Enable real-time bidirectional communication for chat platforms, streaming dashboards, and live applications.
  name: WebSocket APIs
- description: Handle hundreds of thousands of concurrent API calls with built-in throttling and request validation.
  name: Traffic Management
- description: Supports IAM policies, Lambda authorizers, Amazon Cognito user pools, and OAuth2/OIDC for API access control.
  name: Authorization and Security
- description: Integration with CloudWatch metrics, access logging, and CloudTrail for full API observability.
  name: Monitoring and Logging
- description: Map APIs to branded custom domains with TLS certificates managed through AWS Certificate Manager.
  name: Custom Domain Names
- description: Safely roll out API changes using canary deployment stages with configurable traffic splitting.
  name: Canary Releases
- description: Protect APIs against common web exploits and DDoS attacks using AWS Web Application Firewall.
  name: AWS WAF Integration
- description: Automatically generate client SDKs for deployed APIs in multiple programming languages.
  name: SDK Generation
- description: Reduce backend load and improve response times with configurable response caching at the stage level.
  name: API Caching
- description: Leverage Amazon CloudFront edge locations for global low-latency API distribution.
  name: CloudFront Edge Distribution
- description: Expose REST API stages as Model Context Protocol (MCP) tools for AI agents via Bedrock AgentCore Gateway. AgentCore translates incoming MCP requests into HTTP requests, supports tools/list and tools/call methods, and accepts API_KEY, NO_AUTH, or GATEWAY_IAM_ROLE outbound auth. Launched December 2, 2025.
  name: Bedrock AgentCore Gateway MCP Target
- description: Native API Gateway Portals (launched November 19, 2025) let you publish PortalProducts containing REST APIs and per-endpoint documentation. Portals can be shared across AWS accounts and access-controlled via Cognito user pools.
  name: Developer Portals
- description: REST APIs can progressively stream response payloads to clients as they become available (launched November 19, 2025), enabling long-running and incremental response patterns.
  name: REST API Response Streaming
- description: REST APIs support private integrations with Application Load Balancers (launched November 21, 2025), expanding private integration options beyond NLB and AWS Cloud Map.
  name: Private Integration with Application Load Balancer
- description: REST APIs now support AWS Signature Version 4a (launched August 19, 2025), enabling multi-Region signing for cross-Region API invocations.
  name: SIGv4a Authentication for REST APIs
- description: Configurable TLS security policies for REST APIs and custom domain names (launched November 19, 2025) allow tighter control over accepted protocols and ciphers.
  name: Enhanced TLS Security Policies
- description: REST, HTTP, and WebSocket APIs and custom domain names support dual-stack endpoints (launched March 28, 2025).
  name: Dual-Stack IPv4/IPv6 Endpoints
finops:
- has_sources: true
  method: derived
  name: Amazon API Gateway Finops
  primary_unit: million requests
  service_category: ''
  slug: aws-api-gateway-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aws-api-gateway.png
integrations:
- description: Invoke Lambda functions as API backends for fully serverless request handling.
  name: AWS Lambda
- description: Authenticate and authorize API requests using Cognito user pools and identity pools. Also used to gate access to API Gateway Portals.
  name: Amazon Cognito
- description: Monitor API performance metrics, error rates, and latency with CloudWatch dashboards and alarms.
  name: Amazon CloudWatch
- description: Audit all API Gateway management API calls for compliance and security monitoring.
  name: AWS CloudTrail
- description: Distribute APIs globally through CloudFront edge locations for reduced latency.
  name: Amazon CloudFront
- description: Apply web application firewall rules to protect APIs from malicious traffic.
  name: AWS WAF
- description: Trace requests end-to-end through API Gateway and backend services for performance analysis.
  name: AWS X-Ray
- description: Control API access using IAM policies and resource-based policies for fine-grained authorization.
  name: AWS IAM
- description: Provision and manage TLS certificates for custom domain names on API Gateway.
  name: AWS Certificate Manager
- description: Create private APIs accessible only within a VPC using VPC endpoint integration.
  name: Amazon VPC
- description: Expose API Gateway REST API stages as MCP-compatible tools for AI agents. AgentCore Gateway translates MCP tools/list and tools/call into HTTP requests against API Gateway. Public REST APIs only; supports API_KEY, NO_AUTH, or GATEWAY_IAM_ROLE outbound auth. Same-account / same-Region required.
  name: Amazon Bedrock AgentCore Gateway
- description: Trigger workflows from API events and integrate APIs with event-driven backends. EventBridge can also drive asynchronous backends behind HTTP APIs via service integrations.
  name: Amazon EventBridge
- description: Pair API Gateway HTTP / WebSocket APIs with AppSync GraphQL APIs to combine REST/MCP front doors with realtime GraphQL subscriptions over the same backend services.
  name: AWS AppSync
- description: REST APIs can use private integration to route to internal ALBs inside a VPC (added November 21, 2025) without requiring NLB or AWS Cloud Map.
  name: Application Load Balancer
- description: Custom request and token authorizers for REST and HTTP APIs that delegate authorization decisions to a Lambda function.
  name: AWS Lambda Authorizers
- description: Expose APIs privately via Interface VPC endpoints; underlies the Private REST API endpoint type.
  name: AWS PrivateLink
- description: Stream access logs to S3, Redshift, or OpenSearch for long-term analysis via Firehose log destinations.
  name: Amazon Data Firehose
json_schemas:
- name: AccessLogSettings
  property_count: 2
  slug: amazon-api-gateway-accesslogsettings
- name: Amazon API Gateway REST API Definition
  property_count: 20
  slug: amazon-api-gateway-api
- name: ApiKey
  property_count: 10
  slug: amazon-api-gateway-apikey
- name: ApiKeys
  property_count: 3
  slug: amazon-api-gateway-apikeys
- name: ApiStage
  property_count: 3
  slug: amazon-api-gateway-apistage
- name: ApigatewayTagResourceRequest
  property_count: 2
  slug: aws-api-gateway-apigateway-tag-resource-request
- name: ApigatewayUntagResourceRequest
  property_count: 2
  slug: aws-api-gateway-apigateway-untag-resource-request
- name: ApigatewayUpdateIntegrationResponseRequest
  property_count: 8
  slug: aws-api-gateway-apigateway-update-integration-response-request
- name: Authorizer
  property_count: 4
  slug: aws-api-gateway-authorizer
- name: Authorizers
  property_count: 1
  slug: aws-api-gateway-authorizers
- name: ClientCertificate
  property_count: 6
  slug: aws-api-gateway-client-certificate
- name: ClientCertificates
  property_count: 2
  slug: aws-api-gateway-client-certificates
- name: Connection
  property_count: 3
  slug: aws-api-gateway-connection
- name: CreateApiMappingRequest
  property_count: 4
  slug: aws-api-gateway-create-api-mapping-request
- name: CreateApiMappingResponse
  property_count: 4
  slug: aws-api-gateway-create-api-mapping-response
- name: CreateAuthorizerRequest
  property_count: 4
  slug: aws-api-gateway-create-authorizer-request
- name: CreateDeploymentRequest_2
  property_count: 2
  slug: aws-api-gateway-create-deployment-request-2
- name: CreateDeploymentRequest
  property_count: 2
  slug: aws-api-gateway-create-deployment-request
- name: CreateDomainNameAccessAssociationRequest
  property_count: 4
  slug: aws-api-gateway-create-domain-name-access-association-request
- name: CreateIntegrationRequest
  property_count: 3
  slug: aws-api-gateway-create-integration-request
- name: CreateIntegrationResponseRequest
  property_count: 7
  slug: aws-api-gateway-create-integration-response-request
- name: CreateIntegrationResponseResponse
  property_count: 6
  slug: aws-api-gateway-create-integration-response-response
- name: CreatePortalProductRequest
  property_count: 3
  slug: aws-api-gateway-create-portal-product-request
- name: CreatePortalProductResponse
  property_count: 7
  slug: aws-api-gateway-create-portal-product-response
- name: CreatePortalRequest
  property_count: 7
  slug: aws-api-gateway-create-portal-request
- name: CreatePortalResponse
  property_count: 13
  slug: aws-api-gateway-create-portal-response
- name: CreateProductPageResponse
  property_count: 4
  slug: aws-api-gateway-create-product-page-response
- name: CreateProductRestEndpointPageResponse
  property_count: 8
  slug: aws-api-gateway-create-product-rest-endpoint-page-response
- name: CreateRouteRequest
  property_count: 3
  slug: aws-api-gateway-create-route-request
- name: CreateRouteResponseRequest
  property_count: 6
  slug: aws-api-gateway-create-route-response-request
- name: CreateRouteResponseResponse
  property_count: 5
  slug: aws-api-gateway-create-route-response-response
- name: CreateRoutingRuleRequest
  property_count: 5
  slug: aws-api-gateway-create-routing-rule-request
- name: CreateRoutingRuleResponse
  property_count: 5
  slug: aws-api-gateway-create-routing-rule-response
- name: CreateStageRequest
  property_count: 3
  slug: aws-api-gateway-create-stage-request
- name: CreateUsagePlanKeyRequest
  property_count: 3
  slug: aws-api-gateway-create-usage-plan-key-request
- name: DeleteDomainNameAccessAssociationRequest
  property_count: 1
  slug: aws-api-gateway-delete-domain-name-access-association-request
- name: DeleteMethodResponseRequest
  property_count: 4
  slug: aws-api-gateway-delete-method-response-request
- name: DeletePortalProductSharingPolicyRequest
  property_count: 1
  slug: aws-api-gateway-delete-portal-product-sharing-policy-request
- name: DeleteUsagePlanKeyRequest
  property_count: 2
  slug: aws-api-gateway-delete-usage-plan-key-request
- name: Deployment_2
  property_count: 4
  slug: aws-api-gateway-deployment-2
- name: Deployment
  property_count: 3
  slug: aws-api-gateway-deployment
- name: Deployments_2
  property_count: 1
  slug: aws-api-gateway-deployments-2
- name: Deployments
  property_count: 1
  slug: aws-api-gateway-deployments
- name: DomainNameAccessAssociation
  property_count: 5
  slug: aws-api-gateway-domain-name-access-association
- name: DomainNameAccessAssociations
  property_count: 2
  slug: aws-api-gateway-domain-name-access-associations
- name: ExportApiRequest
  property_count: 6
  slug: aws-api-gateway-export-api-request
- name: FlushStageAuthorizersCacheRequest
  property_count: 2
  slug: aws-api-gateway-flush-stage-authorizers-cache-request
- name: FlushStageCacheRequest
  property_count: 2
  slug: aws-api-gateway-flush-stage-cache-request
- name: GenerateClientCertificateRequest
  property_count: 2
  slug: aws-api-gateway-generate-client-certificate-request
- name: GetApiMappingResponse
  property_count: 4
  slug: aws-api-gateway-get-api-mapping-response
- name: GetApiMappingsRequest
  property_count: 3
  slug: aws-api-gateway-get-api-mappings-request
- name: GetClientCertificateRequest
  property_count: 1
  slug: aws-api-gateway-get-client-certificate-request
- name: GetClientCertificatesRequest
  property_count: 2
  slug: aws-api-gateway-get-client-certificates-request
- name: GetDomainNameAccessAssociationsRequest
  property_count: 3
  slug: aws-api-gateway-get-domain-name-access-associations-request
- name: GetExportRequest
  property_count: 5
  slug: aws-api-gateway-get-export-request
- name: GetIntegrationResponseResponse
  property_count: 6
  slug: aws-api-gateway-get-integration-response-response
- name: GetIntegrationResponsesRequest
  property_count: 4
  slug: aws-api-gateway-get-integration-responses-request
- name: GetMethodResponseRequest
  property_count: 4
  slug: aws-api-gateway-get-method-response-request
- name: GetPortalProductResponse
  property_count: 7
  slug: aws-api-gateway-get-portal-product-response
- name: GetPortalProductSharingPolicyRequest
  property_count: 1
  slug: aws-api-gateway-get-portal-product-sharing-policy-request
- name: GetPortalProductSharingPolicyResponse
  property_count: 2
  slug: aws-api-gateway-get-portal-product-sharing-policy-response
- name: GetPortalResponse
  property_count: 14
  slug: aws-api-gateway-get-portal-response
- name: GetProductPageRequest
  property_count: 3
  slug: aws-api-gateway-get-product-page-request
- name: GetProductPageResponse
  property_count: 4
  slug: aws-api-gateway-get-product-page-response
- name: GetProductRestEndpointPageResponse
  property_count: 9
  slug: aws-api-gateway-get-product-rest-endpoint-page-response
- name: GetRouteResponseResponse
  property_count: 5
  slug: aws-api-gateway-get-route-response-response
- name: GetRouteResponsesRequest
  property_count: 4
  slug: aws-api-gateway-get-route-responses-request
- name: GetRoutingRuleResponse
  property_count: 5
  slug: aws-api-gateway-get-routing-rule-response
- name: GetSdkRequest
  property_count: 4
  slug: aws-api-gateway-get-sdk-request
- name: GetTagsRequest
  property_count: 3
  slug: aws-api-gateway-get-tags-request
- name: GetUsagePlanKeyRequest
  property_count: 2
  slug: aws-api-gateway-get-usage-plan-key-request
- name: GetUsagePlanKeysRequest
  property_count: 4
  slug: aws-api-gateway-get-usage-plan-keys-request
- name: GetUsageRequest
  property_count: 6
  slug: aws-api-gateway-get-usage-request
- name: Integration
  property_count: 4
  slug: aws-api-gateway-integration
- name: Integrations
  property_count: 1
  slug: aws-api-gateway-integrations
- name: ListPortalProductsRequest
  property_count: 3
  slug: aws-api-gateway-list-portal-products-request
- name: ListPortalsResponse
  property_count: 2
  slug: aws-api-gateway-list-portals-response
- name: ListProductPagesRequest
  property_count: 4
  slug: aws-api-gateway-list-product-pages-request
- name: ListProductPagesResponse
  property_count: 2
  slug: aws-api-gateway-list-product-pages-response
- name: ListProductRestEndpointPagesRequest
  property_count: 4
  slug: aws-api-gateway-list-product-rest-endpoint-pages-request
- name: ListRoutingRulesRequest
  property_count: 4
  slug: aws-api-gateway-list-routing-rules-request
- name: MethodResponse
  property_count: 3
  slug: aws-api-gateway-method-response
- name: Method
  property_count: 3
  slug: aws-api-gateway-method
- name: PutMethodRequest
  property_count: 2
  slug: aws-api-gateway-put-method-request
- name: PutMethodResponseRequest
  property_count: 6
  slug: aws-api-gateway-put-method-response-request
- name: PutPortalProductSharingPolicyRequest
  property_count: 2
  slug: aws-api-gateway-put-portal-product-sharing-policy-request
- name: PutPortalProductSharingPolicyResponse
  property_count: 0
  slug: aws-api-gateway-put-portal-product-sharing-policy-response
- name: PutRoutingRuleRequest
  property_count: 6
  slug: aws-api-gateway-put-routing-rule-request
- name: PutRoutingRuleResponse
  property_count: 5
  slug: aws-api-gateway-put-routing-rule-response
- name: ResetAuthorizersCacheRequest
  property_count: 2
  slug: aws-api-gateway-reset-authorizers-cache-request
- name: Resources
  property_count: 1
  slug: aws-api-gateway-resources
- name: Route
  property_count: 4
  slug: aws-api-gateway-route
- name: Routes
  property_count: 1
  slug: aws-api-gateway-routes
- name: Stage_2
  property_count: 4
  slug: aws-api-gateway-stage-2
- name: Stages_2
  property_count: 1
  slug: aws-api-gateway-stages-2
- name: Stages
  property_count: 1
  slug: aws-api-gateway-stages
- name: TagResourceRequest
  property_count: 2
  slug: aws-api-gateway-tag-resource-request
- name: Tags
  property_count: 1
  slug: aws-api-gateway-tags
- name: UntagResourceRequest
  property_count: 2
  slug: aws-api-gateway-untag-resource-request
- name: UpdateApiMappingRequest
  property_count: 5
  slug: aws-api-gateway-update-api-mapping-request
- name: UpdateApiMappingResponse
  property_count: 4
  slug: aws-api-gateway-update-api-mapping-response
- name: UpdateClientCertificateRequest
  property_count: 2
  slug: aws-api-gateway-update-client-certificate-request
- name: UpdateIntegrationResponseResponse
  property_count: 6
  slug: aws-api-gateway-update-integration-response-response
- name: UpdateMethodResponseRequest
  property_count: 5
  slug: aws-api-gateway-update-method-response-request
- name: UpdatePortalProductRequest
  property_count: 4
  slug: aws-api-gateway-update-portal-product-request
- name: UpdatePortalProductResponse
  property_count: 7
  slug: aws-api-gateway-update-portal-product-response
- name: UpdatePortalRequest
  property_count: 7
  slug: aws-api-gateway-update-portal-request
- name: UpdatePortalResponse
  property_count: 14
  slug: aws-api-gateway-update-portal-response
- name: UpdateProductPageResponse
  property_count: 4
  slug: aws-api-gateway-update-product-page-response
- name: UpdateProductRestEndpointPageResponse
  property_count: 8
  slug: aws-api-gateway-update-product-rest-endpoint-page-response
- name: UpdateRouteResponseRequest
  property_count: 7
  slug: aws-api-gateway-update-route-response-request
- name: UpdateRouteResponseResponse
  property_count: 5
  slug: aws-api-gateway-update-route-response-response
- name: UpdateUsageRequest
  property_count: 3
  slug: aws-api-gateway-update-usage-request
- name: UsagePlanKey
  property_count: 4
  slug: aws-api-gateway-usage-plan-key
- name: UsagePlanKeys
  property_count: 2
  slug: aws-api-gateway-usage-plan-keys
- name: Usage
  property_count: 5
  slug: aws-api-gateway-usage
- name: Connection
  property_count: 3
  slug: management-connection
- name: Identity
  property_count: 2
  slug: management-identity
- name: ApiKey
  property_count: 4
  slug: v1-api-key
- name: ApiKeys
  property_count: 1
  slug: v1-api-keys
- name: CreateApiKeyRequest
  property_count: 3
  slug: v1-create-api-key-request
- name: CreateDeploymentRequest
  property_count: 2
  slug: v1-create-deployment-request
- name: CreateRestApiRequest
  property_count: 4
  slug: v1-create-rest-api-request
- name: CreateUsagePlanRequest
  property_count: 4
  slug: v1-create-usage-plan-request
- name: Deployment
  property_count: 3
  slug: v1-deployment
- name: Deployments
  property_count: 1
  slug: v1-deployments
- name: EndpointConfiguration
  property_count: 1
  slug: v1-endpoint-configuration
- name: Method
  property_count: 3
  slug: v1-method
- name: PutMethodRequest
  property_count: 2
  slug: v1-put-method-request
- name: QuotaSettings
  property_count: 2
  slug: v1-quota-settings
- name: Resource
  property_count: 4
  slug: v1-resource
- name: Resources
  property_count: 1
  slug: v1-resources
- name: RestApi
  property_count: 6
  slug: v1-rest-api
- name: RestApis
  property_count: 1
  slug: v1-rest-apis
- name: Stage
  property_count: 3
  slug: v1-stage
- name: Stages
  property_count: 1
  slug: v1-stages
- name: ThrottleSettings
  property_count: 2
  slug: v1-throttle-settings
- name: UsagePlan
  property_count: 4
  slug: v1-usage-plan
- name: UsagePlans
  property_count: 1
  slug: v1-usage-plans
- name: Api
  property_count: 6
  slug: v2-api
- name: Apis
  property_count: 1
  slug: v2-apis
- name: Authorizer
  property_count: 4
  slug: v2-authorizer
- name: Authorizers
  property_count: 1
  slug: v2-authorizers
- name: CreateApiRequest
  property_count: 5
  slug: v2-create-api-request
- name: CreateAuthorizerRequest
  property_count: 4
  slug: v2-create-authorizer-request
- name: CreateDeploymentRequest
  property_count: 2
  slug: v2-create-deployment-request
- name: CreateIntegrationRequest
  property_count: 3
  slug: v2-create-integration-request
- name: CreateRouteRequest
  property_count: 3
  slug: v2-create-route-request
- name: CreateStageRequest
  property_count: 3
  slug: v2-create-stage-request
- name: Deployment
  property_count: 4
  slug: v2-deployment
- name: Deployments
  property_count: 1
  slug: v2-deployments
- name: Integration
  property_count: 4
  slug: v2-integration
- name: Integrations
  property_count: 1
  slug: v2-integrations
- name: Route
  property_count: 4
  slug: v2-route
- name: Routes
  property_count: 1
  slug: v2-routes
- name: Stage
  property_count: 4
  slug: v2-stage
- name: Stages
  property_count: 1
  slug: v2-stages
json_structures:
- name: Amazon Api Gateway Accesslogsettings Structure
  property_count: 0
  slug: amazon-api-gateway-accesslogsettings-structure
- name: Amazon Api Gateway Apikey Structure
  property_count: 0
  slug: amazon-api-gateway-apikey-structure
- name: Amazon Api Gateway Apikeys Structure
  property_count: 0
  slug: amazon-api-gateway-apikeys-structure
- name: Management Connection Structure
  property_count: 3
  slug: management-connection-structure
- name: Management Identity Structure
  property_count: 2
  slug: management-identity-structure
- name: V1 Api Key Structure
  property_count: 4
  slug: v1-api-key-structure
- name: V1 Api Keys Structure
  property_count: 1
  slug: v1-api-keys-structure
- name: V1 Create Api Key Request Structure
  property_count: 3
  slug: v1-create-api-key-request-structure
- name: V1 Create Deployment Request Structure
  property_count: 2
  slug: v1-create-deployment-request-structure
- name: V1 Create Rest Api Request Structure
  property_count: 4
  slug: v1-create-rest-api-request-structure
- name: V1 Create Usage Plan Request Structure
  property_count: 4
  slug: v1-create-usage-plan-request-structure
- name: V1 Deployment Structure
  property_count: 3
  slug: v1-deployment-structure
- name: V1 Deployments Structure
  property_count: 1
  slug: v1-deployments-structure
- name: V1 Endpoint Configuration Structure
  property_count: 1
  slug: v1-endpoint-configuration-structure
- name: V1 Method Structure
  property_count: 3
  slug: v1-method-structure
- name: V1 Put Method Request Structure
  property_count: 2
  slug: v1-put-method-request-structure
- name: V1 Quota Settings Structure
  property_count: 2
  slug: v1-quota-settings-structure
- name: V1 Resource Structure
  property_count: 4
  slug: v1-resource-structure
- name: V1 Resources Structure
  property_count: 1
  slug: v1-resources-structure
- name: V1 Rest Api Structure
  property_count: 6
  slug: v1-rest-api-structure
- name: V1 Rest Apis Structure
  property_count: 1
  slug: v1-rest-apis-structure
- name: V1 Stage Structure
  property_count: 3
  slug: v1-stage-structure
- name: V1 Stages Structure
  property_count: 1
  slug: v1-stages-structure
- name: V1 Throttle Settings Structure
  property_count: 2
  slug: v1-throttle-settings-structure
- name: V1 Usage Plan Structure
  property_count: 4
  slug: v1-usage-plan-structure
- name: V1 Usage Plans Structure
  property_count: 1
  slug: v1-usage-plans-structure
- name: V2 Api Structure
  property_count: 6
  slug: v2-api-structure
- name: V2 Apis Structure
  property_count: 1
  slug: v2-apis-structure
- name: V2 Authorizer Structure
  property_count: 4
  slug: v2-authorizer-structure
- name: V2 Authorizers Structure
  property_count: 1
  slug: v2-authorizers-structure
- name: V2 Create Api Request Structure
  property_count: 5
  slug: v2-create-api-request-structure
- name: V2 Create Authorizer Request Structure
  property_count: 4
  slug: v2-create-authorizer-request-structure
- name: V2 Create Deployment Request Structure
  property_count: 2
  slug: v2-create-deployment-request-structure
- name: V2 Create Integration Request Structure
  property_count: 3
  slug: v2-create-integration-request-structure
- name: V2 Create Route Request Structure
  property_count: 3
  slug: v2-create-route-request-structure
- name: V2 Create Stage Request Structure
  property_count: 3
  slug: v2-create-stage-request-structure
- name: V2 Deployment Structure
  property_count: 4
  slug: v2-deployment-structure
- name: V2 Deployments Structure
  property_count: 1
  slug: v2-deployments-structure
- name: V2 Integration Structure
  property_count: 4
  slug: v2-integration-structure
- name: V2 Integrations Structure
  property_count: 1
  slug: v2-integrations-structure
- name: V2 Route Structure
  property_count: 4
  slug: v2-route-structure
- name: V2 Routes Structure
  property_count: 1
  slug: v2-routes-structure
- name: V2 Stage Structure
  property_count: 4
  slug: v2-stage-structure
- name: V2 Stages Structure
  property_count: 1
  slug: v2-stages-structure
jsonld:
- class_count: 0
  name: Amazon Api Gateway Context
  property_count: 13
  slug: amazon-api-gateway-context
- class_count: 120
  name: Aws Api Gateway Context
  property_count: 142
  slug: aws-api-gateway-context
- class_count: 1
  name: Aws Api Gateway Management Connection Context
  property_count: 5
  slug: aws-api-gateway-management-connection-context
- class_count: 1
  name: Aws Api Gateway Management Identity Context
  property_count: 2
  slug: aws-api-gateway-management-identity-context
- class_count: 3
  name: Aws Api Gateway V1 Api Context
  property_count: 4
  slug: aws-api-gateway-v1-api-context
- class_count: 7
  name: Aws Api Gateway V1 Create Context
  property_count: 10
  slug: aws-api-gateway-v1-create-context
- class_count: 2
  name: Aws Api Gateway V1 Deployment Context
  property_count: 2
  slug: aws-api-gateway-v1-deployment-context
- class_count: 1
  name: Aws Api Gateway V1 Deployments Context
  property_count: 1
  slug: aws-api-gateway-v1-deployments-context
- class_count: 1
  name: Aws Api Gateway V1 Endpoint Context
  property_count: 1
  slug: aws-api-gateway-v1-endpoint-context
- class_count: 1
  name: Aws Api Gateway V1 Method Context
  property_count: 3
  slug: aws-api-gateway-v1-method-context
- class_count: 1
  name: Aws Api Gateway V1 Put Context
  property_count: 2
  slug: aws-api-gateway-v1-put-context
- class_count: 1
  name: Aws Api Gateway V1 Quota Context
  property_count: 2
  slug: aws-api-gateway-v1-quota-context
- class_count: 1
  name: Aws Api Gateway V1 Resource Context
  property_count: 4
  slug: aws-api-gateway-v1-resource-context
- class_count: 1
  name: Aws Api Gateway V1 Resources Context
  property_count: 1
  slug: aws-api-gateway-v1-resources-context
- class_count: 5
  name: Aws Api Gateway V1 Rest Context
  property_count: 5
  slug: aws-api-gateway-v1-rest-context
- class_count: 2
  name: Aws Api Gateway V1 Stage Context
  property_count: 2
  slug: aws-api-gateway-v1-stage-context
- class_count: 1
  name: Aws Api Gateway V1 Stages Context
  property_count: 1
  slug: aws-api-gateway-v1-stages-context
- class_count: 1
  name: Aws Api Gateway V1 Throttle Context
  property_count: 2
  slug: aws-api-gateway-v1-throttle-context
- class_count: 3
  name: Aws Api Gateway V1 Usage Context
  property_count: 8
  slug: aws-api-gateway-v1-usage-context
- class_count: 1
  name: Aws Api Gateway V2 Api Context
  property_count: 6
  slug: aws-api-gateway-v2-api-context
- class_count: 1
  name: Aws Api Gateway V2 Apis Context
  property_count: 1
  slug: aws-api-gateway-v2-apis-context
- class_count: 1
  name: Aws Api Gateway V2 Authorizer Context
  property_count: 4
  slug: aws-api-gateway-v2-authorizer-context
- class_count: 1
  name: Aws Api Gateway V2 Authorizers Context
  property_count: 1
  slug: aws-api-gateway-v2-authorizers-context
- class_count: 6
  name: Aws Api Gateway V2 Create Context
  property_count: 16
  slug: aws-api-gateway-v2-create-context
- class_count: 1
  name: Aws Api Gateway V2 Deployment Context
  property_count: 4
  slug: aws-api-gateway-v2-deployment-context
- class_count: 1
  name: Aws Api Gateway V2 Deployments Context
  property_count: 1
  slug: aws-api-gateway-v2-deployments-context
- class_count: 1
  name: Aws Api Gateway V2 Integration Context
  property_count: 4
  slug: aws-api-gateway-v2-integration-context
- class_count: 1
  name: Aws Api Gateway V2 Integrations Context
  property_count: 1
  slug: aws-api-gateway-v2-integrations-context
- class_count: 1
  name: Aws Api Gateway V2 Route Context
  property_count: 4
  slug: aws-api-gateway-v2-route-context
- class_count: 1
  name: Aws Api Gateway V2 Routes Context
  property_count: 1
  slug: aws-api-gateway-v2-routes-context
- class_count: 1
  name: Aws Api Gateway V2 Stage Context
  property_count: 4
  slug: aws-api-gateway-v2-stage-context
- class_count: 1
  name: Aws Api Gateway V2 Stages Context
  property_count: 1
  slug: aws-api-gateway-v2-stages-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon API Gateway MCP
  slug: amazon-api-gateway-mcp
modified: '2026-09-16'
name: Amazon API Gateway
nav: Providers
network: true
overview: 'Amazon API Gateway is listed with 39 APIs on the [APIs.io](https://apis.io/) network, including Authorizers API, Connections API, Deployments API, and 36 more. Tagged areas include API Gateway, Amazon Web Services, Cloud, REST, and HTTP.


  The Amazon API Gateway catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 32 JSON-LD contexts, and 4 Spectral governance rulesets.


  Amazon API Gateway''s developer surface includes CLI, changelog, signup flow, API reference, authentication, documentation, getting-started guide, and 99 more developer resources.'
plans:
- name: Amazon API Gateway Plans Pricing
  plan_count: 6
  slug: aws-api-gateway-plans-pricing
- name: Amazon API Gateway Price Estimates
  plan_count: 0
  slug: aws-api-gateway-price-estimates
random_paper: 9
rate_limits:
- limit_count: 12
  name: Amazon API Gateway Rate Limits
  slug: aws-api-gateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Amazon API Gateway — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: aws-api-gateway-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon API Gateway — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: aws-api-gateway-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon API Gateway API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: aws-api-gateway-rules
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Amazon API Gateway API Rules
  rule_count: 40
  severity_counts:
    error: 17
    hint: 0
    info: 2
    warn: 21
  slug: aws-api-gateway-spectral-rules
score:
  band: exemplar
  composite: 77.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 74.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.05
  coverage:
    artifact_dirs: 52
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 84.5
    developer_ergonomics: 79.7
    discoverability: 88.3
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 77.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 35
    mcp: first-party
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
screenshot: https://apis.io/screenshots/aws-api-gateway/aws-api-gateway-2026-06-20T172738.png
security:
- kind: authentication
  name: Amazon API Gateway Authentication
  slug: aws-api-gateway-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon API Gateway Domain Security
  slug: aws-api-gateway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon API Gateway Vulnerability Disclosure
  slug: aws-api-gateway-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon API Gateway Trust Center
  slug: aws-api-gateway-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: deploy-rest-api
  slug: aws-api-gateway-deploy-rest-api
  url: https://artifacts.apis.io/aws-api-gateway/skills/aws-api-gateway-deploy-rest-api.md
- name: meter-api-keys
  slug: aws-api-gateway-meter-api-keys
  url: https://artifacts.apis.io/aws-api-gateway/skills/aws-api-gateway-meter-api-keys.md
slug: aws-api-gateway
tags:
- API Gateway
- Amazon Web Services
- Cloud
- REST
- HTTP
- WebSocket
- Serverless
- MCP
- Agent Core
- Developer Portal
- Developer Tools
- Real-Time
use_cases:
- description: Build fully serverless APIs with API Gateway as the front door and AWS Lambda as the backend compute layer.
  name: Serverless API Backend
- description: Consolidate access to multiple microservices behind a single API endpoint with routing and load balancing.
  name: Microservices Gateway
- description: Enable chat apps, collaborative tools, and live dashboards using WebSocket APIs for persistent bidirectional connections.
  name: Real-Time Applications
- description: Create secure, scalable REST and HTTP APIs for mobile and web front-ends with Cognito authentication.
  name: Mobile and Web Application APIs
- description: Expose existing on-premises or EC2-hosted services as modern REST APIs without rewriting backend logic.
  name: Legacy API Modernization
- description: Aggregate and normalize third-party APIs behind a consistent API surface with transformation and mapping.
  name: Third-Party API Integration
- description: Expose REST APIs as MCP-compatible tool catalogs via Bedrock AgentCore Gateway so AI agents can list and invoke operations without bespoke client code.
  name: MCP Tool Server for AI Agents
- description: Use native API Gateway Portals to publish partner-facing REST APIs with branded documentation, Cognito-gated access, and self-service key issuance.
  name: Developer Portal for Partner APIs
website: https://aws.amazon.com/api-gateway/
---
