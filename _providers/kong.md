---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 780
  human_in_the_loop: 121
  name: Kong Agentic Access
  operation_count: 1242
  slug: kong-agentic-access
  summary_line: 1242 operations · 780 acting · 121 human-in-the-loop
api_count: 2
apis:
- description: Kong Gateway is the open-source, lightweight, cloud-native API gateway optimized for microservices, delivering low-latency performance and scalability through a rich plugin ecosystem. It is the data-p
  name: Kong Gateway
  slug: kong
- description: 'Kong AI Gateway is the connectivity and governance layer for AI-native applications. Built on Kong Gateway, it provides a universal LLM API across providers (OpenAI, Anthropic, Gemini, Bedrock, Azure '
  name: Kong AI Gateway
  slug: kong-ai-gateway
- description: Kong Agent Gateway is a capability of Kong AI Gateway (GA April 2026 with AI Gateway 3.14) that governs agent-to-agent (A2A) communication. It enforces agent identity verification, real-time policy an
  name: Kong Agent Gateway
  slug: kong-agent-gateway
- description: Kong MCP Registry (launched February 2026) is an enterprise directory inside Kong Konnect for registering, discovering, and governing MCP servers and AI-native tools. It provides dynamic discovery for
  name: Kong MCP Registry
  slug: kong-mcp-registry
- description: Kong Context Mesh (launched February 2026, tech preview in Konnect) automatically discovers enterprise APIs, transforms them into agent-consumable tooling, packages them as MCP definitions with schema
  name: Kong Context Mesh
  slug: kong-context-mesh
- description: Kong Mesh is an enterprise-grade service mesh built on Kuma and Envoy, providing universal service mesh capabilities across Kubernetes and virtual machine environments. It supports mTLS, traffic polic
  name: Kong Mesh
  slug: kong-mesh
- description: Kong Insomnia is an open-source API development platform for designing, debugging, and testing APIs. It supports REST, GraphQL, gRPC, and WebSocket protocols and provides collections, environments, mo
  name: Kong Insomnia
  slug: kong-insomnia
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Add-Ons API from Kong — 2 operation(s) for add-ons.
  name: Kong Add-Ons API
  phrasing_intents:
  - id: create-add-on
    intent: Create a managed add-on
    question: How do I create a new managed add-on like a cache?
  - id: list-add-ons
    intent: List managed add-ons
    question: Which managed add-ons are available to my Konnect organization?
  - id: get-add-on
    intent: Get a managed add-on
    question: What config does a particular add-on have?
  - id: delete-add-on
    intent: Delete a managed add-on
    question: How do I delete an add-on I no longer use?
  - id: update-add-on
    intent: Update a managed add-on
    question: Can I change an add-on's configuration after creating it?
  phrasing_ops: 5
  slug: kong-add-ons-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Attributes API from Kong — 1 operation(s) for api attributes.
  name: Kong API Attributes API
  phrasing_intents:
  - id: list-api-attributes
    intent: List attributes across all APIs
    question: Which attributes are set on every API in Konnect?
  phrasing_ops: 1
  slug: kong-api-attributes-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Documentation API from Kong — 3 operation(s) for api documentation.
  name: Kong API Documentation API
  phrasing_intents:
  - id: create-api-document
    intent: Publish a new document to an API
    question: How do I add a new markdown document to an API's documentation?
  - id: list-api-documents
    intent: List an API's documentation documents
    question: What documentation documents are attached to an API?
  - id: fetch-api-document
    intent: Get one API document
    question: How do I read a single document attached to an API?
  - id: update-api-document
    intent: Update an API document
    question: How do I change the content of an existing API document?
  - id: delete-api-document
    intent: Delete an API document
    question: How do I remove a document from an API?
  - id: move-api-document
    intent: Reorder or reparent an API document
    question: How do I change the position of a document in an API's documentation tree?
  phrasing_ops: 6
  slug: kong-api-documentation-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Image API from Kong — 2 operation(s) for api image.
  name: Kong API Image API
  phrasing_intents:
  - id: upsert-api-image
    intent: Create or replace an API image
    question: How do I upload a new image for an API?
  - id: fetch-api-image
    intent: Get an API image's status and metadata
    question: What status is my API image in, uploading, validating or valid?
  - id: delete-api-image
    intent: Delete an API image
    question: Can I remove an image from an API?
  - id: fetch-api-raw-image
    intent: Download the raw image of an API
    question: Can I download the actual image file an API is using?
  phrasing_ops: 4
  slug: kong-api-image-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Implementation API from Kong — 3 operation(s) for api implementation.
  name: Kong API Implementation API
  phrasing_intents:
  - id: list-api-implementations
    intent: List API implementations
    question: Which gateway implementations exist for my API?
  - id: create-api-implementation
    intent: Link a gateway service to an API
    question: How do I link a gateway service to an API?
  - id: fetch-api-implementation
    intent: Get one API implementation
    question: What gateway service implements a specific operation of my API?
  - id: delete-api-implementation
    intent: Unlink a gateway implementation from an API
    question: How do I stop an API from being implemented by a gateway service?
  phrasing_ops: 4
  slug: kong-api-implementation-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API-keys API from Kong — 6 operation(s) for api-keys.
  name: Kong API-keys API
  phrasing_intents:
  - id: create-key-auth-with-consumer
    intent: Create an API key for a consumer (legacy path)
    question: How do I issue a new API key for a Konnect consumer on the legacy path?
  - id: delete-key-auth-with-consumer
    intent: Delete a consumer API key (legacy path)
    question: How do I revoke a consumer API key on the legacy path?
  - id: get-key-auth-with-consumer
    intent: Get a consumer API key (legacy path)
    question: How do I look up a consumer API key on the legacy path?
  - id: list-key-auth-with-consumer
    intent: List consumer API keys (legacy path)
    question: Which API keys are attached to a Konnect consumer on the legacy path?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesKeyAuth
    intent: Create a consumer API key (v2 path)
    question: How do I create an API key for a Konnect consumer using the v2 path?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesKeyAuthByKeyAuthId
    intent: Delete a consumer API key (v2 path)
    question: How do I delete a consumer API key through the v2 path?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesKeyAuthByKeyAuthId
    intent: Get a consumer API key (v2 path)
    question: How do I read a consumer API key through the v2 path?
  - id: upsert-key-auth-with-consumer
    intent: Create or update a consumer API key (v2 path)
    question: How do I create a consumer API key or update an existing one on the v2 path?
  phrasing_ops: 10
  slug: kong-api-keys-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Operations API from Kong — 2 operation(s) for api operations.
  name: Kong API Operations API
  phrasing_intents:
  - id: list-api-operations
    intent: List an API's operations
    question: Which operations are configured on my API?
  - id: fetch-api-operation
    intent: Get one API operation
    question: How do I look up a single operation on an API?
  phrasing_ops: 2
  slug: kong-api-operations-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Package Documentation API from Kong — 3 operation(s) for api package documentation.
  name: Kong API Package Documentation API
  phrasing_intents:
  - id: create-api-package-document
    intent: Publish a new document to an API package
    question: How do I add a new documentation page to an API package?
  - id: list-api-package-documents
    intent: List documents in an API package
    question: What documentation pages are published for an API package?
  - id: fetch-api-package-document
    intent: Get one document in an API package
    question: How do I read the content of a single API package document?
  - id: update-api-package-document
    intent: Update an API package document
    question: How do I change the content of an existing API package document?
  - id: delete-api-package-document
    intent: Delete a document from an API package
    question: How do I remove a documentation page from an API package?
  - id: move-api-package-document
    intent: Reorder an API package document
    question: How do I change the order of documents in an API package?
  phrasing_ops: 6
  slug: kong-api-package-documentation-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Package Image API from Kong — 2 operation(s) for api package image.
  name: Kong API Package Image API
  phrasing_intents:
  - id: upsert-api-package-image
    intent: Create or replace an API package image
    question: How do I upload a new image for an API package?
  - id: fetch-api-package-image
    intent: Get an API package image
    question: What is the status of an API package image?
  - id: delete-api-package-image
    intent: Delete an API package image
    question: Can I remove an image from an API package?
  - id: fetch-api-package-raw-image
    intent: Download an API Package's raw image file
    question: How do I download the raw image file of an API package?
  phrasing_ops: 4
  slug: kong-api-package-image-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Package Operations API from Kong — 2 operation(s) for api package operations.
  name: Kong API Package Operations API
  phrasing_intents:
  - id: list-api-packages-operations
    intent: List operations in an API package
    question: Which API operations are included in an API package?
  - id: update-api-package-operations
    intent: Update operations in an API package
    question: How do I change the operations an API package includes?
  - id: get-api-packages-operation
    intent: Get one operation in an API package
    question: What method and path does a specific operation in an API package use?
  - id: remove-api-package-operation
    intent: Remove an operation from an API package
    question: How do I drop an operation from an API package?
  phrasing_ops: 4
  slug: kong-api-package-operations-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Package Specification API from Kong — 2 operation(s) for api package specification.
  name: Kong API Package Specification API
  phrasing_intents:
  - id: get-api-package-computed-specification
    intent: Get an API package's computed specification
    question: What does the computed specification of an API package look like after all its sources are merged?
  - id: update-api-package-current-specification
    intent: Update an API package's current specification
    question: How do I replace the current specification of an API package?
  - id: get-api-package-current-specification
    intent: Get an API package's current specification
    question: What is the current specification of an API package?
  - id: delete-api-package-current-specification
    intent: Delete an API package's current specification
    question: How do I clear the current specification of an API package?
  phrasing_ops: 4
  slug: kong-api-package-specification-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Packages API from Kong — 2 operation(s) for api packages.
  name: Kong API Packages API
  phrasing_intents:
  - id: list-api-packages
    intent: List API packages
    question: Which API packages have I published?
  - id: create-api-package
    intent: Create an API package
    question: How do I group related APIs into a package?
  - id: get-api-package
    intent: Get an API package
    question: What APIs are in a particular package?
  - id: patch-api-package
    intent: Update an API package
    question: Can I rename or re-describe an existing API package?
  - id: delete-api-package
    intent: Delete an API package
    question: How do I remove an API package?
  phrasing_ops: 5
  slug: kong-api-packages-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Publication API from Kong — 4 operation(s) for api publication.
  name: Kong API Publication API
  phrasing_intents:
  - id: publish-api-package-to-portal
    intent: Publish an API package to a portal
    question: How do I publish an API package to a portal?
  - id: fetch-api-package-publication
    intent: Get an API package's portal publication
    question: Is my API package published to a Konnect portal?
  - id: delete-api-package-publication
    intent: Unpublish an API package from a portal
    question: How do I unpublish an API package from a portal?
  - id: list-api-publications
    intent: List all API publications
    question: Which APIs are published across all portals?
  - id: publish-api-to-portal
    intent: Publish an API to a portal
    question: How do I publish an API to a Konnect Developer Portal?
  - id: fetch-publication
    intent: Get an API's publication in a portal
    question: Is an API published to a portal?
  - id: delete-publication
    intent: Unpublish an API from a portal
    question: Can I take an API down from a portal?
  - id: list-portal-api-publications
    intent: List API publications for one portal
    question: Which APIs are published in a specific portal?
  phrasing_ops: 8
  slug: kong-api-publication-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Specification API from Kong — 3 operation(s) for api specification.
  name: Kong API Specification API
  phrasing_intents:
  - id: create-api-spec
    intent: Create an API specification
    question: How do I upload an OpenAPI or AsyncAPI specification to an API?
  - id: list-api-specs
    intent: List an API's specifications
    question: What OpenAPI or AsyncAPI specifications exist for an API?
  - id: fetch-api-spec
    intent: Get an API specification
    question: How do I read the OpenAPI or AsyncAPI specification of an API?
  - id: update-api-spec
    intent: Update an API specification
    question: How do I change the OpenAPI or AsyncAPI specification of an API?
  - id: delete-api-spec
    intent: Delete an API specification
    question: How do I remove the OpenAPI or AsyncAPI specification from an API?
  - id: validate-specification
    intent: Validate an API specification
    question: Can I check an OpenAPI or AsyncAPI specification for errors before attaching it to an API?
  phrasing_ops: 6
  slug: kong-api-specification-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The API Version API from Kong — 2 operation(s) for api version.
  name: Kong API Version API
  phrasing_intents:
  - id: create-api-version
    intent: Add a version to an API
    question: How do I add an OpenAPI or AsyncAPI version to an API?
  - id: list-api-versions
    intent: List versions of an API
    question: Which OpenAPI or AsyncAPI versions exist for my API?
  - id: fetch-api-version
    intent: Get an API version
    question: What spec does a particular API version contain?
  - id: update-api-version
    intent: Update an API version
    question: Can I change the spec of an existing API version?
  - id: delete-api-version
    intent: Delete an API version
    question: Can I remove a version from an API?
  phrasing_ops: 5
  slug: kong-api-version-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Application Auth Strategies are sets of plugin configurations that represent how the gateway will perform authentication and authorization for a Product Version. Called “Auth Strategy” for short in th
  name: Kong App Auth Strategies API
  phrasing_intents:
  - id: create-app-auth-strategy
    intent: Create an application auth strategy
    question: How do I create an application authentication strategy for my Konnect apps?
  - id: list-app-auth-strategies
    intent: List application authentication strategies
    question: Which OAuth or key-based auth strategies are configured for my apps?
  - id: get-app-auth-strategy
    intent: Get an application auth strategy
    question: What type and configs does a particular app auth strategy have?
  - id: replace-app-auth-strategy
    intent: Replace an application auth strategy
    question: Can I replace an application auth strategy with a new configuration?
  - id: update-app-auth-strategy
    intent: Update an application auth strategy
    question: Can I rename an application auth strategy or change its display name?
  - id: delete-app-auth-strategy
    intent: Delete an application auth strategy
    question: Can I delete an app auth strategy that's still in use by a portal?
  phrasing_ops: 6
  slug: kong-app-auth-strategies-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to Konnect Developer Portal Application Registrations.
  name: Kong Application Registrations API
  phrasing_intents:
  - id: list-registrations
    intent: List an API portal's application registrations
    question: Which APIs has each developer registered their application for in my portal?
  - id: list-registrations-by-application
    intent: List an application's API registrations
    question: Which APIs is a given application registered for in my portal?
  - id: get-application-registration
    intent: Get one application registration
    question: Is a particular application approved to use an API in my portal?
  - id: update-application-registration
    intent: Approve or reject an application registration
    question: How do I approve an application's request to use an API?
  - id: delete-application-registration
    intent: Revoke an application's API registration
    question: How do I stop an application from accessing an API by revoking its registration?
  phrasing_ops: 5
  slug: kong-application-registrations-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to Konnect Developer Portal Applications.
  name: Kong Applications API
  phrasing_intents:
  - id: get-application-unscoped
    intent: Get an application in any portal
    question: How do I see the configuration of an application that isn't tied to one portal?
  - id: list-applications
    intent: List applications in a portal
    question: Which applications have been created in my portal?
  - id: get-application
    intent: Get an application in a portal
    question: How do I view one application's settings within a specific portal?
  - id: update-application
    intent: Update an application in a portal
    question: How do I change the owner of an application in a portal?
  - id: delete-application
    intent: Delete an application from a portal
    question: How do I remove an application and all its credentials from a portal?
  - id: list-credentials-by-application
    intent: List credentials for an application
    question: Which API keys and DCR credentials does an application hold?
  - id: list-developers-by-application
    intent: List developers who can access an application
    question: Who are the developers allowed to use a particular application?
  phrasing_ops: 7
  slug: kong-applications-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs for managing static assets for Konnect Developer Portals.
  name: Kong Assets API
  phrasing_intents:
  - id: get-portal-asset-favicon
    intent: Get a portal's favicon
    question: What icon appears in the browser tab of my Konnect portal?
  - id: replace-portal-asset-favicon
    intent: Replace a portal's favicon
    question: How do I change the icon shown in the browser tab of my portal?
  - id: get-portal-asset-favicon-raw
    intent: Download a portal's favicon as raw bytes
    question: Can I download the favicon of a portal as raw bytes?
  - id: get-portal-asset-logo
    intent: Get a portal's logo
    question: What logo is displayed on my portal?
  - id: replace-portal-asset-logo
    intent: Replace a portal's logo
    question: How do I change the logo shown on my portal?
  - id: get-portal-asset-logo-raw
    intent: Download a portal's logo as raw bytes
    question: Can I download the portal logo as raw bytes?
  phrasing_ops: 6
  slug: kong-assets-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Auth Settings API from Kong — 8 operation(s) for auth settings.
  name: Kong Auth Settings API
  phrasing_intents:
  - id: get-authentication-settings
    intent: Get the login and team assignment settings
    question: How do users log in to Konnect and how are they assigned to teams?
  - id: update-authentication-settings
    intent: Update the login and team assignment settings
    question: Can I turn off basic auth for Konnect logins?
  - id: get-idp-configuration
    intent: Get the identity provider configuration
    question: What is the issuer and login path of my configured identity provider?
  - id: update-idp-configuration
    intent: Update the identity provider configuration
    question: Can I change the issuer or login path of my identity provider?
  - id: get-team-group-mappings
    intent: List identity provider group to Konnect team mappings
    question: Which identity provider groups map to which Konnect teams?
  - id: patch-team-group-mappings
    intent: Map identity provider groups to Konnect teams
    question: How do I map a Konnect team to an identity provider group?
  - id: update-idp-team-mappings
    intent: Replace Konnect team to identity provider group mappings
    question: How do I replace the Konnect team to identity provider group mappings?
  - id: get-idp-team-mappings
    intent: List identity provider group to team mappings
    question: Which identity provider groups are mapped to Konnect teams?
  phrasing_ops: 17
  slug: kong-auth-settings-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Authentication API from Kong — 1 operation(s) for authentication.
  name: Kong Authentication API
  phrasing_intents:
  - id: authenticate-sso
    intent: Complete SSO login for an organization
    question: How do I finish logging in to Konnect through my organization's identity provider?
  phrasing_ops: 1
  slug: kong-authentication-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Basic-auth credentials API from Kong — 6 operation(s) for basic-auth credentials.
  name: Kong Basic-auth credentials API
  phrasing_intents:
  - id: create-basic-auth-with-consumer
    intent: Create basic auth for a consumer (legacy path)
    question: How do I add a username and password for a consumer on a Konnect workspace?
  - id: delete-basic-auth-with-consumer
    intent: Delete a consumer's basic auth credential
    question: How do I remove a consumer's basic auth password?
  - id: get-basic-auth-with-consumer
    intent: Get basic auth for a consumer (legacy path)
    question: How do I look up a basic auth credential for a consumer on a Konnect workspace?
  - id: list-basic-auth
    intent: List all basic auth credentials
    question: Which basic auth credentials exist across my Konnect control plane?
  - id: get-basic-auth
    intent: Get a basic auth credential
    question: How do I fetch one basic auth credential by ID?
  - id: list-basic-auth-with-consumer
    intent: List basic auth credentials for a consumer
    question: What basic auth credentials does a particular consumer have?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesBasicAuth
    intent: Create basic auth for a consumer (v2 path)
    question: How do I create basic auth for a consumer through the v2 API?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesBasicAuthByBasicAuthId
    intent: Delete a basic auth credential from a control plane
    question: Can I delete a basic auth credential from a Konnect control plane?
  phrasing_ops: 10
  slug: kong-basic-auth-credentials-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Integrations are applications, either Konnect-internal or external, which extend the functionality of the Service Catalog. Install and authorize an integration to discover the resources across your or
  name: Kong Catalog Integrations API
  phrasing_intents:
  - id: list-catalog-integrations
    intent: List catalog integrations
    question: Which built-in integrations can I connect to?
  phrasing_ops: 1
  slug: kong-catalog-integrations-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Resource mappings represent the link between a resource and a service. Once a resource is mapped to a service, a rich view of the resource will be presented on the service page. A resource may be mapp
  name: Kong Catalog Resource Mappings API
  phrasing_intents:
  - id: create-resource-mapping
    intent: Map a catalog resource to a service
    question: How do I map a catalog resource to a Konnect service?
  - id: list-resource-mappings
    intent: List catalog resource mappings
    question: Which catalog resources are mapped to my Konnect services?
  - id: fetch-resource-mapping
    intent: Get a resource mapping
    question: What service is a particular resource mapped to?
  - id: delete-resource-mapping
    intent: Remove a resource mapping
    question: How do I unmap a catalog resource from its service?
  phrasing_ops: 4
  slug: kong-catalog-resource-mappings-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Represents all the services mapped to a specific resource.
  name: Kong Catalog Resource Services API
  phrasing_intents:
  - id: list-catalog-resource-services
    intent: List services a resource is mapped to
    question: Which services is a given resource mapped to?
  phrasing_ops: 1
  slug: kong-catalog-resource-services-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Resources are entities discovered from integration instances and are intended to be mapped to the relevant services in the catalog. Once a resource has been mapped to a service, a rich view of this re
  name: Kong Catalog Resources API
  phrasing_intents:
  - id: update-resource
    intent: Archive a catalog resource
    question: How do I archive a resource in the Konnect catalog?
  - id: list-resources
    intent: List catalog resources
    question: Which resources are available in the Konnect catalog?
  - id: fetch-resource
    intent: Get a catalog resource
    question: How do I look up one catalog resource by ID?
  phrasing_ops: 3
  slug: kong-catalog-resources-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Service API mappings represent the link between Service and API entities. Once an API is mapped to a Service, a rich view of the linked APIs will be presented on the APIs tab of the Catalog Service. S
  name: Kong Catalog Service API Mappings API
  phrasing_intents:
  - id: list-service-mappings-for-api
    intent: List service mappings for an API
    question: Which service mappings are attached to a given API?
  - id: list-catalog-service-api-mappings
    intent: List the APIs mapped to a service
    question: Which APIs are mapped to a given catalog service in Konnect?
  - id: create-catalog-service-api-mapping
    intent: Map an API to a service
    question: How do I attach an API to a service in the catalog?
  - id: get-catalog-service-api-mapping
    intent: Get an API mapping for a service
    question: What does a specific API mapping on a service look like?
  - id: delete-catalog-service-api-mapping
    intent: Delete an API mapping for a service
    question: How do I unmap an API from a service?
  phrasing_ops: 5
  slug: kong-catalog-service-api-mappings-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Represents all the resources mapped to a specific service.
  name: Kong Catalog Service Resources API
  phrasing_intents:
  - id: list-catalog-service-resources
    intent: List resources mapped to a service
    question: Which resources are mapped to a catalog service?
  phrasing_ops: 1
  slug: kong-catalog-service-resources-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Create and maintain a centralized catalog of all services running in your organization. Add custom fields and map resources from across your organization to provide a 360-degree overview of your servi
  name: Kong Catalog Services API
  phrasing_intents:
  - id: create-catalog-service
    intent: Create a service in the catalog
    question: How do I add a new service to the Konnect catalog?
  - id: list-catalog-services
    intent: List services in the catalog
    question: Which services are available in the Konnect catalog?
  - id: fetch-catalog-service
    intent: Get a catalog service
    question: What are the details of one service in the catalog?
  - id: update-catalog-service
    intent: Update a catalog service
    question: Can I rename an existing service in the catalog?
  - id: delete-catalog-service
    intent: Delete a catalog service
    question: How do I remove a service from the Konnect catalog?
  phrasing_ops: 5
  slug: kong-catalog-services-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A certificate object represents a public certificate, and can be optionally paired with the corresponding private key. These objects are used by Kong Gateway to handle SSL/TLS termination for encrypte
  name: Kong Certificates API
  phrasing_intents:
  - id: create-certificate
    intent: Create a certificate for a workspace
    question: How do I upload a TLS certificate to a Konnect workspace?
  - id: delete-certificate
    intent: Delete a certificate from a workspace
    question: How do I remove a TLS certificate from a Konnect workspace?
  - id: get-certificate
    intent: Get a certificate in a workspace
    question: What certificate is stored under a given ID in a Konnect workspace?
  - id: upsert-certificate
    intent: Create or update a certificate in a workspace
    question: How do I replace a certificate in a Konnect workspace?
  - id: list-certificate
    intent: List certificates on a control plane
    question: Which certificates are installed on my Konnect control plane?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesCertificates
    intent: Create a certificate on a control plane
    question: How do I create a certificate on a Konnect control plane?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesCertificatesByCertificateId
    intent: Delete a certificate from a control plane
    question: How do I remove a certificate from a Konnect control plane?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesCertificatesByCertificateId
    intent: Get a certificate on a control plane
    question: What certificate is stored on a Konnect control plane?
  phrasing_ops: 9
  slug: kong-certificates-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Cloud Gateways Resource Quotas API from Kong — 3 operation(s) for cloud gateways resource quotas.
  name: Kong Cloud Gateways Resource Quotas API
  phrasing_intents:
  - id: list-default-resource-quotas
    intent: List default cloud gateway quotas
    question: What are the default resource quotas for cloud gateways?
  - id: list-resource-quotas
    intent: List cloud gateway quotas
    question: Which resource quotas apply to my organization's cloud gateways?
  - id: get-resource-quota
    intent: Get a cloud gateway resource quota
    question: What does one cloud gateway resource quota contain?
  phrasing_ops: 3
  slug: kong-cloud-gateways-resource-quotas-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Config Store Secrets
  name: Kong Config Store Secrets API
  phrasing_intents:
  - id: create-config-store-secret
    intent: Create a secret in a config store
    question: How do I store a secret value in a config store?
  - id: list-config-store-secrets
    intent: List secrets in a config store
    question: What secrets are stored in my config store?
  - id: get-config-store-secret
    intent: Get a config store secret
    question: Can I read the value of a config store secret?
  - id: update-config-store-secret
    intent: Update a config store secret
    question: How do I change the value of a secret in a config store?
  - id: delete-config-store-secret
    intent: Delete a config store secret
    question: How do I remove a secret from a config store?
  phrasing_ops: 5
  slug: kong-config-store-secrets-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Config Stores
  name: Kong Config Stores API
  phrasing_intents:
  - id: list-config-stores
    intent: List config stores on a control plane
    question: Which config stores are available on my Konnect control plane?
  - id: create-config-store
    intent: Create a config store
    question: How do I add a new config store to a control plane?
  - id: get-config-store
    intent: Get a config store
    question: What type and status does a particular config store have?
  - id: update-config-store
    intent: Rename a config store
    question: Can I rename an existing config store?
  - id: delete-config-store
    intent: Delete a config store
    question: How do I remove a config store from a control plane?
  phrasing_ops: 5
  slug: kong-config-stores-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Consumer groups enable the organization and categorization of consumers (users or applications) within an API ecosystem. By grouping consumers together, you eliminate the need to manage them individua
  name: Kong Consumer Groups API
  phrasing_intents:
  - id: create-consumer_group
    intent: Create a consumer group in a workspace
    question: How do I create a consumer group to group consumers together in a Konnect workspace?
  - id: delete-consumer_group
    intent: Delete a consumer group in a workspace
    question: How do I delete a consumer group from a Konnect workspace?
  - id: get-consumer_group
    intent: Get a consumer group in a workspace
    question: What consumers belong to a consumer group in my Konnect workspace?
  - id: upsert-consumer_group
    intent: Create or update a consumer group (legacy endpoint)
    question: How do I create a consumer group using the legacy workspace endpoint by name?
  - id: add-consumer-to-group
    intent: Add a consumer to a consumer group in a workspace
    question: How do I add an existing consumer to a consumer group in a Konnect workspace?
  - id: remove-consumer-from-group
    intent: Remove a consumer from a consumer group in a workspace
    question: How do I take a single consumer out of a consumer group in a Konnect workspace?
  - id: list-consumer_group
    intent: List consumer groups in a Konnect control plane
    question: Which consumer groups exist in my Konnect control plane?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesConsumerGroups
    intent: Create a consumer group in a Konnect control plane
    question: How do I create a consumer group in a Konnect control plane?
  phrasing_ops: 15
  slug: kong-consumer-groups-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The consumer object represents a consumer - or a user - of a service. You can either rely on Kong Gateway as the primary datastore, or you can map the consumer list with your database to keep consiste
  name: Kong Consumers API
  phrasing_intents:
  - id: create-consumer
    intent: Create a consumer in a workspace
    question: How do I register a new user as a consumer in a Konnect workspace?
  - id: delete-consumer
    intent: Delete a consumer by ID or username
    question: How do I delete a consumer from a Konnect workspace?
  - id: get-consumer
    intent: Get a consumer by ID or username
    question: How do I look up a consumer's details using its username?
  - id: upsert-consumer
    intent: Create or update a consumer by ID or username
    question: How do I create a consumer if it doesn't exist, or update it if it does?
  - id: list-consumer
    intent: List consumers in a Konnect control plane
    question: Which consumers exist in my Konnect control plane?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesConsumers
    intent: Create a consumer in a Konnect control plane
    question: How do I create a consumer through the Konnect control plane API?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerId
    intent: Delete a consumer in a Konnect control plane
    question: How do I delete a consumer from Konnect control plane?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerId
    intent: Get a consumer in a Konnect control plane
    question: How do I fetch a consumer's record from Konnect control plane?
  phrasing_ops: 13
  slug: kong-consumers-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Control Plane Groups API from Kong — 5 operation(s) for control plane groups.
  name: Kong Control Plane Groups API
  phrasing_intents:
  - id: get-control-planes-id-group-member-status
    intent: Check a control plane's group membership status
    question: Is a particular control plane a member of a group?
  - id: get-control-planes-id-group-memberships
    intent: List the members of a control plane group
    question: Which control planes belong to a given group?
  - id: put-control-planes-id-group-memberships
    intent: Replace a control plane group's members
    question: How do I replace every member of a control plane group at once?
  - id: post-control-planes-id-group-memberships-add
    intent: Add members to a control plane group
    question: How do I add new control planes to a group?
  - id: post-control-planes-id-group-memberships-remove
    intent: Remove members from a control plane group
    question: How do I take control planes out of a group?
  - id: get-control-planes-id-group-status
    intent: Get a control plane group's status and conflicts
    question: What is the current status of a control plane group?
  phrasing_ops: 6
  slug: kong-control-plane-groups-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Control Planes API from Kong — 2 operation(s) for control planes.
  name: Kong Control Planes API
  phrasing_intents:
  - id: list-control-planes
    intent: List Konnect control planes
    question: Which Konnect control planes exist in my organization?
  - id: create-control-plane
    intent: Create a Konnect control plane
    question: How do I create a control plane for my Konnect organization?
  - id: get-control-plane
    intent: Get a Konnect control plane
    question: What are the details of one Konnect control plane?
  - id: update-control-plane
    intent: Update a Konnect control plane
    question: Can I rename or change the description of an existing control plane?
  - id: delete-control-plane
    intent: Delete a Konnect control plane
    question: How do I delete a Konnect control plane?
  phrasing_ops: 5
  slug: kong-control-planes-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Several criteria templates are provided to help ensure your services adhere to industry best practices. A criteria template is a collection of criteria grouped together to target various categories. C
  name: Kong Criteria Templates API
  phrasing_intents:
  - id: list-criteria-templates
    intent: List criteria templates
    question: Which criteria templates are available for filtering Konnect entities?
  phrasing_ops: 1
  slug: kong-criteria-templates-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Custom Domains API from Kong — 3 operation(s) for custom domains.
  name: Kong Custom Domains API
  phrasing_intents:
  - id: list-custom-domains
    intent: List custom domains
    question: Which custom domains are configured for my Konnect organization?
  - id: create-custom-domains
    intent: Create a custom domain
    question: How do I add a custom domain to a control-plane?
  - id: get-custom-domain
    intent: Get a custom domain
    question: What are the settings of one custom domain?
  - id: delete-custom-domain
    intent: Delete a custom domain
    question: How do I remove a custom domain?
  - id: get-custom-domain-online-status
    intent: Check a custom domain's CNAME and SSL status
    question: Is my custom domain's CNAME and SSL setup working?
  phrasing_ops: 5
  slug: kong-custom-domains-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Custom Plugin Schemas
  name: Kong Custom Plugin Schemas API
  phrasing_intents:
  - id: list-plugin-schemas
    intent: List custom plugin schemas on a control plane
    question: Which custom plugin schemas are available on my Konnect control plane?
  - id: create-plugin-schemas
    intent: Upload a custom plugin schema
    question: How do I upload a custom plugin schema to a control plane?
  - id: get-plugin-schema
    intent: Get a custom plugin schema
    question: What does a specific custom plugin schema contain?
  - id: delete-plugin-schemas
    intent: Delete a custom plugin schema
    question: How do I remove a custom plugin schema?
  - id: update-plugin-schemas
    intent: Create or update a custom plugin schema
    question: Can I create a custom plugin schema that doesn't exist yet?
  phrasing_ops: 5
  slug: kong-custom-plugin-schemas-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Dashboards API from Kong — 2 operation(s) for dashboards.
  name: Kong Dashboards API
  phrasing_intents:
  - id: dashboards-list
    intent: List dashboards
    question: Which dashboards does my Konnect account have access to?
  - id: dashboards-create
    intent: Create a dashboard
    question: How do I create a new dashboard from a definition?
  - id: dashboards-get
    intent: Get a dashboard
    question: How do I view the definition of one dashboard?
  - id: dashboards-update
    intent: Replace a dashboard's definition
    question: How do I replace the tiles on an existing dashboard?
  - id: dashboards-delete
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  phrasing_ops: 5
  slug: kong-dashboards-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Data-Plane Group Configurations API from Kong — 2 operation(s) for data-plane group configurations.
  name: Kong Data-Plane Group Configurations API
  phrasing_intents:
  - id: list-configurations
    intent: List cloud gateway configurations
    question: Which cloud gateway configurations exist across my control planes?
  - id: create-configuration
    intent: Create or replace a cloud gateway configuration
    question: How do I deploy a new configuration to a control plane?
  - id: get-configuration
    intent: Get a cloud gateway configuration
    question: What does a specific cloud gateway configuration contain?
  phrasing_ops: 3
  slug: kong-data-plane-group-configurations-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Dynamic Client Registration Providers are configurations representing an external Identity Provider whose clients (i.e. Applications) Konnect will be authorized to manage. For instance, they will be a
  name: Kong DCR Providers API
  phrasing_intents:
  - id: create-dcr-provider
    intent: Create a DCR provider
    question: How do I create a new DCR provider?
  - id: list-dcr-providers
    intent: List Dynamic Client Registration providers
    question: Which Dynamic Client Registration providers are configured in Konnect?
  - id: get-dcr-provider
    intent: Get a Dynamic Client Registration provider
    question: What issuer and configuration does a DCR provider have?
  - id: update-dcr-provider
    intent: Update a Dynamic Client Registration provider
    question: How do I rename a Dynamic Client Registration provider?
  - id: delete-dcr-provider
    intent: Delete a Dynamic Client Registration provider
    question: How do I remove a Dynamic Client Registration provider?
  - id: verify-dcr-provider
    intent: Verify a Dynamic Client Registration provider
    question: Is my Dynamic Client Registration provider configured correctly?
  phrasing_ops: 6
  slug: kong-dcr-providers-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Degraphql_routes API from Kong — 4 operation(s) for degraphql_routes.
  name: Kong Degraphql_routes API
  phrasing_intents:
  - id: list-degraphql_route
    intent: List all GraphQL routes on a control plane
    question: Which GraphQL routes are defined across my Konnect control plane?
  - id: get-degraphql_route
    intent: Get a GraphQL route by ID
    question: How do I look up a GraphQL route by its ID?
  - id: list-degraphql_route-with-service
    intent: List GraphQL routes on a service
    question: What GraphQL routes are attached to a given service?
  - id: create-degraphql_route-with-service
    intent: Create a GraphQL route on a service
    question: How do I add a GraphQL route to an existing service?
  - id: delete-degraphql_route-with-service
    intent: Delete a GraphQL route from a service
    question: How do I remove a GraphQL route from a service?
  - id: get-degraphql_route-with-service
    intent: Get a GraphQL route on a service
    question: How do I read one GraphQL route attached to a service?
  - id: upsert-degraphql_route-with-service
    intent: Create or update a GraphQL route on a service
    question: Can I create a GraphQL route on a service if it doesn't exist yet?
  phrasing_ops: 7
  slug: kong-degraphql-routes-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: DP Certificates
  name: Kong DP Certificates API
  phrasing_intents:
  - id: list-dp-client-certificates
    intent: List pinned dataplane client certificates
    question: Which dataplane client certificates are pinned to my control plane?
  - id: create-dataplane-certificate
    intent: Pin a new dataplane client certificate
    question: How do I pin a new client certificate so dataplanes can connect to my control plane?
  - id: get-dataplane-certificate
    intent: Get a pinned dataplane client certificate
    question: What certificate and key does a specific pinned dataplane certificate use?
  - id: update-dataplane-certificate
    intent: Replace a pinned dataplane client certificate
    question: How do I rotate the certificate on a dataplane client certificate I already pinned?
  - id: delete-dataplane-certificate
    intent: Unpin a dataplane client certificate
    question: What happens to dataplanes that use a certificate I unpin?
  phrasing_ops: 5
  slug: kong-dp-certificates-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: DP Nodes
  name: Kong DP Nodes API
  phrasing_intents:
  - id: get-expected-config-hash
    intent: Get the expected config hash of a control plane
    question: How do I check whether my data plane nodes are in sync with the control plane?
  - id: list-dataplane-nodes
    intent: List data plane nodes connected to a control plane
    question: Which data plane nodes are connected to my Konnect control plane?
  - id: get-nodes-node_id
    intent: Get one data plane node record
    question: What metadata is stored for a specific data plane node?
  - id: delete-nodes-node_id
    intent: Remove a data plane node record
    question: How do I remove a data plane node record from a control plane?
  - id: get-nodes-eol
    intent: List data plane nodes nearing end of life
    question: Which data plane nodes on my control plane are running end-of-life versions?
  phrasing_ops: 5
  slug: kong-dp-nodes-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A backend cluster is an abstraction of a real Kafka cluster. It stores the connection and configuration details required for Kong Event Gateway to proxy traffic to Kafka. Multiple Kafka clusters can b
  name: Kong Event Gateway Backend Clusters API
  phrasing_intents:
  - id: list-event-gateway-backend-clusters
    intent: List backend clusters of an event gateway
    question: Which Kafka clusters is my event gateway connected to?
  - id: create-event-gateway-backend-cluster
    intent: Create a backend cluster for an event gateway
    question: How do I connect an external Kafka cluster to an event gateway?
  - id: get-event-gateway-backend-cluster
    intent: Get one backend cluster of an event gateway
    question: What bootstrap servers and TLS settings does a specific backend cluster use?
  - id: update-event-gateway-backend-cluster
    intent: Update an existing backend cluster
    question: Can I change the bootstrap servers of a backend cluster already on an event gateway?
  - id: delete-event-gateway-backend-cluster
    intent: Delete a backend cluster from an event gateway
    question: How do I disconnect a Kafka cluster from an event gateway by removing its backend cluster?
  phrasing_ops: 5
  slug: kong-event-gateway-backend-clusters-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: DataPlane certificates control how your running Event Gateway instances connect to the Control Plane
  name: Kong Event Gateway DataPlane Certificates API
  phrasing_intents:
  - id: list-event-gateway-data-plane-certificates
    intent: List an event gateway's data-plane certificates
    question: Which certificates are trusted by my event gateway?
  - id: create-event-gateway-data-plane-certificate
    intent: Add a data-plane certificate to an event gateway
    question: How do I trust a new data-plane certificate with an event gateway?
  - id: get-event-gateway-data-plane-certificate
    intent: Get an event gateway data-plane certificate
    question: What certificate and key does a specific data-plane certificate use?
  - id: update-event-gateway-data-plane-certificate
    intent: Replace an event gateway data-plane certificate
    question: Can I rotate the certificate on an event gateway's data-plane certificate?
  - id: delete-event-gateway-data-plane-certificate
    intent: Revoke an event gateway data-plane certificate
    question: How do I stop a data-plane certificate from trusting an event gateway?
  phrasing_ops: 5
  slug: kong-event-gateway-dataplane-certificates-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Policies control how Kafka protocol traffic is modified between the client and the backend cluster. Listener policies are routing policies that pass traffic to the virtual cluster.
  name: Kong Event Gateway Listener Policies API
  phrasing_intents:
  - id: list-event-gateway-listener-policies
    intent: List policies on an event gateway listener
    question: Which policies are attached to my event gateway listener?
  - id: create-event-gateway-listener-policy
    intent: Add a policy to an event gateway listener
    question: How do I add a new policy to an event gateway listener?
  - id: get-event-gateway-listener-policy
    intent: Get a policy on an event gateway listener
    question: What type and settings does one policy on my event gateway listener have?
  - id: update-event-gateway-listener-policy
    intent: Replace a policy on an event gateway listener
    question: How do I overwrite an existing policy on an event gateway listener?
  - id: patch-event-gateway-listener-policy
    intent: Change a listener policy's name or enabled state
    question: How do I rename a policy on an event gateway listener?
  - id: delete-event-gateway-listener-policy
    intent: Delete a policy from an event gateway listener
    question: How do I remove a policy from an event gateway listener?
  - id: move-event-gateway-listener-policy
    intent: Reorder a policy on an event gateway listener
    question: How do I move a policy to a different position in an event gateway listener's chain?
  - id: get-event-gateway-listener-policy-chain
    intent: Get the policy chain of an event gateway listener
    question: In what order do policies execute on my event gateway listener?
  phrasing_ops: 9
  slug: kong-event-gateway-listener-policies-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A listener represents hostname-port or IP-port combinations that connect to TCP sockets. Listeners need at least as many ports as backend brokers if you use port mapping in a Forward to Virtual Cluste
  name: Kong Event Gateway Listeners API
  phrasing_intents:
  - id: list-event-gateway-listeners
    intent: List listeners on an event gateway
    question: Which addresses and ports is my event gateway listening on?
  - id: create-event-gateway-listener
    intent: Create an event gateway listener
    question: How do I make an event gateway listen on a port?
  - id: get-event-gateway-listener
    intent: Get an event gateway listener
    question: What addresses and ports is a specific event gateway listener bound to?
  - id: update-event-gateway-listener
    intent: Update an event gateway listener
    question: Can I change the ports an event gateway listener listens on?
  - id: delete-event-gateway-listener
    intent: Delete an event gateway listener
    question: How do I stop an event gateway listener from accepting traffic?
  phrasing_ops: 5
  slug: kong-event-gateway-listeners-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Event Gateway Nodes API from Kong — 4 operation(s) for event gateway nodes.
  name: Kong Event Gateway Nodes API
  phrasing_intents:
  - id: list-event-gateway-nodes
    intent: List nodes of an event gateway
    question: Which nodes are attached to my event gateway?
  - id: get-event-gateway-node
    intent: Get one event gateway node
    question: What are the details of a specific event gateway node?
  - id: list-event-gateway-node-errors
    intent: List errors on an event gateway node
    question: Which errors has a particular event gateway node reported?
  - id: get-event-gateway-node-status
    intent: Get the status of an event gateway node
    question: Is a specific event gateway node up and running?
  phrasing_ops: 4
  slug: kong-event-gateway-nodes-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Configure a schema registry that can be used to validate payloads when producing/consuming messages
  name: Kong Event Gateway Schema Registries API
  phrasing_intents:
  - id: list-event-gateway-schema-registries
    intent: List schema registries on an event gateway
    question: Which schema registries are attached to my event gateway?
  - id: create-event-gateway-schema-registry
    intent: Create a schema registry on an event gateway
    question: How do I add a schema registry to an event gateway?
  - id: get-event-gateway-schema-registry
    intent: Get a schema registry on an event gateway
    question: What are the details of one schema registry on an event gateway?
  - id: update-event-gateway-schema-registry
    intent: Update a schema registry on an event gateway
    question: How do I rename or change an existing schema registry on an event gateway?
  - id: delete-event-gateway-schema-registry
    intent: Delete a schema registry from an event gateway
    question: How do I remove a schema registry from an event gateway?
  phrasing_ops: 5
  slug: kong-event-gateway-schema-registries-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Static Keys are used by the Encrypt and Decrypt policies to encrypt data at rest
  name: Kong Event Gateway Static Keys API
  phrasing_intents:
  - id: list-event-gateway-static-keys
    intent: List static keys on an event gateway
    question: Which static keys are configured on my event gateway?
  - id: create-event-gateway-static-key
    intent: Create a static key for an event gateway
    question: How do I generate a new static key for an event gateway?
  - id: get-event-gateway-static-key
    intent: Get one static key on an event gateway
    question: What are the details of a specific static key on my event gateway?
  - id: delete-event-gateway-static-key
    intent: Delete a static key from an event gateway
    question: How do I remove a static key from an event gateway?
  phrasing_ops: 4
  slug: kong-event-gateway-static-keys-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A TLS trust bundle defines a set of trusted certificate authorities (CAs) used for client certificate verification during mutual TLS (mTLS). Trust bundles are referenced by TLS listener policies to de
  name: Kong Event Gateway TLS Trust Bundles API
  phrasing_intents:
  - id: list-event-gateway-tls-trust-bundles
    intent: List TLS trust bundles on an event gateway
    question: Which trusted CA certificates are configured on my event gateway?
  - id: create-event-gateway-tls-trust-bundle
    intent: Create a TLS trust bundle for an event gateway
    question: How do I add trusted CA certificates to an event gateway?
  - id: get-event-gateway-tls-trust-bundle
    intent: Get a TLS trust bundle on an event gateway
    question: What certificates are in a particular trust bundle?
  - id: update-event-gateway-tls-trust-bundle
    intent: Update a TLS trust bundle on an event gateway
    question: Can I rotate the certificates in an existing event gateway trust bundle?
  - id: delete-event-gateway-tls-trust-bundle
    intent: Delete a TLS trust bundle from an event gateway
    question: How do I remove a trust bundle from an event gateway?
  phrasing_ops: 5
  slug: kong-event-gateway-tls-trust-bundles-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Consume policies operate on Kafka messages as they are read from a Kafka cluster. Transformations may be applied at consume time, but they are applied once per Consumer. Where possible, transofmration
  name: Kong Event Gateway Virtual Cluster Consume Policies API
  phrasing_intents:
  - id: list-event-gateway-virtual-cluster-consume-policies
    intent: List consume policies on a virtual cluster
    question: Which consume policies are attached to my Event Gateway virtual cluster?
  - id: create-event-gateway-virtual-cluster-consume-policy
    intent: Create a consume policy on a virtual cluster
    question: How do I add a new consume policy to an Event Gateway virtual cluster?
  - id: get-event-gateway-virtual-cluster-consume-policy
    intent: Get a consume policy on a virtual cluster
    question: What condition and labels does a specific consume policy on a virtual cluster have?
  - id: update-event-gateway-virtual-cluster-consume-policy
    intent: Replace a consume policy on a virtual cluster
    question: How do I overwrite an entire consume policy on a virtual cluster?
  - id: patch-event-gateway-virtual-cluster-consume-policy
    intent: Update fields of a consume policy
    question: Can I disable a consume policy on a virtual cluster without deleting it?
  - id: delete-event-gateway-virtual-cluster-consume-policy
    intent: Delete a consume policy on a virtual cluster
    question: How do I remove a consume policy from an Event Gateway virtual cluster?
  - id: move-event-gateway-virtual-cluster-consume-policy
    intent: Reorder a consume policy in the chain
    question: How do I change the order of a consume policy in the virtual cluster chain?
  - id: get-event-gateway-virtual-cluster-consume-policy-chain
    intent: Get the consume policy chain order
    question: In what order are the consume policies executed on my virtual cluster?
  phrasing_ops: 9
  slug: kong-event-gateway-virtual-cluster-consume-policies-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Policies control how Kafka protocol traffic is modified between the client and the backend cluster. Cluster policies are transformation and validation policies that can be applied to Kafka messages.
  name: Kong Event Gateway Virtual Cluster Policies API
  phrasing_intents:
  - id: list-event-gateway-virtual-cluster-cluster-level-policies
    intent: List cluster policies on a virtual cluster
    question: What cluster-level policies are attached to my Event Gateway virtual cluster?
  - id: create-event-gateway-virtual-cluster-cluster-level-policy
    intent: Create a cluster policy on a virtual cluster
    question: How do I add a new cluster-level policy to an Event Gateway virtual cluster?
  - id: get-event-gateway-virtual-cluster-cluster-level-policy
    intent: Get a cluster policy on a virtual cluster
    question: What condition and labels does a specific cluster policy on my virtual cluster have?
  - id: update-event-gateway-virtual-cluster-cluster-level-policy
    intent: Replace a cluster policy on a virtual cluster
    question: How do I overwrite a whole cluster policy on an Event Gateway virtual cluster?
  - id: patch-event-gateway-virtual-cluster-cluster-level-policy
    intent: Partially update a cluster policy on a virtual cluster
    question: Can I change just the condition of a cluster policy on my virtual cluster?
  - id: delete-event-gateway-virtual-cluster-cluster-level-policy
    intent: Delete a cluster policy from a virtual cluster
    question: How do I remove a cluster-level policy from an Event Gateway virtual cluster?
  - id: move-event-gateway-virtual-cluster-cluster-level-policy
    intent: Reorder a cluster policy on a virtual cluster
    question: How do I change the execution order of a cluster policy on an Event Gateway virtual cluster?
  - id: get-event-gateway-virtual-cluster-cluster-level-policy-chain
    intent: Get the cluster policy chain of a virtual cluster
    question: In what order do the cluster policies on my virtual cluster run?
  phrasing_ops: 9
  slug: kong-event-gateway-virtual-cluster-policies-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Produce policies operate on Kafka messages before they are written to the Kafka cluster. Where possible, apply transformations to the data using produce policies rather than consume policies for maxim
  name: Kong Event Gateway Virtual Cluster Produce Policies API
  phrasing_intents:
  - id: list-event-gateway-virtual-cluster-produce-policies
    intent: List produce policies on a virtual cluster
    question: Which produce policies are configured on my event gateway virtual cluster?
  - id: create-event-gateway-virtual-cluster-produce-policy
    intent: Create a produce policy on a virtual cluster
    question: How do I add a new produce policy to an event gateway virtual cluster?
  - id: get-event-gateway-virtual-cluster-produce-policy
    intent: Get a produce policy on a virtual cluster
    question: What condition and labels does a produce policy on my virtual cluster have?
  - id: update-event-gateway-virtual-cluster-produce-policy
    intent: Replace a produce policy on a virtual cluster
    question: How do I overwrite a produce policy on a virtual cluster with a new condition?
  - id: patch-event-gateway-virtual-cluster-produce-policy
    intent: Change a produce policy on a virtual cluster
    question: Can I disable a produce policy on a virtual cluster without deleting it?
  - id: delete-event-gateway-virtual-cluster-produce-policy
    intent: Delete a produce policy on a virtual cluster
    question: How do I remove a produce policy from an event gateway virtual cluster?
  - id: move-event-gateway-virtual-cluster-produce-policy
    intent: Reorder a produce policy on a virtual cluster
    question: How do I move a produce policy to a different position in the chain?
  - id: get-event-gateway-virtual-cluster-produce-policy-chain
    intent: Get the produce policy chain of a virtual cluster
    question: In what order are the produce policies executed on my virtual cluster?
  phrasing_ops: 9
  slug: kong-event-gateway-virtual-cluster-produce-policies-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Virtual clusters are the primary way clients interact with the Event Gateway proxy. They allow you to isolate clients from each other when connecting to the same backend cluster, and provide each clie
  name: Kong Event Gateway Virtual Clusters API
  phrasing_intents:
  - id: list-event-gateway-virtual-clusters
    intent: List virtual clusters on an Event Gateway
    question: Which virtual clusters exist on my Event Gateway?
  - id: create-event-gateway-virtual-cluster
    intent: Create a virtual cluster on an Event Gateway
    question: How do I create a virtual cluster that routes to a backend cluster?
  - id: get-event-gateway-virtual-cluster
    intent: Get one virtual cluster on an Event Gateway
    question: What backend and ACL mode does a specific virtual cluster use?
  - id: update-event-gateway-virtual-cluster
    intent: Update a virtual cluster on an Event Gateway
    question: Can I rename an existing virtual cluster or change its backend?
  - id: delete-event-gateway-virtual-cluster
    intent: Delete a virtual cluster on an Event Gateway
    question: How do I delete a virtual cluster from an Event Gateway?
  phrasing_ops: 5
  slug: kong-event-gateway-virtual-clusters-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Create an Event Gateway Control Plane, used to store Event Gateway configuration
  name: Kong Event Gateways API
  phrasing_intents:
  - id: list-event-gateways
    intent: List event gateways
    question: Which event gateways exist in my Konnect organization?
  - id: create-event-gateway
    intent: Create an event gateway
    question: How do I create a new event gateway?
  - id: get-event-gateway
    intent: Get an event gateway
    question: What is the minimum runtime version of a given event gateway?
  - id: update-event-gateway
    intent: Replace an event gateway's settings
    question: How do I overwrite an event gateway's name and description?
  - id: patch-event-gateway
    intent: Partially update an event gateway
    question: Can I change just the description of an event gateway?
  - id: delete-event-gateway
    intent: Delete an event gateway
    question: How do I delete an event gateway?
  phrasing_ops: 6
  slug: kong-event-gateways-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The GraphQL Cost Decorations API from Kong — 4 operation(s) for graphql cost decorations.
  name: Kong GraphQL Cost Decorations API
  phrasing_intents:
  - id: list-graphql-rate-limiting-advanced-cost
    intent: List all GraphQL cost decorations
    question: Which cost decorations apply to my GraphQL rate limiting?
  - id: get-graphql-rate-limiting-advanced-cost
    intent: Get a GraphQL cost decoration
    question: What type path and constants does a GraphQL cost decoration use?
  - id: list-graphql-rate-limiting-advanced-cost-with-service
    intent: List cost decorations on a service
    question: Which cost decorations are attached to a particular service?
  - id: create-graphql-rate-limiting-advanced-cost-with-service
    intent: Add a cost decoration to a service
    question: How do I add a cost decoration that multiplies arguments to a service?
  - id: delete-graphql-rate-limiting-advanced-cost-with-service
    intent: Delete a service cost decoration
    question: How do I remove a cost decoration from a service?
  - id: get-graphql-rate-limiting-advanced-cost-with-service
    intent: Get a service's cost decoration
    question: What arguments and constants does a service's cost decoration use?
  - id: upsert-graphql-rate-limiting-advanced-cost-with-service
    intent: Create or update a service cost decoration
    question: Can I update an existing cost decoration on a service?
  phrasing_ops: 7
  slug: kong-graphql-cost-decorations-api
- baseURL_template: '{protocol}://{hostname}:{port}{path}'
  baseurl_source: spec_template
  description: Group routes
  name: Kong Groups API
  phrasing_intents:
  - id: create-group
    intent: Create a group
    question: How do I create a new group to organize my RBAC roles?
  - id: delete-group
    intent: Delete a group
    question: How do I delete a group?
  - id: get-group
    intent: Get a group
    question: What roles are assigned to a particular group?
  - id: upsert-group
    intent: Create or update a group by ID
    question: How do I create or overwrite a Kong group when I already know the ID I want to use?
  - id: delete-groups-group_id_or_name-roles
    intent: Remove a role from a group
    question: How do I revoke a role from a group?
  - id: create-groups-group_id_or_name-roles
    intent: Assign roles to a group
    question: How do I assign an RBAC role to a group?
  phrasing_ops: 6
  slug: kong-groups-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The HMAC-auth credentials API from Kong — 6 operation(s) for hmac-auth credentials.
  name: Kong HMAC-auth credentials API
  phrasing_intents:
  - id: create-hmac-auth-with-consumer
    intent: Create HMAC credentials for a consumer
    question: How do I generate a new HMAC key for a Kong Gateway consumer?
  - id: delete-hmac-auth-with-consumer
    intent: Delete HMAC credentials for a consumer
    question: How do I revoke a consumer's HMAC key?
  - id: get-hmac-auth-with-consumer
    intent: Get HMAC credentials for a consumer
    question: What secret is stored on a consumer's HMAC credential?
  - id: list-hmac-auth-with-consumer
    intent: List HMAC credentials for a consumer
    question: Which HMAC credentials belong to a particular consumer?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesHmacAuth
    intent: Create HMAC credentials for a consumer (v2)
    question: Can I create HMAC credentials for a consumer through the v2 API?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesHmacAuthByHMACAuthId
    intent: Delete a HMAC credential for a consumer
    question: How do I remove the HMAC key from a Consumer?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesHmacAuthByHMACAuthId
    intent: Look up a HMAC credential for a consumer
    question: What is the HMAC key and secret for a Consumer's HMAC credential?
  - id: upsert-hmac-auth-with-consumer
    intent: Create or update a consumer HMAC credential
    question: Can I create a HMAC credential for a consumer if it doesn't exist yet?
  phrasing_ops: 10
  slug: kong-hmac-auth-credentials-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Impersonation Settings API from Kong — 1 operation(s) for impersonation settings.
  name: Kong Impersonation Settings API
  phrasing_intents:
  - id: get-impersonation-settings
    intent: Get the organization's impersonation settings
    question: Is user impersonation allowed in my organization?
  - id: update-impersonation-settings
    intent: Turn user impersonation on or off
    question: How do I allow or disallow user impersonation in Konnect?
  phrasing_ops: 2
  slug: kong-impersonation-settings-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A integration instance may need to be provided with an auth config before authorizing the instance. Typically an auth config will be required when authorizing against a integration which is hosted wit
  name: Kong Integration Instance Auth Config API
  phrasing_intents:
  - id: get-integration-instance-auth-config
    intent: Get an integration instance's auth config
    question: What authentication configuration is set on a Konnect integration instance?
  - id: upsert-integration-instance-auth-config
    intent: Set an integration instance's auth config
    question: How do I set the authentication configuration on an integration instance?
  - id: delete-integration-instance-auth-config
    intent: Delete an integration instance's auth config
    question: Can I clear the authentication configuration from an integration instance?
  phrasing_ops: 3
  slug: kong-integration-instance-auth-config-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: 'Represents the credentials use to authorize an integration instance. You will want to configure the integration instance settings and authorization configuration before authorizing the instance. This '
  name: Kong Integration Instance Auth Credentials API
  phrasing_intents:
  - id: create-integration-instance-auth-credential
    intent: Create an auth credential for an integration instance
    question: How do I create an auth credential for an integration instance?
  - id: get-integration-instance-auth-credential
    intent: Get an integration instance's auth credential
    question: What credentials does an integration instance use to authenticate?
  - id: delete-integration-instance-auth-credential
    intent: Delete an integration instance's auth credential
    question: How do I remove the auth credential from an integration instance?
  phrasing_ops: 3
  slug: kong-integration-instance-auth-credentials-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: An integration instance represents a specific account of the integration which contains the resources used to manage and support your services. Some integrations provide configuration options to custo
  name: Kong Integration Instances API
  phrasing_intents:
  - id: create-integration-instance
    intent: Create an integration instance
    question: How do I create an integration instance for a new integration type?
  - id: list-integration-instances
    intent: List integration instances
    question: Which integration instances are configured in Konnect?
  - id: fetch-integration-instance
    intent: Get an integration instance
    question: What config does a particular integration instance have?
  - id: update-integration-instance
    intent: Update an integration instance
    question: How do I change the config of an existing integration instance?
  - id: delete-integration-instance
    intent: Delete an integration instance
    question: Can I remove a Konnect integration instance I no longer use?
  phrasing_ops: 5
  slug: kong-integration-instances-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Invites API from Kong — 1 operation(s) for invites.
  name: Kong Invites API
  phrasing_intents:
  - id: invite-user
    intent: Invite a user to Konnect
    question: How do I invite a new user to my Konnect organization?
  phrasing_ops: 1
  slug: kong-invites-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A key object holds a representation of asymmetric keys in various formats. When Kong Gateway or a Kong plugin requires a specific public or private key to perform certain operations, it can use this e
  name: Kong Keys API
  phrasing_intents:
  - id: create-key
    intent: Create a key in a workspace
    question: How do I create a new public key in a Konnect workspace?
  - id: delete-key
    intent: Delete a key from a workspace
    question: How do I delete a key from a workspace by name?
  - id: get-key
    intent: Get a key by ID or name
    question: How do I look up a key in a workspace by its name?
  - id: upsert-key
    intent: Create or update a key by name in a workspace
    question: How do I add or replace a JWT signing key by its name in Konnect?
  - id: list-key-with-key-set
    intent: List keys in a key set
    question: Which keys belong to a particular key set?
  - id: create-key-with-key-set
    intent: Create a key in a key set
    question: How do I add a new key to an existing key set?
  - id: delete-key-with-key-set
    intent: Delete a key from a key set
    question: How do I delete a key from a key set?
  - id: get-key-with-key-set
    intent: Get a key from a key set
    question: How do I fetch a key from a key set by its ID?
  phrasing_ops: 14
  slug: kong-keys-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A JSON Web key set. Key sets are the preferred way to expose keys to plugins because they tell the plugin where to look for keys or have a scoping mechanism to restrict plugins to specific keys.
  name: Kong KeySets API
  phrasing_intents:
  - id: create-key-set
    intent: Create a key set in a workspace
    question: How do I create a key set to group API keys in a Konnect workspace?
  - id: delete-key-set
    intent: Delete a key set by name or ID
    question: How do I delete a key set from a workspace?
  - id: get-key-set
    intent: Get a key set by name or ID
    question: How do I look up a key set by its name in a workspace?
  - id: upsert-key-set
    intent: Create or update a key set by name or ID
    question: Can I create a key set by name and update it later by the same name?
  - id: list-key-set
    intent: List key sets in a control plane
    question: Which key sets exist on my Konnect control plane?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesKeySets
    intent: Create a key set on a control plane
    question: How do I create a key set through the v2 control plane API?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesKeySetsByKeySetId
    intent: Delete a key set by ID on a control plane
    question: How do I delete a key set from a control plane by its ID?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesKeySetsByKeySetId
    intent: Get a key set by ID on a control plane
    question: How do I fetch a key set by its ID on a control plane?
  phrasing_ops: 9
  slug: kong-keysets-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The MCP Servers API from Kong — 9 operation(s) for mcp servers.
  name: Kong MCP Servers API
  phrasing_intents:
  - id: list-mcp-servers-by-control-plane
    intent: List MCP servers on a control plane
    question: Which MCP servers are deployed on a particular Konnect control plane?
  - id: get-mcp-server-by-control-plane
    intent: Get an MCP server on a control plane
    question: What are the details of one MCP server within a control plane context?
  - id: get-mcp-server-code
    intent: Generate Python code for an MCP server
    question: Can I generate Python code for an MCP server from its OpenAPI specs?
  - id: get-mcp-server-kong-entities
    intent: Get Kong entities for an MCP server's gateway
    question: Which Kong routes, services and plugins sit in front of an MCP server's gateway?
  - id: post-mcp-server-status
    intent: Report an MCP server's deployment status
    question: How do I report replica counts and pod status for an MCP server?
  - id: get-mcp-server-signals
    intent: Poll for MCP server signals
    question: How do I fetch signals sent to an MCP server from the control plane?
  - id: list-mcp-server-configs
    intent: List all MCP servers in the organization
    question: What MCP servers exist across my whole Konnect organization?
  - id: create-mcp-server-config
    intent: Create an MCP server
    question: How do I create a new MCP server in Konnect?
  phrasing_ops: 13
  slug: kong-mcp-servers-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Me API from Kong — 2 operation(s) for me.
  name: Kong Me API
  phrasing_intents:
  - id: get-organizations-me
    intent: Get my organization
    question: Which organization does my API token belong to?
  - id: get-users-me
    intent: Get my user account
    question: What are the details of the user account behind my token?
  phrasing_ops: 2
  slug: kong-me-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Metering events are used to track usage of your product or service. Events are processed asynchronously by the meters, so they may not be immediately available for querying.
  name: Kong Metering Events API
  phrasing_intents:
  - id: ingest-metering-events
    intent: Ingest metering events
    question: How do I send metering events to OpenMeter?
  phrasing_ops: 1
  slug: kong-metering-events-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Meters specify how to aggregate events for billing and analytics purposes. Meters can be configured with multiple aggregation methods and groupings. Multiple meters can be created for the same event t
  name: Kong Meters API
  phrasing_intents:
  - id: create-meter
    intent: Create a meter
    question: How do I define a new meter to count usage events?
  - id: list-meters
    intent: List meters
    question: Which meters are defined in my OpenMeter account?
  - id: get-meter
    intent: Get a meter
    question: What aggregation and event type does a specific meter use?
  - id: delete-meter
    intent: Delete a meter
    question: How do I remove a meter I no longer charge on?
  phrasing_ops: 4
  slug: kong-meters-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The MTLS-auth credentials API from Kong — 6 operation(s) for mtls-auth credentials.
  name: Kong MTLS-auth credentials API
  phrasing_intents:
  - id: create-mtls-auth-with-consumer
    intent: Create a mTLS auth credential for a consumer
    question: How do I issue a client certificate for mutual TLS authentication on a Konnect consumer?
  - id: delete-mtls-auth-with-consumer
    intent: Delete a consumer mTLS auth credential
    question: How do I revoke a client certificate credential from a Konnect consumer?
  - id: get-mtls-auth-with-consumer
    intent: Get a consumer mTLS auth credential
    question: How do I look up a client certificate credential for a Konnect consumer?
  - id: list-mtls-auth-with-consumer
    intent: List a consumer's mTLS auth credentials
    question: Which client certificate credentials exist for a Konnect consumer?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesMtlsAuth
    intent: Create a consumer mTLS auth credential (v2)
    question: How do I create a client certificate credential for a Konnect consumer using the v2 API?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesMtlsAuthByMTLSAuthId
    intent: Delete a certificate-authority MTLS credential
    question: How do I remove a certificate-authority MTLS credential from a Consumer?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesMtlsAuthByMTLSAuthId
    intent: Get a certificate-authority MTLS credential
    question: How do I fetch a certificate-authority MTLS credential tied to a Consumer?
  - id: upsert-mtls-auth-with-consumer
    intent: Create or update a certificate-authority MTLS credential
    question: How do I add a certificate-authority MTLS credential to a Consumer?
  phrasing_ops: 10
  slug: kong-mtls-auth-credentials-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Networks API from Kong — 3 operation(s) for networks.
  name: Kong Networks API
  phrasing_intents:
  - id: list-networks
    intent: List cloud gateway networks
    question: Which cloud gateway networks exist in my Konnect account?
  - id: create-network
    intent: Create a cloud gateway network
    question: How do I create a new network for a cloud gateway provider account?
  - id: get-network
    intent: Get a cloud gateway network
    question: What are the details of one cloud gateway network?
  - id: update-network
    intent: Rename a cloud gateway network
    question: Can I rename an existing cloud gateway network?
  - id: delete-network
    intent: Delete a cloud gateway network
    question: How do I delete a cloud gateway network?
  - id: list-network-configurations
    intent: List configurations that reference a network
    question: Which configurations reference a given cloud gateway network?
  phrasing_ops: 6
  slug: kong-networks-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Operations related to notifications
  name: Kong Notifications API
  phrasing_intents:
  - id: list-user-configurations
    intent: List notification user configurations
    question: Which user configurations are available for Konnect notifications?
  - id: list-event-subscriptions
    intent: List subscriptions for a notification event
    question: Which subscriptions exist for a given notification event?
  - id: create-event-subscription
    intent: Subscribe to a notification event
    question: How do I subscribe to a Konnect notification event?
  - id: get-event-subscription
    intent: Get a notification event subscription
    question: What are the settings of one subscription to a notification event?
  - id: update-event-subscription
    intent: Update a notification event subscription
    question: Can I change the regions, entities or channels of an existing event subscription?
  - id: delete-event-subscription
    intent: Unsubscribe from a notification event
    question: How do I stop receiving notifications for an event?
  - id: list-notifications
    intent: List notifications in the inbox
    question: What notifications have arrived in my Konnect inbox?
  - id: get-notification-details
    intent: Get a notification
    question: What does a specific notification say?
  phrasing_ops: 11
  slug: kong-notifications-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Apps enable you to extend and customize billing and usage workflows by integrating with external systems and services. Apps can automate and enhance your billing ecosystem by supporting capabilities s
  name: Kong OpenMeter Apps API
  phrasing_intents:
  - id: list-apps
    intent: List installed OpenMeter apps
    question: Which OpenMeter apps are installed on my Konnect account?
  - id: get-app
    intent: Get an installed OpenMeter app
    question: What are the details of one installed OpenMeter app?
  phrasing_ops: 2
  slug: kong-openmeter-apps-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Billing manages the billing profiles, currencies, cost bases, and invoices for customers.
  name: Kong OpenMeter Billing API
  phrasing_intents:
  - id: list-billing-profiles
    intent: List billing profiles
    question: Which billing profiles exist for my OpenMeter apps?
  - id: create-billing-profile
    intent: Create a billing profile
    question: How do I set up a new billing profile for an app?
  - id: get-billing-profile
    intent: Get a billing profile
    question: What supplier and workflow does a billing profile use?
  - id: update-billing-profile
    intent: Update a billing profile
    question: Can I change the supplier on an existing billing profile?
  - id: delete-billing-profile
    intent: Delete a billing profile
    question: Which billing profiles can I delete?
  phrasing_ops: 5
  slug: kong-openmeter-billing-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Customers are used to track usage of your product or service. Customers can be individuals or organizations that can subscribe to plans and have access to features.
  name: Kong OpenMeter Customers API
  phrasing_intents:
  - id: create-customer
    intent: Create an OpenMeter customer
    question: How do I create a customer in OpenMeter?
  - id: list-customers
    intent: List OpenMeter customers
    question: Which OpenMeter customers have been created?
  - id: get-customer
    intent: Get an OpenMeter customer
    question: What are the details of a specific OpenMeter customer?
  - id: upsert-customer
    intent: Upsert an OpenMeter customer
    question: How do I create or update a customer in OpenMeter?
  - id: delete-customer
    intent: Delete an OpenMeter customer
    question: How do I delete a customer from OpenMeter?
  - id: get-customer-billing
    intent: Get a customer's billing data
    question: What billing profile and app data does a customer have?
  - id: update-customer-billing
    intent: Update a customer's billing profile
    question: How do I change a customer's billing profile?
  - id: update-customer-billing-app-data
    intent: Update a customer's billing app data
    question: How do I link a customer's account to a billing app?
  phrasing_ops: 10
  slug: kong-openmeter-customers-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Entitlements are used to control access to features for customers.
  name: Kong OpenMeter Entitlements API
  phrasing_intents:
  - id: list-customer-entitlement-access
    intent: List a customer's entitlement access
    question: Which entitlements does a customer have access to?
  phrasing_ops: 1
  slug: kong-openmeter-entitlements-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Subscriptions are used to track usage of your product or service. Subscriptions can be individuals or organizations that can subscribe to plans and have access to features.
  name: Kong OpenMeter Subscriptions API
  phrasing_intents:
  - id: create-subscription
    intent: Create a subscription
    question: How do I sign a customer up for a plan?
  - id: list-subscriptions
    intent: List subscriptions
    question: Which subscriptions are running on my OpenMeter account?
  - id: get-subscription
    intent: Get a subscription
    question: What plan and status does a subscription have?
  - id: cancel-subscription
    intent: Cancel a subscription
    question: How do I end a subscription early?
  - id: change-subscription
    intent: Upgrade, downgrade or switch a subscription
    question: How do I upgrade a customer to a higher plan?
  - id: unschedule-cancelation
    intent: Reschedule a canceled subscription
    question: How do I undo a scheduled subscription cancelation?
  phrasing_ops: 6
  slug: kong-openmeter-subscriptions-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to Konnect Developer Portal Custom Pages.
  name: Kong Pages API
  phrasing_intents:
  - id: create-default-content
    intent: Populate a portal with default pages and snippets
    question: How do I seed a new developer portal with boilerplate pages and snippets?
  - id: list-portal-pages
    intent: List a portal's custom pages
    question: What custom pages have I created in my portal?
  - id: create-portal-page
    intent: Create a custom page in a portal
    question: How do I add a new documentation page to my developer portal?
  - id: get-portal-page
    intent: Get a portal page
    question: What content and visibility does one portal page have?
  - id: update-portal-page
    intent: Update a portal page
    question: How do I change the content of an existing portal page?
  - id: delete-portal-page
    intent: Delete a portal page
    question: How do I remove a page from my developer portal?
  - id: move-portal-pages
    intent: Reorder or re-parent a portal page
    question: How do I move a page to a different parent or change its position in the tree?
  phrasing_ops: 7
  slug: kong-pages-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Partial Links API from Kong — 1 operation(s) for partial links.
  name: Kong Partial Links API
  phrasing_intents:
  - id: list-partial-link
    intent: List plugins linked to a partial
    question: Which plugins are linked to a given partial?
  phrasing_ops: 1
  slug: kong-partial-links-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: 'Some entities in Kong Gateway share common configuration settings that often need to be repeated. For example, multiple plugins that connect to Redis may require the same connection settings. Without '
  name: Kong Partials API
  phrasing_intents:
  - id: create-partial
    intent: Create a partial object in a workspace
    question: How do I create a partial object in a Konnect workspace?
  - id: delete-partial
    intent: Delete a partial object in a workspace
    question: How do I delete a partial object from a workspace?
  - id: get-partial
    intent: Get a partial object in a workspace
    question: How do I read a partial object by its ID in a workspace?
  - id: upsert-partial
    intent: Create or update a partial object in a workspace
    question: How do I create a partial object in a workspace if it doesn't exist?
  - id: list-partial
    intent: List partial objects in a control plane
    question: Which partial objects exist in my Konnect control plane?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesPartials
    intent: Create a partial object in a control plane
    question: How do I create a partial object in a Konnect control plane?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesPartialsByPartialId
    intent: Delete a core partial entity
    question: How do I remove a partial entity from a Konnect control plane?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesPartialsByPartialId
    intent: Get a partial object in a control plane
    question: How do I read a partial object by its ID in a control plane?
  phrasing_ops: 9
  slug: kong-partials-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Personal Access Tokens API from Kong — 3 operation(s) for personal access tokens.
  name: Kong Personal Access Tokens API
  phrasing_intents:
  - id: list-users-personal-access-tokens
    intent: List a user's personal access tokens
    question: Which personal access tokens does a user have?
  - id: create-personal-access-token
    intent: Create a personal access token
    question: How do I generate a personal access token for a user?
  - id: get-personal-access-token-details
    intent: Get a personal access token
    question: What are the details of a personal access token?
  - id: update-personal-access-token-details
    intent: Rename a personal access token
    question: Can I rename a personal access token?
  - id: delete-personal-access-token
    intent: Delete a personal access token
    question: How do I permanently remove a personal access token?
  - id: revoke-personal-access-token
    intent: Revoke a personal access token
    question: How do I revoke a personal access token so it stops working?
  phrasing_ops: 6
  slug: kong-personal-access-tokens-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A plugin entity represents a plugin configuration that will be executed during the HTTP request/response lifecycle. Plugins let you add functionality to services that run behind a Kong Gateway instanc
  name: Kong Plugins API
  slug: kong-plugins-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Portal Audit Logs API from Kong — 3 operation(s) for portal audit logs.
  name: Kong Portal Audit Logs API
  phrasing_intents:
  - id: update-portal-audit-log-replay-job
    intent: Replay audit logs for a date range
    question: How do I resend audit logs for a specific date range?
  - id: get-portal-audit-log-replay-job
    intent: Get the audit log replay job
    question: Is my portal's audit log replay job running?
  - id: update-portal-audit-log-webhook
    intent: Update the audit log webhook
    question: How do I point audit logs at a different destination?
  - id: get-portal-audit-log-webhook
    intent: Get the audit log webhook
    question: Where are audit logs being sent to?
  - id: delete-portal-audit-log-webhook
    intent: Stop sending audit logs to a webhook
    question: How do I stop audit logs going to a webhook?
  - id: get-portal-audit-log-webhook-status
    intent: Check portal audit log webhook status
    question: Is the audit log webhook on my portal currently active?
  phrasing_ops: 6
  slug: kong-portal-audit-logs-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to configuration of Konnect Developer Portal auth settings.
  name: Kong Portal Auth Settings API
  phrasing_intents:
  - id: get-portal-authentication-settings
    intent: Get a portal's developer login settings
    question: How do developers log in to my Konnect portal?
  - id: update-portal-authentication-settings
    intent: Update a portal's developer login settings
    question: Can I turn off basic auth for my portal's developers?
  - id: list-portal-team-group-mappings
    intent: List portal team to IdP group mappings
    question: Which portal teams are mapped to identity provider groups?
  - id: update-portal-team-group-mappings
    intent: Update portal team to IdP group mappings
    question: Can I change which IdP groups map to a portal team?
  - id: get-portal-identity-providers
    intent: List a portal's identity providers
    question: Which SAML or OIDC identity providers are configured for my portal?
  - id: create-portal-identity-provider
    intent: Create an identity provider for a portal
    question: How do I add a new SAML or OIDC identity provider to my portal?
  - id: get-portal-identity-provider
    intent: Get an identity provider's configuration
    question: What are the settings of a specific identity provider on my portal?
  - id: update-portal-identity-provider
    intent: Update an identity provider's configuration
    question: Can I change the login path of an existing identity provider?
  phrasing_ops: 13
  slug: kong-portal-auth-settings-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to configuration of Konnect Developer Portals custom domains.
  name: Kong Portal Custom Domains API
  phrasing_intents:
  - id: get-portal-custom-domain
    intent: Get a portal's custom domain
    question: What custom domain is my portal using?
  - id: create-portal-custom-domain
    intent: Set a portal's custom domain
    question: How do I point my portal at my own domain?
  - id: update-portal-custom-domain
    intent: Enable or disable a portal's custom domain
    question: How do I turn off the custom domain on my portal?
  - id: delete-portal-custom-domain
    intent: Remove a portal's custom domain
    question: How do I stop using a custom domain on my portal?
  phrasing_ops: 4
  slug: kong-portal-custom-domains-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to customization of Konnect Developer Portals.
  name: Kong Portal Customization API
  phrasing_intents:
  - id: get-portal-customization
    intent: Get a portal's customization
    question: What theme and layout are set on my developer portal?
  - id: replace-portal-customization
    intent: Replace a portal's customization
    question: How do I overwrite a portal's theme and CSS in one call?
  - id: update-portal-customization
    intent: Merge changes into a portal's customization
    question: Can I change just the menu of a portal without resending everything?
  phrasing_ops: 3
  slug: kong-portal-customization-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to Konnect Developer Portal developers.
  name: Kong Portal Developers API
  phrasing_intents:
  - id: list-portal-developers
    intent: List developers registered to a portal
    question: Which developers have registered for my Konnect portal?
  - id: get-developer
    intent: Get a portal developer's details
    question: What status and details does one developer in my portal have?
  - id: update-developer
    intent: Approve or revoke a portal developer
    question: Can I approve a developer who is still pending?
  - id: delete-developer
    intent: Delete a portal developer
    question: How do I revoke a developer's access to my portal?
  phrasing_ops: 4
  slug: kong-portal-developers-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to Konnect Developer Portal Emails.
  name: Kong Portal Emails API
  phrasing_intents:
  - id: get-email-config
    intent: Get a portal's email config
    question: What sender name and email does my portal use for its emails?
  - id: create-portal-email-config
    intent: Set up a portal's email config
    question: How do I set the sender name and email for a portal?
  - id: update-portal-email-config
    intent: Update a portal's email config
    question: Can I change the sender name on a portal's emails?
  - id: delete-portal-email-config
    intent: Remove a portal's email config
    question: How do I reset a portal's sender settings to defaults?
  - id: get-email-delivery
    intent: Get a portal's email delivery settings
    question: Is email delivery enabled for my portal?
  - id: update-email-delivery
    intent: Enable or change a portal's email delivery
    question: Can I turn email delivery on for a portal?
  - id: delete-email-delivery
    intent: Disable email delivery for a portal
    question: How do I stop a portal from sending emails?
  - id: list-portal-custom-email-templates
    intent: List a portal's custom email templates
    question: What custom email templates exist for my portal?
  phrasing_ops: 19
  slug: kong-portal-emails-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs to configure Konnect Developer Portal integrations.
  name: Kong Portal Integrations API
  phrasing_intents:
  - id: get-portal-integrations
    intent: Get a portal's analytics integrations
    question: Which analytics integrations are configured on my portal?
  - id: upsert-portal-integrations
    intent: Replace a portal's analytics integrations
    question: How do I overwrite all analytics integrations on a portal at once?
  - id: update-portal-integrations
    intent: Merge analytics integrations into a portal
    question: Can I change just the GA4 settings on a portal without touching the rest?
  phrasing_ops: 3
  slug: kong-portal-integrations-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to Konnect Developer Portal developer team membership.
  name: Kong Portal Team Membership API
  phrasing_intents:
  - id: list-portal-developer-teams
    intent: List a developer's teams in a portal
    question: Which developer teams does a portal developer belong to?
  - id: list-portal-team-developers
    intent: List the developers on a team
    question: Who are the developers on a particular team?
  - id: add-developer-to-portal-team
    intent: Add a developer to a team
    question: How do I give a developer access to a team's roles?
  - id: remove-developer-from-portal-team
    intent: Remove a developer from a team
    question: How do I take a developer off a team?
  phrasing_ops: 4
  slug: kong-portal-team-membership-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to Konnect Developer Portal developer team roles.
  name: Kong Portal Team Roles API
  phrasing_intents:
  - id: list-portal-roles
    intent: List roles teams can be given in a portal
    question: Which roles can I assign to a team in my Konnect portal?
  - id: list-portal-team-roles
    intent: List roles assigned to a portal team
    question: What roles does a particular developer team hold in my portal?
  - id: assign-role-to-portal-teams
    intent: Assign a role to a portal team
    question: How do I give a developer team access to a specific entity in a portal?
  - id: remove-role-from-portal-team
    intent: Remove a role from a portal team
    question: How do I take a role away from a developer team?
  phrasing_ops: 4
  slug: kong-portal-team-roles-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to configuration of Konnect Developer Portal developer teams.
  name: Kong Portal Teams API
  phrasing_intents:
  - id: list-portal-teams
    intent: List developer teams in a portal
    question: Which developer teams exist in my Konnect portal?
  - id: create-portal-team
    intent: Create a developer team
    question: How do I create a team of developers in a portal?
  - id: get-portal-team
    intent: Get a developer team
    question: What are the details of one portal team?
  - id: update-portal-team
    intent: Update a developer team
    question: Can I rename a portal team or change its description?
  - id: delete-portal-team
    intent: Delete a developer team
    question: How do I remove a team from a portal?
  phrasing_ops: 5
  slug: kong-portal-teams-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to configuration of Konnect Developer Portals.
  name: Kong Portals API
  phrasing_intents:
  - id: list-portals
    intent: List developer portals
    question: Which developer portals exist in my organization?
  - id: create-portal
    intent: Create a developer portal
    question: How do I create a new developer portal?
  - id: get-portal
    intent: Get a developer portal's configuration
    question: What visibility and access settings does a portal have?
  - id: update-portal
    intent: Update a developer portal's settings
    question: Can I change a portal's default API visibility?
  - id: delete-portal
    intent: Delete a developer portal
    question: How do I delete a developer portal?
  phrasing_ops: 5
  slug: kong-portals-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to Konnect Portal IP Allow List.
  name: Kong Portals IP Allow List API
  phrasing_intents:
  - id: create-portal-ip-allow-list
    intent: Create an IP allow list for a portal
    question: How do I restrict a portal to certain IP addresses?
  - id: list-portal-ip-allow-list
    intent: List a portal's IP allow list
    question: Which IP addresses are allowed to reach my portal?
  - id: put-portal-ip-allow-list
    intent: Replace a portal's IP allow list
    question: Can I overwrite a portal's IP allow list entirely?
  - id: update-portal-ip-allow-list
    intent: Update a portal's IP allow list
    question: Can I add or remove one IP from a portal's allow list?
  - id: delete-portal-ip-allow-list
    intent: Delete a portal's IP allow list
    question: Can I remove an IP allow list from a portal?
  phrasing_ops: 5
  slug: kong-portals-ip-allow-list-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Private DNS API from Kong — 2 operation(s) for private dns.
  name: Kong Private DNS API
  phrasing_intents:
  - id: list-private-dns
    intent: List private DNS zones on a network
    question: Which private DNS zones are attached to my Konnect network?
  - id: create-private-dns
    intent: Create a private DNS zone on a network
    question: How do I add a private DNS zone to a Konnect network?
  - id: get-private-dns
    intent: Get a private DNS zone on a network
    question: What are the details of one private DNS zone on a network?
  - id: update-private-dns
    intent: Update a private DNS zone on a network
    question: Can I change the settings of a private DNS zone on a network?
  - id: delete-private-dns
    intent: Delete a private DNS zone from a network
    question: How do I remove a private DNS zone from a Konnect network?
  phrasing_ops: 5
  slug: kong-private-dns-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Provider Accounts API from Kong — 2 operation(s) for provider accounts.
  name: Kong Provider Accounts API
  phrasing_intents:
  - id: list-provider-accounts
    intent: List provider accounts
    question: Which provider accounts exist in my Konnect organization?
  - id: get-provider-account
    intent: Get a provider account
    question: How do I look up one provider account by ID?
  phrasing_ops: 2
  slug: kong-provider-accounts-api
- baseURL_template: '{protocol}://{hostname}:{port}{path}'
  baseurl_source: spec_template
  description: The RBACRoleEndpoints API from Kong — 2 operation(s) for rbacroleendpoints.
  name: Kong RBACRoleEndpoints API
  phrasing_intents:
  - id: create-rbac_role_endpoint
    intent: Attach an endpoint permission to an RBAC role
    question: How do I give an RBAC role permission to access an endpoint in Kong?
  - id: delete-rbac_role_endpoint
    intent: Revoke a role's endpoint access
    question: How do I remove an endpoint from a role?
  phrasing_ops: 2
  slug: kong-rbacroleendpoints-api
- baseURL_template: '{protocol}://{hostname}:{port}{path}'
  baseurl_source: spec_template
  description: The RBACRoleEntities API from Kong — 2 operation(s) for rbacroleentities.
  name: Kong RBACRoleEntities API
  phrasing_intents:
  - id: create-rbac_role_entitie
    intent: Grant a role permissions on a specific entity
    question: How do I give an RBAC role permissions on a single entity in Kong?
  - id: delete-rbac_role_entitie
    intent: Revoke a role's entity permission
    question: How do I revoke a role's access to an entity?
  - id: get-rbac_role_entitie
    intent: Get a role's entity permission
    question: What actions does a role have on a given entity?
  phrasing_ops: 3
  slug: kong-rbacroleentities-api
- baseURL_template: '{protocol}://{hostname}:{port}{path}'
  baseurl_source: spec_template
  description: The RBACRoles API from Kong — 2 operation(s) for rbacroles.
  name: Kong RBACRoles API
  phrasing_intents:
  - id: create-rbac_role
    intent: Create a role for RBAC permissions
    question: How do I create a new role for role-based access control?
  - id: delete-rbac_role
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: get-rbac_role
    intent: Get a role's details
    question: What are the details of a particular role?
  - id: upsert-rbac_role
    intent: Create or update an RBAC role by ID
    question: Can I create or overwrite an RBAC role at a specific ID in a Kong workspace?
  phrasing_ops: 4
  slug: kong-rbacroles-api
- baseURL_template: '{protocol}://{hostname}:{port}{path}'
  baseurl_source: spec_template
  description: The RBACUserGroups API from Kong — 2 operation(s) for rbacusergroups.
  name: Kong RBACUserGroups API
  phrasing_intents:
  - id: create-rbac_user_group
    intent: Assign a group to a user
    question: How do I give a user a group in Kong RBAC?
  - id: delete-rbac_user_group
    intent: Remove a group from a user
    question: How do I take a group away from a user?
  phrasing_ops: 2
  slug: kong-rbacusergroups-api
- baseURL_template: '{protocol}://{hostname}:{port}{path}'
  baseurl_source: spec_template
  description: The RBACUserRoles API from Kong — 1 operation(s) for rbacuserroles.
  name: Kong RBACUserRoles API
  phrasing_intents:
  - id: delete-rbac_user_role
    intent: Remove a role from an RBAC user
    question: How do I revoke a role from an RBAC user in a Kong workspace?
  - id: create-rbac_user_role
    intent: Assign a role to an RBAC user
    question: How do I grant an RBAC user a role in a Kong workspace?
  phrasing_ops: 2
  slug: kong-rbacuserroles-api
- baseURL_template: '{protocol}://{hostname}:{port}{path}'
  baseurl_source: spec_template
  description: The RBACUsers API from Kong — 2 operation(s) for rbacusers.
  name: Kong RBACUsers API
  phrasing_intents:
  - id: create-rbac_user
    intent: Create a RBAC user
    question: How do I create a new RBAC user with a token?
  - id: delete-rbac_user
    intent: Delete a RBAC user
    question: How do I delete a RBAC user?
  - id: get-rbac_user
    intent: Get a RBAC user
    question: What are the details of a RBAC user?
  phrasing_ops: 3
  slug: kong-rbacusers-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Resource Availability API from Kong — 1 operation(s) for resource availability.
  name: Kong Resource Availability API
  phrasing_intents:
  - id: get-availability-json
    intent: Get cloud gateway availability
    question: Which cloud providers and regions support Konnect cloud gateways?
  phrasing_ops: 1
  slug: kong-resource-availability-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Resource Configurations API from Kong — 3 operation(s) for resource configurations.
  name: Kong Resource Configurations API
  phrasing_intents:
  - id: list-default-resource-configurations
    intent: List default resource configurations
    question: What default resource configurations apply to all cloud gateways in my organization?
  - id: list-resource-configurations
    intent: List resource configurations
    question: Which resource configurations are defined for my organization's cloud gateways?
  - id: get-resource-configuration
    intent: Get a resource configuration
    question: How do I look up one resource configuration by ID?
  phrasing_ops: 3
  slug: kong-resource-configurations-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Roles API from Kong — 5 operation(s) for roles.
  name: Kong Roles API
  phrasing_intents:
  - id: get-predefined-roles
    intent: List system-managed roles
    question: What built-in roles does Konnect ship with?
  - id: list-team-roles
    intent: List roles assigned to a team
    question: Which roles are assigned to a particular team?
  - id: teams-assign-role
    intent: Assign a role to a team
    question: How do I give a team a role on an entity in a region?
  - id: get-team-role
    intent: Get a role assigned to a team
    question: What role does a team hold?
  - id: teams-remove-role
    intent: Remove a role from a team
    question: How do I take a role away from a team?
  - id: list-user-roles
    intent: List roles assigned to a user
    question: Which roles has a particular user been given?
  - id: users-assign-role
    intent: Assign a role to a user
    question: How do I give a Konnect user a role?
  - id: get-user-role
    intent: Get a role assigned to a user
    question: What role does a user hold?
  phrasing_ops: 9
  slug: kong-roles-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Route entities define rules to match client requests. Each route is associated with a service, and a service may have multiple routes associated to it. Every request matching a given route will be pro
  name: Kong Routes API
  phrasing_intents:
  - id: create-route
    intent: Create a route in a workspace
    question: How do I create a route in a Konnect workspace?
  - id: create-route-RouteExpression
    intent: Create a route with a router expression
    question: Can I create a route using a router expression instead of host and path?
  - id: delete-route
    intent: Delete a route from a workspace
    question: How do I delete a route from a Konnect workspace?
  - id: get-route
    intent: Get a route by ID or name
    question: How do I look up a route by its name in a workspace?
  - id: upsert-route
    intent: Create or update a route in a workspace
    question: How do I create a route in a workspace, or update it if it already exists?
  - id: delete-route-RouteExpression
    intent: Delete a route with a router expression
    question: How do I delete an expression route from a workspace?
  - id: get-route-RouteExpression
    intent: Look up a route by name or ID
    question: How do I find a service route when I know its name instead of its ID?
  - id: upsert-route-RouteExpression
    intent: Create or update a route with a router expression
    question: How do I create an expression route or update it if it exists?
  phrasing_ops: 18
  slug: kong-routes-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Schemas API from Kong — 2 operation(s) for schemas.
  name: Kong Schemas API
  phrasing_intents:
  - id: validate-entity-schema
    intent: Validate a core entity schema
    question: How do I check that a core entity schema is valid?
  - id: fetch-partial-schema
    intent: Get a core entity partial schema
    question: What does a partial schema look like for a core entity?
  phrasing_ops: 2
  slug: kong-schemas-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A scorecard helps you evaluate services based on its criteria. Scorecards help you detect issues, like whether there are services in the catalog that don't have an on-call engineer assigned, or if you
  name: Kong Scorecards API
  phrasing_intents:
  - id: list-catalog-service-scorecards
    intent: List scorecards for a catalog service
    question: Which scorecards target a particular catalog service?
  - id: fetch-catalog-service-scorecard
    intent: Get one scorecard for a catalog service
    question: What does a single scorecard on a catalog service look like?
  - id: list-scorecard-templates
    intent: List scorecard templates
    question: What scorecard templates are available for creating scorecards?
  - id: create-scorecard
    intent: Create a scorecard
    question: How do I create a scorecard from a template?
  - id: list-scorecards
    intent: List scorecards
    question: Which scorecards have been created?
  - id: fetch-scorecard
    intent: Get a scorecard by ID
    question: What are the details of a specific scorecard in Konnect?
  - id: update-scorecard
    intent: Update a scorecard
    question: Can I change the criteria or template of an existing scorecard?
  - id: delete-scorecard
    intent: Delete a scorecard
    question: Can I delete a scorecard I no longer need?
  phrasing_ops: 11
  slug: kong-scorecards-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: 'Service entities are abstractions of your microservice interfaces or formal APIs. For example, a service could be a data transformation microservice or a billing API. <br><br> The main attribute of a '
  name: Kong Services API
  phrasing_intents:
  - id: create-service
    intent: Create a service in a Konnect workspace
    question: How do I add a new upstream service to a Konnect workspace?
  - id: delete-service
    intent: Delete a service in a workspace
    question: How do I remove a service from a Konnect workspace?
  - id: get-service
    intent: Get a service by name or ID in a workspace
    question: How do I look up a service by name in a Konnect workspace?
  - id: upsert-service
    intent: Create or update a service in a workspace
    question: How do I create a service in a Konnect workspace if it doesn't exist yet?
  - id: list-service
    intent: List services in a Konnect control plane
    question: Which services are defined on my Konnect control plane?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesServices
    intent: Create a service on a Konnect control plane
    question: How do I create a service on a Konnect control plane using the v2 API?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesServicesByServiceId
    intent: Delete a service on a Konnect control plane
    question: How do I delete a service from a Konnect control plane?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesServicesByServiceId
    intent: Get a service on a Konnect control plane
    question: How do I fetch one service from a Konnect control plane?
  phrasing_ops: 9
  slug: kong-services-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: APIs related to Konnect Developer Portal Custom Snippets.
  name: Kong Snippets API
  phrasing_intents:
  - id: list-portal-snippets
    intent: List a portal's custom snippets
    question: What custom snippets have I added to my developer portal?
  - id: create-portal-snippet
    intent: Add a custom snippet to a portal
    question: How do I add a custom snippet to my developer portal?
  - id: get-portal-snippet
    intent: Get one portal snippet
    question: What content is in a specific portal snippet?
  - id: update-portal-snippet
    intent: Update a portal snippet
    question: Can I change the content of an existing portal snippet?
  - id: delete-portal-snippet
    intent: Delete a portal snippet
    question: How do I remove a custom snippet from my portal?
  phrasing_ops: 5
  slug: kong-snippets-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: An SNI object represents a many-to-one mapping of hostnames to a certificate. <br><br> A certificate object can have many hostnames associated with it. When Kong Gateway receives an SSL request, it us
  name: Kong SNIs API
  phrasing_intents:
  - id: create-sni
    intent: Create an SNI in a workspace
    question: How do I add a new SNI hostname to a workspace certificate?
  - id: delete-sni
    intent: Delete an SNI from a workspace
    question: How do I remove an SNI from a workspace?
  - id: get-sni
    intent: Get an SNI in a workspace
    question: How do I look up an SNI by name in a workspace?
  - id: upsert-sni
    intent: Create or update an SNI by name
    question: How do I associate an SSL certificate with a hostname using its name rather than ID?
  - id: list-sni-with-certificate
    intent: List SNIs on a certificate
    question: Which SNI hostnames are attached to a certificate?
  - id: create-sni-with-certificate
    intent: Add an SNI to a certificate
    question: How do I attach a new SNI hostname to a certificate?
  - id: delete-sni-with-certificate
    intent: Delete an SNI from a certificate
    question: How do I remove an SNI from a certificate?
  - id: get-sni-with-certificate
    intent: Get an SNI on a certificate
    question: How do I look up one SNI on a certificate?
  phrasing_ops: 14
  slug: kong-snis-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The System Accounts - Access Tokens API from Kong — 2 operation(s) for system accounts - access tokens.
  name: Kong System Accounts - Access Tokens API
  phrasing_intents:
  - id: get-system-account-id-access-tokens
    intent: List a system account's access tokens
    question: Which API access tokens exist for my Konnect system account?
  - id: post-system-accounts-id-access-tokens
    intent: Create an access token for a system account
    question: How do I create an API access token for a Konnect system account?
  - id: get-system-accounts-id-access-tokens-id
    intent: Get one system account access token
    question: What are the details of a specific system account access token?
  - id: patch-system-accounts-id-access-tokens-id
    intent: Rename a system account access token
    question: Can I rename an existing access token on a system account?
  - id: delete-system-accounts-id-access-tokens-id
    intent: Revoke a system account access token
    question: How do I revoke an API token from a Konnect system account?
  phrasing_ops: 5
  slug: kong-system-accounts-access-tokens-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The System Accounts API from Kong — 2 operation(s) for system accounts.
  name: Kong System Accounts API
  phrasing_intents:
  - id: get-system-accounts
    intent: List system accounts
    question: Which system accounts exist in my organization?
  - id: post-system-accounts
    intent: Create a system account
    question: How do I create a system account for an integration?
  - id: get-system-accounts-id
    intent: Get a system account
    question: What are the details of one system account?
  - id: patch-system-accounts-id
    intent: Update a system account
    question: Can I rename an existing system account?
  - id: delete-system-accounts-id
    intent: Delete a system account
    question: How do I delete a system account?
  phrasing_ops: 5
  slug: kong-system-accounts-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The System Accounts - Roles API from Kong — 2 operation(s) for system accounts - roles.
  name: Kong System Accounts - Roles API
  phrasing_intents:
  - id: get-system-accounts-accountId-assigned-roles
    intent: List roles assigned to a system account
    question: Which roles are assigned to a Konnect system account?
  - id: post-system-accounts-accountId-assigned-roles
    intent: Assign a role to a system account
    question: How do I give a system account a new role?
  - id: get-system-account-role
    intent: Get an assigned role on a system account
    question: What does a specific role assigned to a system account grant?
  - id: delete-system-accounts-accountId-assigned-roles-roleId
    intent: Remove a role from a system account
    question: How do I take a role away from a system account?
  phrasing_ops: 4
  slug: kong-system-accounts-roles-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The System Accounts - Team Membership API from Kong — 3 operation(s) for system accounts - team membership.
  name: Kong System Accounts - Team Membership API
  phrasing_intents:
  - id: get-system-accounts-accountId-teams
    intent: List the teams a system account belongs to
    question: Which teams is a given system account a member of?
  - id: get-teams-teamId-system-accounts
    intent: List the system accounts on a team
    question: Who are the system accounts on a particular team?
  - id: post-teams-teamId-system-accounts
    intent: Add a system account to a team
    question: How do I add a system account to a team?
  - id: delete-teams-teamId-system-accounts-accountId
    intent: Remove a system account from a team
    question: How do I take a system account off a team?
  phrasing_ops: 4
  slug: kong-system-accounts-team-membership-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A target is an IP address or hostname with a port that identifies an instance of a backend service. Every upstream can have many targets, and the targets can be dynamically added, modified, or deleted
  name: Kong Targets API
  phrasing_intents:
  - id: create-target-with-upstream
    intent: Add a target to an upstream (legacy)
    question: How do I add a target to an upstream using the legacy path?
  - id: list-targets
    intent: List all targets across a control plane
    question: Which targets exist across my whole Konnect control plane?
  - id: list-target-with-upstream
    intent: List targets for one upstream
    question: What targets are registered on a particular upstream?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesUpstreamsByUpstreamIdForTargetTargets
    intent: Add a target to an upstream
    question: How do I add a server to an upstream load balancer?
  - id: delete-target-with-upstream
    intent: Delete a target from an upstream
    question: How do I remove a target from an upstream?
  - id: get-target-with-upstream
    intent: Get one target on an upstream
    question: How do I look up a single target on an upstream?
  - id: upsert-target-with-upstream
    intent: Create or update a target on an upstream
    question: How do I create a target on an upstream or update it if it already exists?
  phrasing_ops: 7
  slug: kong-targets-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Team Membership API from Kong — 3 operation(s) for team membership.
  name: Kong Team Membership API
  phrasing_intents:
  - id: list-team-users
    intent: List users on a team
    question: Who are the members of a Konnect team?
  - id: add-user-to-team
    intent: Add a user to a team
    question: How do I add a user to a team?
  - id: remove-user-from-team
    intent: Remove a user from a team
    question: How do I remove a user from a team?
  - id: list-user-teams
    intent: List teams a user belongs to
    question: Which teams does a user belong to?
  phrasing_ops: 4
  slug: kong-team-membership-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Teams API from Kong — 2 operation(s) for teams.
  name: Kong Teams API
  phrasing_intents:
  - id: list-teams
    intent: List Konnect teams
    question: Which Konnect teams exist in my organization?
  - id: create-team
    intent: Create a Konnect team
    question: How do I create a new team in Konnect?
  - id: get-team
    intent: Get a Konnect team
    question: What are the details of one Konnect team?
  - id: update-team
    intent: Update a Konnect team
    question: Can I rename an existing Konnect team?
  - id: delete-team
    intent: Delete a Konnect team
    question: How do I delete a team from Konnect?
  phrasing_ops: 5
  slug: kong-teams-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Transit Gateways API from Kong — 2 operation(s) for transit gateways.
  name: Kong Transit Gateways API
  phrasing_intents:
  - id: list-transit-gateways
    intent: List transit gateways in a network
    question: Which transit gateways exist in my Konnect network?
  - id: create-transit-gateway
    intent: Create a transit gateway in a network
    question: How do I add a transit gateway to a Konnect network?
  - id: get-transit-gateway
    intent: Get a transit gateway in a network
    question: What are the details of one transit gateway in a network?
  - id: update-transit-gateway
    intent: Update a transit gateway in a network
    question: Can I change the settings of a transit gateway in a network?
  - id: delete-transit-gateway
    intent: Delete a transit gateway from a network
    question: How do I remove a transit gateway from a Konnect network?
  phrasing_ops: 5
  slug: kong-transit-gateways-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The upstream object represents a virtual hostname and can be used to load balance incoming requests over multiple services (targets). <br><br> An upstream also includes a [health checker](https://deve
  name: Kong Upstreams API
  phrasing_intents:
  - id: create-upstream
    intent: Create an upstream
    question: How do I add a new upstream to a Konnect workspace?
  - id: delete-upstream
    intent: Delete an upstream
    question: How do I remove an upstream from a Konnect workspace?
  - id: get-upstream
    intent: Get an upstream by name or ID
    question: How do I look up an upstream by its name in a Konnect workspace?
  - id: upsert-upstream
    intent: Create or update an upstream
    question: How do I create an upstream if it doesn't exist, or update it if it does?
  - id: list-upstream
    intent: List upstreams in a control plane
    question: Which upstreams exist in my Konnect control plane?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesUpstreams
    intent: Create an upstream in a control plane
    question: How do I create an upstream through the v2 control plane API?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesUpstreamsByUpstreamId
    intent: Delete an upstream
    question: How do I delete an upstream from a Konnect control plane?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesUpstreamsByUpstreamId
    intent: Get an upstream in a control plane
    question: How do I fetch one upstream by ID through the v2 control plane API?
  phrasing_ops: 9
  slug: kong-upstreams-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Users API from Kong — 2 operation(s) for users.
  name: Kong Users API
  phrasing_intents:
  - id: list-users
    intent: List Konnect users
    question: Which users exist in my Konnect organization?
  - id: get-user
    intent: Get a Konnect user
    question: What are the details of one Konnect user?
  - id: update-user
    intent: Update a Konnect user
    question: Can I change a user's full name?
  - id: delete-user
    intent: Delete a Konnect user
    question: How do I remove a user from Konnect?
  phrasing_ops: 4
  slug: kong-users-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: Vault objects are used to configure different vault connectors for [managing secrets](https://developer.konghq.com/gateway/secrets-management/). Configuring a vault lets you reference secrets from oth
  name: Kong Vaults API
  phrasing_intents:
  - id: create-vault
    intent: Create a vault
    question: How do I create a new vault in a Konnect workspace?
  - id: delete-vault
    intent: Delete a vault
    question: How do I delete a vault?
  - id: get-vault
    intent: Get a vault by ID or prefix
    question: Can I look up a vault by its prefix instead of its ID?
  - id: upsert-vault
    intent: Create or update a vault
    question: How do I create a vault or update it in place?
  - id: list-vault
    intent: List all vaults in a control plane
    question: Which vaults exist across my Konnect control plane?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesVaults
    intent: Create a vault via the v2 control plane endpoint
    question: How do I create a vault through the v2 control plane core entities endpoint?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesVaultsByVaultId
    intent: Delete a vault by ID from a control plane
    question: Can I permanently remove a vault from a Konnect control plane using its ID?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesVaultsByVaultId
    intent: Get a vault via the v2 control plane endpoint
    question: Can I fetch a vault by ID through the v2 control plane core entities endpoint?
  phrasing_ops: 9
  slug: kong-vaults-api
- baseURL_template: '{protocol}://{hostname}:{port}{path}'
  baseurl_source: spec_template
  description: 'The workspace object describes the workspace entity, which has an ID and a name. <br><br> Workspaces provide a way to segment Kong Gateway entities. Entities in a workspace are isolated from those in '
  name: Kong Workspaces API
  phrasing_intents:
  - id: create-workspace
    intent: Create a workspace
    question: How do I create a new workspace to isolate my Kong Gateway configuration?
  - id: delete-workspace
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: get-workspace
    intent: Get a workspace
    question: What are the details of a workspace by its name?
  - id: upsert-workspace
    intent: Create or update a workspace
    question: How do I create a workspace or overwrite an existing one by name?
  phrasing_ops: 4
  slug: kong-workspaces-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The ACLs API from Kong — 6 operation(s) for acls.
  name: Kong AC Ls API
  phrasing_intents:
  - id: create-acl-with-consumer
    intent: Create an ACL for a consumer (legacy path)
    question: How do I grant a consumer access to a plugin group using the legacy consumer-acl path?
  - id: delete-acl-with-consumer
    intent: Delete a consumer ACL (legacy path)
    question: How do I revoke a consumer's access to a plugin group using the legacy consumer-acl path?
  - id: get-acl-with-consumer
    intent: Get a consumer ACL (legacy path)
    question: Can I look up an ACL on a consumer through the legacy consumer-acl path?
  - id: list-acl
    intent: List ACLs across the control plane
    question: Which plugin groups are defined across my Konnect control plane?
  - id: get-acl
    intent: Get an ACL by ID
    question: What group and tags does a specific ACL grant access to?
  - id: list-acl-with-consumer
    intent: List ACLs for a consumer
    question: Which plugin groups has a given consumer been granted access to?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesAcls
    intent: Create an ACL for a consumer (v2 path)
    question: How do I grant a consumer access to a plugin group through the v2 consumers-acls path?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesAclsByACLId
    intent: Delete a consumer ACL (v2 path)
    question: How do I revoke a consumer's access to a plugin group through the v2 consumers-acls path?
  phrasing_ops: 10
  slug: kong-acls-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The JWTs API from Kong — 6 operation(s) for jwts.
  name: Kong JW Ts API
  phrasing_intents:
  - id: create-jwt-with-consumer
    intent: Create a JWT for a consumer (legacy path)
    question: How do I create a JWT for a consumer on a Konnect workspace?
  - id: delete-jwt-with-consumer
    intent: Delete a consumer's JWT
    question: How do I revoke a JWT credential from a consumer?
  - id: get-jwt-with-consumer
    intent: Get a consumer's JWT
    question: Can I read the JWT credential a consumer is issued with?
  - id: list-jwt-with-consumer
    intent: List JWTs for a consumer (legacy path)
    question: Which JWTs are configured for a consumer on a Konnect workspace?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesJwt
    intent: Create a JWT for a consumer (v2 path)
    question: How do I create a JWT for a consumer using the v2 API?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesJwtByJWTId
    intent: Delete a JWT in a specific control plane
    question: How do I remove a JWT from one Konnect control plane?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesConsumersByConsumerIdForNestedEntitiesJwtByJWTId
    intent: Get a JWT in a specific control plane
    question: Can I look up a JWT in one Konnect control plane by its ID?
  - id: upsert-jwt-with-consumer
    intent: Create or update a JWT for a consumer (v2 path)
    question: How do I create a JWT for a consumer or update it if it exists on v2?
  phrasing_ops: 10
  slug: kong-jwts-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Apis API from Kong — 2 operation(s) for apis.
  name: Kong APIs API
  phrasing_intents:
  - id: create-api
    intent: Create an API
    question: How do I publish a new API?
  - id: list-apis
    intent: List APIs
    question: Which APIs have I published?
  - id: fetch-api
    intent: Get an API
    question: What version and description does a given API have?
  - id: update-api
    intent: Update an API
    question: Can I change the description of an existing API?
  - id: delete-api
    intent: Delete an API
    question: How do I delete an API?
  phrasing_ops: 5
  slug: kong-apis-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: A CA certificate object represents a trusted certificate authority. These objects are used by Kong Gateway to verify the validity of a client or server certificate.
  name: Kong Cacertificates API
  phrasing_intents:
  - id: create-ca_certificate
    intent: Create a CA certificate
    question: How do I add a new CA certificate to Kong?
  - id: delete-ca_certificate
    intent: Delete a CA certificate (legacy path)
    question: How do I delete a CA certificate on the legacy path?
  - id: get-ca_certificate
    intent: Get a CA certificate (legacy path)
    question: How do I look up a CA certificate by ID on the legacy path?
  - id: upsert-ca_certificate
    intent: Create or update a CA certificate (legacy path)
    question: How do I create a CA certificate on the legacy path?
  - id: list-ca_certificate
    intent: List CA certificates (Konnect v2 path)
    question: Which CA certificates are installed on my Konnect control plane?
  - id: postV2ControlPlanesByControlPlaneIdCoreEntitiesCaCertificates
    intent: Create a CA certificate (Konnect v2 path)
    question: How do I add a CA certificate to Konnect using the v2 path?
  - id: deleteV2ControlPlanesByControlPlaneIdCoreEntitiesCaCertificatesByCACertificateId
    intent: Delete a CA certificate
    question: How do I remove a CA certificate from a control plane?
  - id: getV2ControlPlanesByControlPlaneIdCoreEntitiesCaCertificatesByCACertificateId
    intent: Get a CA certificate (Konnect v2 path)
    question: How do I read a CA certificate on Konnect using the v2 path?
  phrasing_ops: 9
  slug: kong-cacertificates-api
- baseURL: https://global.api.konghq.com
  baseurl_source: declared
  description: The Custom Plugins API from Kong — 2 operation(s) for custom plugins.
  name: Kong Custom Plugins API
  phrasing_intents:
  - id: list-custom-plugin
    intent: List custom plugins on a control plane
    question: Which custom plugins are defined on my Konnect control plane?
  - id: create-custom-plugin
    intent: Create a custom plugin
    question: How do I add a new custom plugin to Konnect?
  - id: delete-custom-plugin
    intent: Delete a custom plugin
    question: How do I remove a custom plugin from Konnect?
  - id: get-custom-plugin
    intent: Get a custom plugin
    question: How do I look up a custom plugin by name or ID?
  - id: upsert-custom-plugin
    intent: Create or replace a custom plugin by ID
    question: How do I create or overwrite a custom plugin at a specific ID on a control plane?
  phrasing_ops: 5
  slug: kong-custom-plugins-api
artifact_total: 1786
asyncapis:
- description: ''
  name: Kong Webhooks
  slug: kong-webhooks
collections:
- collection_type: postman
  name: Kong Enterprise Admin ACLs API
  slug: postman-kong-acls-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Add-Ons API
  slug: postman-kong-add-ons-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API API
  slug: postman-kong-api-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Attributes API
  slug: postman-kong-api-attributes-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Documentation API
  slug: postman-kong-api-documentation-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Image API
  slug: postman-kong-api-image-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Implementation API
  slug: postman-kong-api-implementation-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API-keys API
  slug: postman-kong-api-keys-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Operations API
  slug: postman-kong-api-operations-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Package Documentation API
  slug: postman-kong-api-package-documentation-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Package Image API
  slug: postman-kong-api-package-image-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Package Operations API
  slug: postman-kong-api-package-operations-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Package Specification API
  slug: postman-kong-api-package-specification-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Packages API
  slug: postman-kong-api-packages-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Publication API
  slug: postman-kong-api-publication-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Specification API
  slug: postman-kong-api-specification-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs API Version API
  slug: postman-kong-api-version-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs App Auth Strategies API
  slug: postman-kong-app-auth-strategies-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Application Registrations API
  slug: postman-kong-application-registrations-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Applications API
  slug: postman-kong-applications-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Assets API
  slug: postman-kong-assets-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Auth Settings API
  slug: postman-kong-auth-settings-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Authentication API
  slug: postman-kong-authentication-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Basic-auth credentials API
  slug: postman-kong-basic-auth-credentials-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs CA Certificates API
  slug: postman-kong-ca-certificates-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Catalog Integrations API
  slug: postman-kong-catalog-integrations-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Catalog Resource Mappings API
  slug: postman-kong-catalog-resource-mappings-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Catalog Resource Services API
  slug: postman-kong-catalog-resource-services-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Catalog Resources API
  slug: postman-kong-catalog-resources-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Catalog Service API Mappings API
  slug: postman-kong-catalog-service-api-mappings-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Catalog Service Resources API
  slug: postman-kong-catalog-service-resources-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Catalog Services API
  slug: postman-kong-catalog-services-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Certificates API
  slug: postman-kong-certificates-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Cloud Gateways Resource Quotas API
  slug: postman-kong-cloud-gateways-resource-quotas-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Config Store Secrets API
  slug: postman-kong-config-store-secrets-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Config Stores API
  slug: postman-kong-config-stores-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Consumer Groups API
  slug: postman-kong-consumer-groups-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Consumers API
  slug: postman-kong-consumers-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Control Plane Groups API
  slug: postman-kong-control-plane-groups-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Control Planes API
  slug: postman-kong-control-planes-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Criteria Templates API
  slug: postman-kong-criteria-templates-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Custom Domains API
  slug: postman-kong-custom-domains-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Custom Plugin Schemas API
  slug: postman-kong-custom-plugin-schemas-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs CustomPlugins API
  slug: postman-kong-customplugins-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Dashboards API
  slug: postman-kong-dashboards-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Data-Plane Group Configurations API
  slug: postman-kong-data-plane-group-configurations-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs DCR Providers API
  slug: postman-kong-dcr-providers-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Degraphql_routes API
  slug: postman-kong-degraphql-routes-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs DP Certificates API
  slug: postman-kong-dp-certificates-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs DP Nodes API
  slug: postman-kong-dp-nodes-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway Backend Clusters API
  slug: postman-kong-event-gateway-backend-clusters-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway DataPlane Certificates API
  slug: postman-kong-event-gateway-dataplane-certificates-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway Listener Policies API
  slug: postman-kong-event-gateway-listener-policies-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway Listeners API
  slug: postman-kong-event-gateway-listeners-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway Nodes API
  slug: postman-kong-event-gateway-nodes-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway Schema Registries API
  slug: postman-kong-event-gateway-schema-registries-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway Static Keys API
  slug: postman-kong-event-gateway-static-keys-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway TLS Trust Bundles API
  slug: postman-kong-event-gateway-tls-trust-bundles-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway Virtual Cluster Consume Policies API
  slug: postman-kong-event-gateway-virtual-cluster-consume-policies-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway Virtual Cluster Policies API
  slug: postman-kong-event-gateway-virtual-cluster-policies-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway Virtual Cluster Produce Policies API
  slug: postman-kong-event-gateway-virtual-cluster-produce-policies-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateway Virtual Clusters API
  slug: postman-kong-event-gateway-virtual-clusters-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Event Gateways API
  slug: postman-kong-event-gateways-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs GraphQL Cost Decorations API
  slug: postman-kong-graphql-cost-decorations-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Groups API
  slug: postman-kong-groups-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs HMAC-auth credentials API
  slug: postman-kong-hmac-auth-credentials-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Impersonation Settings API
  slug: postman-kong-impersonation-settings-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Integration Instance Auth Config API
  slug: postman-kong-integration-instance-auth-config-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Integration Instance Auth Credentials API
  slug: postman-kong-integration-instance-auth-credentials-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Integration Instances API
  slug: postman-kong-integration-instances-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Invites API
  slug: postman-kong-invites-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs JWTs API
  slug: postman-kong-jwts-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Keys API
  slug: postman-kong-keys-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs KeySets API
  slug: postman-kong-keysets-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs MCP Servers API
  slug: postman-kong-mcp-servers-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Me API
  slug: postman-kong-me-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Metering Events API
  slug: postman-kong-metering-events-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Meters API
  slug: postman-kong-meters-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs MTLS-auth credentials API
  slug: postman-kong-mtls-auth-credentials-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Networks API
  slug: postman-kong-networks-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Notifications API
  slug: postman-kong-notifications-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs OpenMeter Apps API
  slug: postman-kong-openmeter-apps-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs OpenMeter Billing API
  slug: postman-kong-openmeter-billing-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs OpenMeter Customers API
  slug: postman-kong-openmeter-customers-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs OpenMeter Entitlements API
  slug: postman-kong-openmeter-entitlements-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs OpenMeter Subscriptions API
  slug: postman-kong-openmeter-subscriptions-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Pages API
  slug: postman-kong-pages-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Partial Links API
  slug: postman-kong-partial-links-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Partials API
  slug: postman-kong-partials-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Personal Access Tokens API
  slug: postman-kong-personal-access-tokens-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Plugins API
  slug: postman-kong-plugins-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portal Audit Logs API
  slug: postman-kong-portal-audit-logs-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portal Auth Settings API
  slug: postman-kong-portal-auth-settings-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portal Custom Domains API
  slug: postman-kong-portal-custom-domains-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portal Customization API
  slug: postman-kong-portal-customization-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portal Developers API
  slug: postman-kong-portal-developers-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portal Emails API
  slug: postman-kong-portal-emails-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portal Integrations API
  slug: postman-kong-portal-integrations-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portal Team Membership API
  slug: postman-kong-portal-team-membership-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portal Team Roles API
  slug: postman-kong-portal-team-roles-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portal Teams API
  slug: postman-kong-portal-teams-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portals API
  slug: postman-kong-portals-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Portals IP Allow List API
  slug: postman-kong-portals-ip-allow-list-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Private DNS API
  slug: postman-kong-private-dns-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Provider Accounts API
  slug: postman-kong-provider-accounts-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs RBACRoleEndpoints API
  slug: postman-kong-rbacroleendpoints-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs RBACRoleEntities API
  slug: postman-kong-rbacroleentities-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs RBACRoles API
  slug: postman-kong-rbacroles-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs RBACUserGroups API
  slug: postman-kong-rbacusergroups-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs RBACUserRoles API
  slug: postman-kong-rbacuserroles-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs RBACUsers API
  slug: postman-kong-rbacusers-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Resource Availability API
  slug: postman-kong-resource-availability-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Resource Configurations API
  slug: postman-kong-resource-configurations-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Roles API
  slug: postman-kong-roles-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Routes API
  slug: postman-kong-routes-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Schemas API
  slug: postman-kong-schemas-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Scorecards API
  slug: postman-kong-scorecards-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Services API
  slug: postman-kong-services-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Snippets API
  slug: postman-kong-snippets-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs SNIs API
  slug: postman-kong-snis-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs System Accounts - Access Tokens API
  slug: postman-kong-system-accounts-access-tokens-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs System Accounts API
  slug: postman-kong-system-accounts-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs System Accounts - Roles API
  slug: postman-kong-system-accounts-roles-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs System Accounts - Team Membership API
  slug: postman-kong-system-accounts-team-membership-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Targets API
  slug: postman-kong-targets-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Team Membership API
  slug: postman-kong-team-membership-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Teams API
  slug: postman-kong-teams-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Transit Gateways API
  slug: postman-kong-transit-gateways-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Upstreams API
  slug: postman-kong-upstreams-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Users API
  slug: postman-kong-users-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Vaults API
  slug: postman-kong-vaults-api
- collection_type: postman
  name: Kong Enterprise Admin ACLs Workspaces API
  slug: postman-kong-workspaces-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API
  slug: open-kong-acls-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Add-Ons API
  slug: open-kong-add-ons-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API API
  slug: open-kong-api-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Attributes API
  slug: open-kong-api-attributes-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Documentation API
  slug: open-kong-api-documentation-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Image API
  slug: open-kong-api-image-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Implementation API
  slug: open-kong-api-implementation-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API-keys API
  slug: open-kong-api-keys-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Operations API
  slug: open-kong-api-operations-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Package Documentation API
  slug: open-kong-api-package-documentation-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Package Image API
  slug: open-kong-api-package-image-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Package Operations API
  slug: open-kong-api-package-operations-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Package Specification API
  slug: open-kong-api-package-specification-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Packages API
  slug: open-kong-api-packages-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Publication API
  slug: open-kong-api-publication-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Specification API
  slug: open-kong-api-specification-api
- collection_type: open
  name: Kong Enterprise Admin ACLs API Version API
  slug: open-kong-api-version-api
- collection_type: open
  name: Kong Enterprise Admin ACLs App Auth Strategies API
  slug: open-kong-app-auth-strategies-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Application Registrations API
  slug: open-kong-application-registrations-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Applications API
  slug: open-kong-applications-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Assets API
  slug: open-kong-assets-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Auth Settings API
  slug: open-kong-auth-settings-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Authentication API
  slug: open-kong-authentication-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Basic-auth credentials API
  slug: open-kong-basic-auth-credentials-api
- collection_type: open
  name: Kong Enterprise Admin ACLs CA Certificates API
  slug: open-kong-ca-certificates-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Catalog Integrations API
  slug: open-kong-catalog-integrations-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Catalog Resource Mappings API
  slug: open-kong-catalog-resource-mappings-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Catalog Resource Services API
  slug: open-kong-catalog-resource-services-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Catalog Resources API
  slug: open-kong-catalog-resources-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Catalog Service API Mappings API
  slug: open-kong-catalog-service-api-mappings-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Catalog Service Resources API
  slug: open-kong-catalog-service-resources-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Catalog Services API
  slug: open-kong-catalog-services-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Certificates API
  slug: open-kong-certificates-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Cloud Gateways Resource Quotas API
  slug: open-kong-cloud-gateways-resource-quotas-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Config Store Secrets API
  slug: open-kong-config-store-secrets-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Config Stores API
  slug: open-kong-config-stores-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Consumer Groups API
  slug: open-kong-consumer-groups-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Consumers API
  slug: open-kong-consumers-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Control Plane Groups API
  slug: open-kong-control-plane-groups-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Control Planes API
  slug: open-kong-control-planes-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Criteria Templates API
  slug: open-kong-criteria-templates-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Custom Domains API
  slug: open-kong-custom-domains-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Custom Plugin Schemas API
  slug: open-kong-custom-plugin-schemas-api
- collection_type: open
  name: Kong Enterprise Admin ACLs CustomPlugins API
  slug: open-kong-customplugins-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Dashboards API
  slug: open-kong-dashboards-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Data-Plane Group Configurations API
  slug: open-kong-data-plane-group-configurations-api
- collection_type: open
  name: Kong Enterprise Admin ACLs DCR Providers API
  slug: open-kong-dcr-providers-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Degraphql_routes API
  slug: open-kong-degraphql-routes-api
- collection_type: open
  name: Kong Enterprise Admin ACLs DP Certificates API
  slug: open-kong-dp-certificates-api
- collection_type: open
  name: Kong Enterprise Admin ACLs DP Nodes API
  slug: open-kong-dp-nodes-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway Backend Clusters API
  slug: open-kong-event-gateway-backend-clusters-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway DataPlane Certificates API
  slug: open-kong-event-gateway-dataplane-certificates-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway Listener Policies API
  slug: open-kong-event-gateway-listener-policies-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway Listeners API
  slug: open-kong-event-gateway-listeners-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway Nodes API
  slug: open-kong-event-gateway-nodes-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway Schema Registries API
  slug: open-kong-event-gateway-schema-registries-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway Static Keys API
  slug: open-kong-event-gateway-static-keys-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway TLS Trust Bundles API
  slug: open-kong-event-gateway-tls-trust-bundles-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway Virtual Cluster Consume Policies API
  slug: open-kong-event-gateway-virtual-cluster-consume-policies-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway Virtual Cluster Policies API
  slug: open-kong-event-gateway-virtual-cluster-policies-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway Virtual Cluster Produce Policies API
  slug: open-kong-event-gateway-virtual-cluster-produce-policies-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateway Virtual Clusters API
  slug: open-kong-event-gateway-virtual-clusters-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Event Gateways API
  slug: open-kong-event-gateways-api
- collection_type: open
  name: Kong Enterprise Admin API
  slug: open-kong-gateway-admin-api
- collection_type: open
  name: Kong Enterprise Admin ACLs GraphQL Cost Decorations API
  slug: open-kong-graphql-cost-decorations-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Groups API
  slug: open-kong-groups-api
- collection_type: open
  name: Kong Enterprise Admin ACLs HMAC-auth credentials API
  slug: open-kong-hmac-auth-credentials-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Impersonation Settings API
  slug: open-kong-impersonation-settings-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Integration Instance Auth Config API
  slug: open-kong-integration-instance-auth-config-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Integration Instance Auth Credentials API
  slug: open-kong-integration-instance-auth-credentials-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Integration Instances API
  slug: open-kong-integration-instances-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Invites API
  slug: open-kong-invites-api
- collection_type: open
  name: Kong Enterprise Admin ACLs JWTs API
  slug: open-kong-jwts-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Keys API
  slug: open-kong-keys-api
- collection_type: open
  name: Kong Enterprise Admin ACLs KeySets API
  slug: open-kong-keysets-api
- collection_type: open
  name: Konnect API - Go SDK
  slug: open-kong-konnect-platform-api
- collection_type: open
  name: Kong Enterprise Admin ACLs MCP Servers API
  slug: open-kong-mcp-servers-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Me API
  slug: open-kong-me-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Metering Events API
  slug: open-kong-metering-events-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Meters API
  slug: open-kong-meters-api
- collection_type: open
  name: Kong Enterprise Admin ACLs MTLS-auth credentials API
  slug: open-kong-mtls-auth-credentials-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Networks API
  slug: open-kong-networks-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Notifications API
  slug: open-kong-notifications-api
- collection_type: open
  name: Kong Enterprise Admin ACLs OpenMeter Apps API
  slug: open-kong-openmeter-apps-api
- collection_type: open
  name: Kong Enterprise Admin ACLs OpenMeter Billing API
  slug: open-kong-openmeter-billing-api
- collection_type: open
  name: Kong Enterprise Admin ACLs OpenMeter Customers API
  slug: open-kong-openmeter-customers-api
- collection_type: open
  name: Kong Enterprise Admin ACLs OpenMeter Entitlements API
  slug: open-kong-openmeter-entitlements-api
- collection_type: open
  name: Kong Enterprise Admin ACLs OpenMeter Subscriptions API
  slug: open-kong-openmeter-subscriptions-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Pages API
  slug: open-kong-pages-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Partial Links API
  slug: open-kong-partial-links-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Partials API
  slug: open-kong-partials-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Personal Access Tokens API
  slug: open-kong-personal-access-tokens-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Plugins API
  slug: open-kong-plugins-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portal Audit Logs API
  slug: open-kong-portal-audit-logs-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portal Auth Settings API
  slug: open-kong-portal-auth-settings-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portal Custom Domains API
  slug: open-kong-portal-custom-domains-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portal Customization API
  slug: open-kong-portal-customization-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portal Developers API
  slug: open-kong-portal-developers-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portal Emails API
  slug: open-kong-portal-emails-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portal Integrations API
  slug: open-kong-portal-integrations-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portal Team Membership API
  slug: open-kong-portal-team-membership-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portal Team Roles API
  slug: open-kong-portal-team-roles-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portal Teams API
  slug: open-kong-portal-teams-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portals API
  slug: open-kong-portals-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Portals IP Allow List API
  slug: open-kong-portals-ip-allow-list-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Private DNS API
  slug: open-kong-private-dns-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Provider Accounts API
  slug: open-kong-provider-accounts-api
- collection_type: open
  name: Kong Enterprise Admin ACLs RBACRoleEndpoints API
  slug: open-kong-rbacroleendpoints-api
- collection_type: open
  name: Kong Enterprise Admin ACLs RBACRoleEntities API
  slug: open-kong-rbacroleentities-api
- collection_type: open
  name: Kong Enterprise Admin ACLs RBACRoles API
  slug: open-kong-rbacroles-api
- collection_type: open
  name: Kong Enterprise Admin ACLs RBACUserGroups API
  slug: open-kong-rbacusergroups-api
- collection_type: open
  name: Kong Enterprise Admin ACLs RBACUserRoles API
  slug: open-kong-rbacuserroles-api
- collection_type: open
  name: Kong Enterprise Admin ACLs RBACUsers API
  slug: open-kong-rbacusers-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Resource Availability API
  slug: open-kong-resource-availability-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Resource Configurations API
  slug: open-kong-resource-configurations-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Roles API
  slug: open-kong-roles-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Routes API
  slug: open-kong-routes-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Schemas API
  slug: open-kong-schemas-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Scorecards API
  slug: open-kong-scorecards-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Services API
  slug: open-kong-services-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Snippets API
  slug: open-kong-snippets-api
- collection_type: open
  name: Kong Enterprise Admin ACLs SNIs API
  slug: open-kong-snis-api
- collection_type: open
  name: Kong Enterprise Admin ACLs System Accounts - Access Tokens API
  slug: open-kong-system-accounts-access-tokens-api
- collection_type: open
  name: Kong Enterprise Admin ACLs System Accounts API
  slug: open-kong-system-accounts-api
- collection_type: open
  name: Kong Enterprise Admin ACLs System Accounts - Roles API
  slug: open-kong-system-accounts-roles-api
- collection_type: open
  name: Kong Enterprise Admin ACLs System Accounts - Team Membership API
  slug: open-kong-system-accounts-team-membership-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Targets API
  slug: open-kong-targets-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Team Membership API
  slug: open-kong-team-membership-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Teams API
  slug: open-kong-teams-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Transit Gateways API
  slug: open-kong-transit-gateways-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Upstreams API
  slug: open-kong-upstreams-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Users API
  slug: open-kong-users-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Vaults API
  slug: open-kong-vaults-api
- collection_type: open
  name: Kong Enterprise Admin ACLs Workspaces API
  slug: open-kong-workspaces-api
common:
- group: design
  href: https://artifacts.apis.io/kong/rules/kong-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/kong-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/kong/rules/kong-rules.yml
  title: ''
  type: Spectral
  url: rules/kong-rules.yml
- group: design
  href: https://artifacts.apis.io/kong/rules/kong-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/kong-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/kong/json-ld/kong-gateway-admin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kong-gateway-admin-context.jsonld
- group: design
  href: https://artifacts.apis.io/kong/vocabulary/kong-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kong-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kong/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kong/asyncapi/kong-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kong-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kong/data-model/kong-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kong-data-model.yml
- group: build
  href: https://artifacts.apis.io/kong/cli/kong-cli.yml
  title: ''
  type: CLI
  url: cli/kong-cli.yml
- group: design
  href: https://artifacts.apis.io/kong/errors/kong-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kong-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kong/conformance/kong-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kong-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kong/llms/kong-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kong-llms.txt
- group: auth
  href: https://artifacts.apis.io/kong/well-known/kong-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kong-status-security.txt
- group: agent
  href: https://artifacts.apis.io/kong/well-known/kong-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kong-well-known.yml
- group: other
  href: https://artifacts.apis.io/kong/hosts/kong-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kong-hosts.yml
- group: other
  href: https://artifacts.apis.io/kong/vendors/kong-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kong-vendors.yml
- group: build
  href: https://artifacts.apis.io/kong/packages/kong-packages.yml
  title: ''
  type: Packages
  url: packages/kong-packages.yml
- group: other
  href: https://artifacts.apis.io/kong/vendor-facets/kong-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/kong-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://konghq.com
- group: other
  href: https://artifacts.apis.io/kong/capabilities/kong-capability-edges.yml
  title: Kong Business Capability Map
  type: CapabilityMap
  url: capabilities/kong-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Kong/kong/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Kong/kong/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Kong/kong/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Kong/kong/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Kong/kong/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/Kong/kong/blob/master/LICENSE
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.konghq.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.konghq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://konghq.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://konghq.com/legal/terms-of-use
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kong/overview
- group: agent
  href: https://artifacts.apis.io/kong/agentic-access/kong-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kong-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kong/security/kong-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kong-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kong/authentication/kong-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kong-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/konghq
- group: docs
  title: ''
  type: Documentation
  url: https://developer.konghq.com/
- group: start
  title: Kong Developer Portal
  type: Portal
  url: https://developer.konghq.com/
- group: start
  title: Kong Konnect Sign Up
  type: SignUp
  url: https://konghq.com/products/kong-konnect/register
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.konghq.com/gateway/install/
- group: company
  title: ''
  type: Blog
  url: https://konghq.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.konghq.com/gateway/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kong
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Kong/kong
- group: build
  title: Kong Konnect Go SDK
  type: SDKs
  url: https://github.com/Kong/sdk-konnect-go
- group: build
  title: Kong Portal JS SDK
  type: SDKs
  url: https://github.com/Kong/sdk-portal-js
- group: build
  title: Kong Developer CLI
  type: CLI
  url: https://github.com/Kong/kongctl
- group: operate
  title: ''
  type: Support
  url: https://discuss.konghq.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://konghq.com/pricing
- group: commercial
  href: https://artifacts.apis.io/kong/plans/kong-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kong-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kong/rate-limits/kong-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kong-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kong/finops/kong-finops.yml
  title: ''
  type: FinOps
  url: finops/kong-finops.yml
- group: docs
  href: https://artifacts.apis.io/kong/json-schema/kong-service-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/kong-service-schema.json
- group: design
  href: https://artifacts.apis.io/kong/json-ld/kong-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kong-context.jsonld
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/Kong/mcp-konnect
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.konghq.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://developer.konghq.com/api/konnect/dev-portal/v3
- group: commercial
  href: https://artifacts.apis.io/kong/terms/kong-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kong-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kong/privacy/kong-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kong-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kong/compliance/kong-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kong-compliance.yml
- group: other
  href: https://artifacts.apis.io/kong/eligibility/kong-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kong-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kong/data-license/kong-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kong-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kong/ai-marketplace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kong/volcano-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kong/volcano-agentic-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.konghq.com/.well-known/agent-skills/index.json
created: '2026-03-18'
description: Kong is the AI Connectivity Company. Its platform spans Kong Gateway (the open-source API gateway built on NGINX and Lua), Kong Konnect (the SaaS control plane), Kong AI Gateway (LLM, MCP, and agent-to-agent traffic governance with semantic caching, token budgeting, and prompt firewalls), Kong Agent Gateway, Kong Event Gateway (Kafka-native governance), Kong Mesh (service mesh on Kuma and Envoy), Kong MCP Registry (centralized directory of MCP servers and tools for AI agents), Kong Context Mesh, and Kong Insomnia (API design and testing). Together they unify governance across APIs, real-time event streams, LLM calls, MCP tools, and agent-to-agent communication for the agentic era.
examples:
- key_count: 9
  name: Kong Gateway Admin Certificate Example
  slug: kong-gateway-admin-certificate-example
- key_count: 6
  name: Kong Gateway Admin Certificate Input Example
  slug: kong-gateway-admin-certificate-input-example
- key_count: 3
  name: Kong Gateway Admin Certificate List Example
  slug: kong-gateway-admin-certificate-list-example
- key_count: 6
  name: Kong Gateway Admin Consumer Example
  slug: kong-gateway-admin-consumer-example
- key_count: 3
  name: Kong Gateway Admin Consumer Input Example
  slug: kong-gateway-admin-consumer-input-example
- key_count: 3
  name: Kong Gateway Admin Consumer List Example
  slug: kong-gateway-admin-consumer-list-example
- key_count: 4
  name: Kong Gateway Admin Error Example
  slug: kong-gateway-admin-error-example
- key_count: 3
  name: Kong Gateway Admin Healthchecks Example
  slug: kong-gateway-admin-healthchecks-example
- key_count: 8
  name: Kong Gateway Admin Node Info Example
  slug: kong-gateway-admin-node-info-example
- key_count: 4
  name: Kong Gateway Admin Node Status Example
  slug: kong-gateway-admin-node-status-example
- key_count: 14
  name: Kong Gateway Admin Plugin Example
  slug: kong-gateway-admin-plugin-example
- key_count: 11
  name: Kong Gateway Admin Plugin Input Example
  slug: kong-gateway-admin-plugin-input-example
- key_count: 3
  name: Kong Gateway Admin Plugin List Example
  slug: kong-gateway-admin-plugin-list-example
- key_count: 23
  name: Kong Gateway Admin Route Example
  slug: kong-gateway-admin-route-example
- key_count: 20
  name: Kong Gateway Admin Route Input Example
  slug: kong-gateway-admin-route-input-example
- key_count: 3
  name: Kong Gateway Admin Route List Example
  slug: kong-gateway-admin-route-list-example
- key_count: 19
  name: Kong Gateway Admin Service Example
  slug: kong-gateway-admin-service-example
- key_count: 16
  name: Kong Gateway Admin Service Input Example
  slug: kong-gateway-admin-service-input-example
- key_count: 3
  name: Kong Gateway Admin Service List Example
  slug: kong-gateway-admin-service-list-example
- key_count: 7
  name: Kong Gateway Admin Target Example
  slug: kong-gateway-admin-target-example
- key_count: 3
  name: Kong Gateway Admin Target Input Example
  slug: kong-gateway-admin-target-input-example
- key_count: 3
  name: Kong Gateway Admin Target List Example
  slug: kong-gateway-admin-target-list-example
- key_count: 19
  name: Kong Gateway Admin Upstream Example
  slug: kong-gateway-admin-upstream-example
- key_count: 16
  name: Kong Gateway Admin Upstream Input Example
  slug: kong-gateway-admin-upstream-input-example
- key_count: 3
  name: Kong Gateway Admin Upstream List Example
  slug: kong-gateway-admin-upstream-list-example
features:
- description: Extensible plugin architecture for authentication, rate limiting, logging, transformations, and custom business logic on data-plane Kong Gateway.
  name: Plugin Ecosystem
- description: Define upstream services and routing rules to direct client requests to the correct backend services.
  name: Service and Route Management
- description: Create and manage API consumers with per-consumer authentication credentials and plugin configurations.
  name: Consumer Management
- description: Built-in upstream load balancing with health checks, circuit breaking, and weighted target distribution.
  name: Load Balancing
- description: Manage TLS certificates and SNI mappings for secure HTTPS traffic termination at the gateway.
  name: TLS Certificate Management
- description: Configure Kong Gateway declaratively using decK or the Admin API for infrastructure-as-code workflows.
  name: Declarative Configuration
- description: Centralized cloud control plane for managing multiple Kong Gateway instances, teams, API products, and Dev Portals.
  name: Kong Konnect Cloud Platform
- description: Provider-agnostic LLM proxy across OpenAI, Anthropic, Gemini, Bedrock, Azure AI, Databricks, Mistral, HuggingFace and more, with semantic caching and token-level governance.
  name: Universal LLM API
- description: Centralized directory of MCP servers and tools that AI agents can discover, with enforcement of approved resources only.
  name: MCP Registry and Tool Governance
- description: Kong Agent Gateway provides identity, policy, and observability for A2A traffic patterns inside AI Gateway 3.14+.
  name: Agent-to-Agent Governance
- description: Kong Event Gateway proxies native Kafka protocol traffic with virtual clusters, identity-aware ACLs, and quotas.
  name: Kafka-Native Event Governance
- description: Enterprise service mesh built on Kuma and Envoy for mTLS, traffic policies, and multi-zone deployments.
  name: Service Mesh with Kong Mesh
finops:
- has_sources: true
  method: derived
  name: Kong Finops
  primary_unit: user
  service_category: ''
  slug: kong-finops
  template: false
image: /assets/icons/kong.png
integrations:
- description: Deploy Kong Gateway as a Kubernetes Ingress Controller or via the Kong Operator, with CRD-based configuration for cloud-native environments.
  name: Kubernetes
- description: Export gateway metrics to Prometheus and visualize API performance and health in Grafana dashboards.
  name: Prometheus and Grafana
- description: Distributed tracing integration with OpenTelemetry for end-to-end request visibility across services, LLM calls, and A2A traffic.
  name: OpenTelemetry
- description: Secrets management integration for storing and retrieving API keys, certificates, and credentials.
  name: HashiCorp Vault
- description: Send gateway logs, metrics, and traces to Datadog for comprehensive API and AI monitoring and alerting.
  name: Datadog
- description: Reference architecture for combining Kong AI Gateway with Akamai distributed compute for edge-terminated LLM traffic.
  name: Akamai
json_schemas:
- name: AcePlugin
  property_count: 0
  slug: kong-aceplugin
- name: AcePluginConfig
  property_count: 5
  slug: kong-acepluginconfig
- name: ACL
  property_count: 5
  slug: kong-acl
- name: ACLPlugin
  property_count: 0
  slug: kong-aclplugin
- name: ACLPluginConfig
  property_count: 5
  slug: kong-aclpluginconfig
- name: ACLWithoutParents
  property_count: 5
  slug: kong-aclwithoutparents
- name: AcmePlugin
  property_count: 0
  slug: kong-acmeplugin
- name: AcmePluginConfig
  property_count: 3
  slug: kong-acmepluginconfig
- name: AddDeveloperToTeamRequest
  property_count: 1
  slug: kong-adddevelopertoteamrequest
- name: Add-On Config Kind
  property_count: 0
  slug: kong-addonconfigkind
- name: AddOnConfigKindFieldEqualsComparison
  property_count: 1
  slug: kong-addonconfigkindfieldequalscomparison
- name: Add-On Config Kind Field Equals Filter
  property_count: 0
  slug: kong-addonconfigkindfieldequalsfilter
- name: Add-On Config Kind Field Filter
  property_count: 0
  slug: kong-addonconfigkindfieldfilter
- name: Add-On Config Kind Field Not Equals Filter
  property_count: 1
  slug: kong-addonconfigkindfieldnotequalsfilter
- name: Add-On Config Kind Field Or Equality Filter
  property_count: 1
  slug: kong-addonconfigkindfieldorequalityfilter
- name: AddOnConfigResponse
  property_count: 0
  slug: kong-addonconfigresponse
- name: AddOnId
  property_count: 0
  slug: kong-addonid
- name: AddOnName
  property_count: 0
  slug: kong-addonname
- name: AddOnOwner
  property_count: 0
  slug: kong-addonowner
- name: AddOnResponse
  property_count: 8
  slug: kong-addonresponse
- name: Add-Ons Filter Parameters
  property_count: 7
  slug: kong-addonsfilterparameters
- name: Add-On State
  property_count: 0
  slug: kong-addonstate
- name: AddOnStateFieldEqualsComparison
  property_count: 1
  slug: kong-addonstatefieldequalscomparison
- name: AddOnStateFieldEqualsFilter
  property_count: 0
  slug: kong-addonstatefieldequalsfilter
- name: AddOnStateFieldFilter
  property_count: 0
  slug: kong-addonstatefieldfilter
- name: AddOnStateFieldNotEqualsFilter
  property_count: 1
  slug: kong-addonstatefieldnotequalsfilter
- name: AddOnStateFieldOrEqualityFilter
  property_count: 1
  slug: kong-addonstatefieldorequalityfilter
- name: Address
  property_count: 7
  slug: kong-address
- name: AdvancedFilters
  property_count: 0
  slug: kong-advancedfilters
- name: AdvancedMetrics
  property_count: 0
  slug: kong-advancedmetrics
- name: AdvancedQuery
  property_count: 6
  slug: kong-advancedquery
- name: AgenticFilters
  property_count: 0
  slug: kong-agenticfilters
- name: AgenticMetrics
  property_count: 0
  slug: kong-agenticmetrics
- name: AgenticQuery
  property_count: 6
  slug: kong-agenticquery
- name: AiA2aProxyPlugin
  property_count: 0
  slug: kong-aia2aproxyplugin
- name: AiA2aProxyPluginConfig
  property_count: 5
  slug: kong-aia2aproxypluginconfig
- name: AiAwsGuardrailsPlugin
  property_count: 0
  slug: kong-aiawsguardrailsplugin
- name: AiAwsGuardrailsPluginConfig
  property_count: 7
  slug: kong-aiawsguardrailspluginconfig
- name: AiAzureContentSafetyPlugin
  property_count: 0
  slug: kong-aiazurecontentsafetyplugin
- name: AiAzureContentSafetyPluginConfig
  property_count: 5
  slug: kong-aiazurecontentsafetypluginconfig
- name: AiCustomGuardrailPlugin
  property_count: 0
  slug: kong-aicustomguardrailplugin
- name: AiCustomGuardrailPluginConfig
  property_count: 7
  slug: kong-aicustomguardrailpluginconfig
- name: AiGcpModelArmorPlugin
  property_count: 0
  slug: kong-aigcpmodelarmorplugin
- name: AiGcpModelArmorPluginConfig
  property_count: 7
  slug: kong-aigcpmodelarmorpluginconfig
- name: AiLakeraGuardPlugin
  property_count: 0
  slug: kong-ailakeraguardplugin
- name: AiLakeraGuardPluginConfig
  property_count: 7
  slug: kong-ailakeraguardpluginconfig
- name: AiLlmAsJudgePlugin
  property_count: 0
  slug: kong-aillmasjudgeplugin
- name: AiLlmAsJudgePluginConfig
  property_count: 7
  slug: kong-aillmasjudgepluginconfig
- name: AiMcpOauth2Plugin
  property_count: 0
  slug: kong-aimcpoauth2plugin
- name: AiMcpOauth2PluginConfig
  property_count: 5
  slug: kong-aimcpoauth2pluginconfig
- name: AiMcpProxyPlugin
  property_count: 0
  slug: kong-aimcpproxyplugin
- name: AiMcpProxyPluginConfig
  property_count: 5
  slug: kong-aimcpproxypluginconfig
- name: AiPromptCompressorPlugin
  property_count: 0
  slug: kong-aipromptcompressorplugin
- name: AiPromptCompressorPluginConfig
  property_count: 7
  slug: kong-aipromptcompressorpluginconfig
- name: AiPromptDecoratorPlugin
  property_count: 0
  slug: kong-aipromptdecoratorplugin
- name: AiPromptDecoratorPluginConfig
  property_count: 7
  slug: kong-aipromptdecoratorpluginconfig
- name: AiPromptGuardPlugin
  property_count: 0
  slug: kong-aipromptguardplugin
- name: AiPromptGuardPluginConfig
  property_count: 7
  slug: kong-aipromptguardpluginconfig
- name: AiPromptTemplatePlugin
  property_count: 0
  slug: kong-aiprompttemplateplugin
- name: AiPromptTemplatePluginConfig
  property_count: 7
  slug: kong-aiprompttemplatepluginconfig
- name: AiProxyAdvancedPlugin
  property_count: 0
  slug: kong-aiproxyadvancedplugin
- name: AiProxyAdvancedPluginConfig
  property_count: 7
  slug: kong-aiproxyadvancedpluginconfig
- name: AiProxyPlugin
  property_count: 0
  slug: kong-aiproxyplugin
- name: AiProxyPluginConfig
  property_count: 7
  slug: kong-aiproxypluginconfig
- name: AiRagInjectorPlugin
  property_count: 0
  slug: kong-airaginjectorplugin
- name: AiRagInjectorPluginConfig
  property_count: 7
  slug: kong-airaginjectorpluginconfig
- name: AiRateLimitingAdvancedPlugin
  property_count: 0
  slug: kong-airatelimitingadvancedplugin
- name: AiRateLimitingAdvancedPluginConfig
  property_count: 7
  slug: kong-airatelimitingadvancedpluginconfig
- name: AiRequestTransformerPlugin
  property_count: 0
  slug: kong-airequesttransformerplugin
- name: AiRequestTransformerPluginConfig
  property_count: 6
  slug: kong-airequesttransformerpluginconfig
- name: AiResponseTransformerPlugin
  property_count: 0
  slug: kong-airesponsetransformerplugin
- name: AiResponseTransformerPluginConfig
  property_count: 7
  slug: kong-airesponsetransformerpluginconfig
- name: AiSanitizerPlugin
  property_count: 0
  slug: kong-aisanitizerplugin
- name: AiSanitizerPluginConfig
  property_count: 7
  slug: kong-aisanitizerpluginconfig
- name: AiSemanticCachePlugin
  property_count: 0
  slug: kong-aisemanticcacheplugin
- name: AiSemanticCachePluginConfig
  property_count: 7
  slug: kong-aisemanticcachepluginconfig
- name: AiSemanticPromptGuardPlugin
  property_count: 0
  slug: kong-aisemanticpromptguardplugin
- name: AiSemanticPromptGuardPluginConfig
  property_count: 7
  slug: kong-aisemanticpromptguardpluginconfig
- name: AiSemanticResponseGuardPlugin
  property_count: 0
  slug: kong-aisemanticresponseguardplugin
- name: AiSemanticResponseGuardPluginConfig
  property_count: 7
  slug: kong-aisemanticresponseguardpluginconfig
- name: AllEntitiesSelector
  property_count: 2
  slug: kong-allentitiesselector
- name: AllFilterItems
  property_count: 3
  slug: kong-allfilteritems
- name: ApiAccess
  property_count: 0
  slug: kong-apiaccess
- name: API Attribute Filter Parameters
  property_count: 4
  slug: kong-apiattributefilterparameters
- name: API Attribute List Item
  property_count: 5
  slug: kong-apiattributelistitem
- name: API Attributes
  property_count: 0
  slug: kong-apiattributes
- name: API Document
  property_count: 8
  slug: kong-apidocument
- name: API Document Content
  property_count: 0
  slug: kong-apidocumentcontent
- name: API Document Filter Parameters
  property_count: 1
  slug: kong-apidocumentfilterparameters
- name: API Document ID
  property_count: 0
  slug: kong-apidocumentid
- name: API Document Parent Document ID
  property_count: 0
  slug: kong-apidocumentparentdocumentid
- name: API Document Slug
  property_count: 0
  slug: kong-apidocumentslug
- name: ApiDocumentStatus
  property_count: 0
  slug: kong-apidocumentstatus
- name: API Document Summary
  property_count: 8
  slug: kong-apidocumentsummarywithchildren
- name: API Document Title
  property_count: 0
  slug: kong-apidocumenttitle
- name: API Filter Parameters
  property_count: 8
  slug: kong-apifilterparameters
- name: Image Status
  property_count: 6
  slug: kong-apiimage
- name: API Implementation
  property_count: 0
  slug: kong-apiimplementation
- name: API Implementation Control Plane
  property_count: 2
  slug: kong-apiimplementationcontrolplane
- name: ApiImplementationControlPlaneEntity
  property_count: 4
  slug: kong-apiimplementationcontrolplaneentity
- name: API Implementation Filter Parameters
  property_count: 6
  slug: kong-apiimplementationfilterparameters
- name: ApiImplementationGatewayServiceEntity
  property_count: 4
  slug: kong-apiimplementationgatewayserviceentity
- name: API Implementation List Item
  property_count: 0
  slug: kong-apiimplementationlistitem
- name: ApiImplementationListItemControlPlaneEntity
  property_count: 5
  slug: kong-apiimplementationlistitemcontrolplaneentity
- name: ApiImplementationListItemGatewayServiceEntity
  property_count: 5
  slug: kong-apiimplementationlistitemgatewayserviceentity
- name: API Implementation Service
  property_count: 3
  slug: kong-apiimplementationservice
- name: ApiKeyCredentialListItem
  property_count: 6
  slug: kong-apikeycredentiallistitem
- name: API Operation
  property_count: 4
  slug: kong-apioperation
- name: API Operation Filter Parameters
  property_count: 2
  slug: kong-apioperationfilterparameters
- name: API Operation Implementation Status
  property_count: 3
  slug: kong-apioperationimplementationstatus
- name: API Package Filter Parameters
  property_count: 7
  slug: kong-apipackagefilterparameters
- name: Image Status
  property_count: 6
  slug: kong-apipackageimage
- name: APIPackageJSONPatchItem
  property_count: 3
  slug: kong-apipackagejsonpatchitem
- name: JSON Patch Operation
  property_count: 0
  slug: kong-apipackagejsonpatchoperation
- name: API Package Operation Response
  property_count: 8
  slug: kong-apipackageoperationresponseschema
- name: API Package Operations Filter Parameters
  property_count: 5
  slug: kong-apipackageoperationsfilterparameters
- name: API Package Publication
  property_count: 6
  slug: kong-apipackagepublication
- name: API Package
  property_count: 10
  slug: kong-apipackageresponseschema
- name: API Publication
  property_count: 6
  slug: kong-apipublication
- name: API Publication Auth Strategy IDs
  property_count: 0
  slug: kong-apipublicationauthstrategyids
- name: API Publication Filter Parameters
  property_count: 6
  slug: kong-apipublicationfilterparameters
- name: API Publication List Item
  property_count: 9
  slug: kong-apipublicationlistitem
- name: API Publication Visibility
  property_count: 0
  slug: kong-apipublicationvisibility
- name: API
  property_count: 13
  slug: kong-apiresponseschema
- name: API Specification
  property_count: 6
  slug: kong-apispec
- name: API Spec Filter Parameters
  property_count: 1
  slug: kong-apispecfilterparameters
- name: API Spec Type
  property_count: 0
  slug: kong-apispectype
- name: API Spec Filter Parameters
  property_count: 2
  slug: kong-apiversionfilterparameters
- name: API Version Request
  property_count: 2
  slug: kong-apiversionrequest
- name: API Version Summary
  property_count: 5
  slug: kong-apiversionsummary
- name: AppAuthStrategy
  property_count: 0
  slug: kong-appauthstrategy
- name: AppAuthStrategyConfigKeyAuth
  property_count: 2
  slug: kong-appauthstrategyconfigkeyauth
- name: AppAuthStrategyConfigOpenIDConnect
  property_count: 4
  slug: kong-appauthstrategyconfigopenidconnect
- name: AppAuthStrategyKeyAuthRequest
  property_count: 5
  slug: kong-appauthstrategykeyauthrequest
- name: AppAuthStrategyKeyAuthResponse
  property_count: 11
  slug: kong-appauthstrategykeyauthresponse
- name: AppAuthStrategyOpenIDConnectRequest
  property_count: 6
  slug: kong-appauthstrategyopenidconnectrequest
- name: AppAuthStrategyOpenIDConnectResponse
  property_count: 11
  slug: kong-appauthstrategyopenidconnectresponse
- name: AppDynamicsPlugin
  property_count: 0
  slug: kong-appdynamicsplugin
- name: AppDynamicsPluginConfig
  property_count: 6
  slug: kong-appdynamicspluginconfig
- name: Application
  property_count: 0
  slug: kong-application
- name: ApplicationDeveloperDetailed
  property_count: 3
  slug: kong-applicationdeveloperdetailed
- name: ApplicationOwner
  property_count: 2
  slug: kong-applicationowner
- name: ApplicationOwnerId
  property_count: 0
  slug: kong-applicationownerid
- name: ApplicationOwnerType
  property_count: 0
  slug: kong-applicationownertype
- name: ApplicationRegistration
  property_count: 6
  slug: kong-applicationregistration
- name: ApplicationRegistrationStatus
  property_count: 0
  slug: kong-applicationregistrationstatus
- name: AppPagePaginatedResponse
  property_count: 2
  slug: kong-apppagepaginatedresponse
- name: AssignedPortalRoleCollectionResponse
  property_count: 2
  slug: kong-assignedportalrolecollectionresponse
- name: AssignedRole
  property_count: 5
  slug: kong-assignedrole
- name: AttributesFieldFilter
  property_count: 0
  slug: kong-attributesfieldfilter
- name: AuthMethods
  property_count: 0
  slug: kong-authmethods
- name: AuthStrategyApiSyncError
  property_count: 3
  slug: kong-authstrategyapisyncerror
- name: AuthStrategyClientCredentials
  property_count: 5
  slug: kong-authstrategyclientcredentials
- name: AuthStrategyDisplayName
  property_count: 0
  slug: kong-authstrategydisplayname
- name: AuthStrategyKeyAuth
  property_count: 5
  slug: kong-authstrategykeyauth
- name: AuthStrategyName
  property_count: 0
  slug: kong-authstrategyname
- name: Auto Approve Registrations
  property_count: 0
  slug: kong-autoapproveregistrations
- name: Availability Document
  property_count: 4
  slug: kong-availabilitydocument
- name: AvailableScopes
  property_count: 0
  slug: kong-availablescopes
- name: AwsLambdaPlugin
  property_count: 0
  slug: kong-awslambdaplugin
- name: AwsLambdaPluginConfig
  property_count: 6
  slug: kong-awslambdapluginconfig
- name: AWS Private DNS Resolver Attachment Config
  property_count: 2
  slug: kong-awsprivatednsresolverattachmentconfig
- name: AwsPrivateDnsResolverResponse
  property_count: 8
  slug: kong-awsprivatednsresolverresponse
- name: AWS Private Hosted Zone Attachment Config
  property_count: 2
  slug: kong-awsprivatehostedzoneattachmentconfig
- name: AwsPrivateHostedZoneResponse
  property_count: 8
  slug: kong-awsprivatehostedzoneresponse
- name: AWS Resource Endpoint Attachment Config
  property_count: 3
  slug: kong-awsresourceendpointattachmentconfig
- name: AWS Resource Endpoint Attachment Config Response
  property_count: 3
  slug: kong-awsresourceendpointattachmentconfigresponse
- name: AWS Resource Endpoint Config
  property_count: 0
  slug: kong-awsresourceendpointconfig
- name: AWS Resource Endpoint Config Response
  property_count: 0
  slug: kong-awsresourceendpointconfigresponse
- name: AWS Resource Endpoint Config State
  property_count: 0
  slug: kong-awsresourceendpointconfigstate
- name: AWS Resource Endpoint Gateway
  property_count: 9
  slug: kong-awsresourceendpointgatewayresponse
- name: AWSRoleDelegationAuthCredential
  property_count: 8
  slug: kong-awsroledelegationauthcredential
- name: AWS Transit Gateway Attachment Config
  property_count: 3
  slug: kong-awstransitgatewayattachmentconfig
- name: AWS Transit Gateway Attachment Config
  property_count: 4
  slug: kong-awstransitgatewayattachmentconfigforresponse
- name: AWS Transit Gateway
  property_count: 10
  slug: kong-awstransitgatewayresponse
- name: AWS VPC Peering Attachment Config
  property_count: 4
  slug: kong-awsvpcpeeringgatewayattachmentconfig
- name: AWS VPC Peering Attachment Config
  property_count: 5
  slug: kong-awsvpcpeeringgatewayattachmentconfigforresponse
- name: AWS VPC Peering Gateway
  property_count: 10
  slug: kong-awsvpcpeeringgatewayresponse
- name: AzureFunctionsPlugin
  property_count: 0
  slug: kong-azurefunctionsplugin
- name: AzureFunctionsPluginConfig
  property_count: 6
  slug: kong-azurefunctionspluginconfig
- name: Azure Private DNS Resolver Attachment Config
  property_count: 2
  slug: kong-azureprivatednsresolverattachmentconfig
- name: AzurePrivateDnsResolverResponse
  property_count: 8
  slug: kong-azureprivatednsresolverresponse
- name: Azure Private Hosted Zone Attachment Config
  property_count: 6
  slug: kong-azureprivatehostedzoneattachmentconfig
- name: AzurePrivateHostedZoneResponse
  property_count: 8
  slug: kong-azureprivatehostedzoneresponse
- name: Azure Transit Gateway
  property_count: 9
  slug: kong-azuretransitgatewayresponse
- name: Azure Virtual Hub Peering Attachment Config
  property_count: 5
  slug: kong-azurevhubpeeringattachmentconfig
- name: Azure Virtual Hub Peering Gateway
  property_count: 9
  slug: kong-azurevhubpeeringgatewayresponse
- name: Azure VNET Peering Attachment Config
  property_count: 5
  slug: kong-azurevnetpeeringattachmentconfig
- name: BackendCluster
  property_count: 11
  slug: kong-backendcluster
- name: BackendClusterAuthenticationAnonymous
  property_count: 1
  slug: kong-backendclusterauthenticationanonymous
- name: BackendClusterAuthenticationSaslPlain
  property_count: 3
  slug: kong-backendclusterauthenticationsaslplain
- name: BackendClusterAuthenticationSaslPlainSensitiveDataAware
  property_count: 3
  slug: kong-backendclusterauthenticationsaslplainsensitivedataaware
- name: BackendClusterAuthenticationSaslScram
  property_count: 4
  slug: kong-backendclusterauthenticationsaslscram
- name: BackendClusterAuthenticationSaslScramSensitiveDataAware
  property_count: 4
  slug: kong-backendclusterauthenticationsaslscramsensitivedataaware
- name: BackendClusterAuthenticationScheme
  property_count: 0
  slug: kong-backendclusterauthenticationscheme
- name: BackendClusterAuthenticationSensitiveDataAwareScheme
  property_count: 0
  slug: kong-backendclusterauthenticationsensitivedataawarescheme
- name: BackendClusterName
  property_count: 0
  slug: kong-backendclustername
- name: BackendClusterReference
  property_count: 2
  slug: kong-backendclusterreference
- name: BackendClusterReferenceById
  property_count: 1
  slug: kong-backendclusterreferencebyid
- name: BackendClusterReferenceByName
  property_count: 1
  slug: kong-backendclusterreferencebyname
- name: BackendClusterReferenceModify
  property_count: 0
  slug: kong-backendclusterreferencemodify
- name: BackendClusterTLS
  property_count: 5
  slug: kong-backendclustertls
- name: BackendMetadataUpdateIntervalSeconds
  property_count: 0
  slug: kong-backendmetadataupdateintervalseconds
- name: BadRequestError
  property_count: 1
  slug: kong-badrequesterror
- name: Bar chart
  property_count: 3
  slug: kong-barchart
- name: Error
  property_count: 5
  slug: kong-baseerror
- name: BasicAuth
  property_count: 6
  slug: kong-basicauth
- name: BasicAuthPlugin
  property_count: 0
  slug: kong-basicauthplugin
- name: BasicAuthPluginConfig
  property_count: 5
  slug: kong-basicauthpluginconfig
- name: BasicAuthWithoutParents
  property_count: 6
  slug: kong-basicauthwithoutparents
- name: BasicDeveloper
  property_count: 6
  slug: kong-basicdeveloper
- name: BillingApp
  property_count: 0
  slug: kong-billingapp
- name: BillingAppCustomerData
  property_count: 2
  slug: kong-billingappcustomerdata
- name: BillingAppExternalInvoicing
  property_count: 12
  slug: kong-billingappexternalinvoicing
- name: BillingAppReference
  property_count: 1
  slug: kong-billingappreference
- name: BillingAppSandbox
  property_count: 10
  slug: kong-billingappsandbox
- name: BillingAppStripe
  property_count: 13
  slug: kong-billingappstripe
- name: BillingAppStripeCreateCheckoutSessionConsentCollectionPaymentMethodReuseAgreementPosition
  property_count: 0
  slug: kong-billingappstripecreatecheckoutsessionconsentcollectionpaymen
- name: BillingAppStripeCreateCheckoutSessionResult
  property_count: 17
  slug: kong-billingappstripecreatecheckoutsessionresult
- name: BillingAppStripeCreateCheckoutSessionTaxIdCollectionRequired
  property_count: 0
  slug: kong-billingappstripecreatecheckoutsessiontaxidcollectionrequired
- name: BillingAppStripeCreateCustomerPortalSessionResult
  property_count: 8
  slug: kong-billingappstripecreatecustomerportalsessionresult
- name: BillingCustomer
  property_count: 12
  slug: kong-billingcustomer
- name: BillingCustomerData
  property_count: 2
  slug: kong-billingcustomerdata
- name: BillingCustomerStripeCreateCheckoutSessionRequest
  property_count: 1
  slug: kong-billingcustomerstripecreatecheckoutsessionrequest
- name: BillingCustomerStripeCreateCustomerPortalSessionRequest
  property_count: 1
  slug: kong-billingcustomerstripecreatecustomerportalsessionrequest
- name: BillingEntitlementAccessResult
  property_count: 4
  slug: kong-billingentitlementaccessresult
- name: BillingProfile
  property_count: 11
  slug: kong-billingprofile
- name: BillingProfilePagePaginatedResponse
  property_count: 2
  slug: kong-billingprofilepagepaginatedresponse
- name: BillingSubscription
  property_count: 9
  slug: kong-billingsubscription
- name: BillingSubscriptionCancel
  property_count: 1
  slug: kong-billingsubscriptioncancel
- name: BillingSubscriptionChange
  property_count: 5
  slug: kong-billingsubscriptionchange
- name: BillingSubscriptionChangeResponse
  property_count: 2
  slug: kong-billingsubscriptionchangeresponse
- name: BillingSubscriptionCreate
  property_count: 4
  slug: kong-billingsubscriptioncreate
- name: BillingSubscriptionEditTimingEnum
  property_count: 0
  slug: kong-billingsubscriptionedittimingenum
- name: BillingTaxConfig
  property_count: 5
  slug: kong-billingtaxconfig
- name: BillingTaxIdentificationCode
  property_count: 0
  slug: kong-billingtaxidentificationcode
- name: BillingWorkflowCollectionAlignment
  property_count: 0
  slug: kong-billingworkflowcollectionalignment
- name: BillingWorkflowCollectionAlignmentAnchored
  property_count: 2
  slug: kong-billingworkflowcollectionalignmentanchored
- name: BillingWorkflowCollectionAlignmentSubscription
  property_count: 1
  slug: kong-billingworkflowcollectionalignmentsubscription
- name: Workflow collection settings
  property_count: 2
  slug: kong-billingworkflowcollectionsettings
- name: Workflow invoice settings
  property_count: 3
  slug: kong-billingworkflowinvoicingsettings
- name: BillingWorkflowPaymentChargeAutomaticallySettings
  property_count: 1
  slug: kong-billingworkflowpaymentchargeautomaticallysettings
- name: BillingWorkflowPaymentSendInvoiceSettings
  property_count: 2
  slug: kong-billingworkflowpaymentsendinvoicesettings
- name: BillingWorkflowPaymentSettings
  property_count: 0
  slug: kong-billingworkflowpaymentsettings
- name: Workflow tax settings
  property_count: 3
  slug: kong-billingworkflowtaxsettings
- name: BooleanConfigFieldSchema
  property_count: 6
  slug: kong-booleanconfigfieldschema
- name: BooleanCustomField
  property_count: 0
  slug: kong-booleancustomfield
- name: BooleanFieldFilter
  property_count: 0
  slug: kong-booleanfieldfilter
- name: BooleanSelectorOperator
  property_count: 0
  slug: kong-booleanselectoroperator
- name: BootstrapServers
  property_count: 0
  slug: kong-bootstrapservers
- name: BotDetectionPlugin
  property_count: 0
  slug: kong-botdetectionplugin
- name: BotDetectionPluginConfig
  property_count: 5
  slug: kong-botdetectionpluginconfig
- name: BulkPayload
  property_count: 2
  slug: kong-bulkpayload
- name: ByCustomFieldSelector
  property_count: 2
  slug: kong-bycustomfieldselector
- name: ByDisplayNameSelector
  property_count: 2
  slug: kong-bydisplaynameselector
- name: ByIDsSelector
  property_count: 2
  slug: kong-byidsselector
- name: ByLabelSelector
  property_count: 2
  slug: kong-bylabelselector
- name: ByNameSelector
  property_count: 2
  slug: kong-bynameselector
- name: CACertificate
  property_count: 6
  slug: kong-cacertificate
- name: CanaryPlugin
  property_count: 0
  slug: kong-canaryplugin
- name: CanaryPluginConfig
  property_count: 5
  slug: kong-canarypluginconfig
- name: CatalogApiServiceMappingFilterParameters
  property_count: 1
  slug: kong-catalogapiservicemappingfilterparameters
- name: CatalogIntegration
  property_count: 12
  slug: kong-catalogintegration
- name: CatalogIntegrationApiSpecProvider
  property_count: 5
  slug: kong-catalogintegrationapispecprovider
- name: CatalogIntegrationAuthorization
  property_count: 0
  slug: kong-catalogintegrationauthorization
- name: CatalogIntegrationConfigSchema
  property_count: 0
  slug: kong-catalogintegrationconfigschema
- name: CatalogIntegrationDiscovery
  property_count: 1
  slug: kong-catalogintegrationdiscovery
- name: CatalogIntegrationEvents
  property_count: 0
  slug: kong-catalogintegrationevents
- name: CatalogIntegrationFilterParameters
  property_count: 2
  slug: kong-catalogintegrationfilterparameters
- name: CatalogIntegrationResourceTypes
  property_count: 0
  slug: kong-catalogintegrationresourcetypes
- name: CatalogResource
  property_count: 10
  slug: kong-catalogresource
- name: CatalogResourceConfig
  property_count: 0
  slug: kong-catalogresourceconfig
- name: CatalogResourceConfigFieldFilter
  property_count: 5
  slug: kong-catalogresourceconfigfieldfilter
- name: CatalogResourceFilterParameters
  property_count: 14
  slug: kong-catalogresourcefilterparameters
- name: CatalogResourceId
  property_count: 0
  slug: kong-catalogresourceid
- name: CatalogResourceIntegrationDataFieldFilter
  property_count: 5
  slug: kong-catalogresourceintegrationdatafieldfilter
- name: CatalogResourceMapping
  property_count: 4
  slug: kong-catalogresourcemapping
- name: CatalogResourceMappingFilterParameters
  property_count: 13
  slug: kong-catalogresourcemappingfilterparameters
- name: CatalogResourceRef
  property_count: 5
  slug: kong-catalogresourceref
- name: CatalogResourceRefFilterParameters
  property_count: 13
  slug: kong-catalogresourcereffilterparameters
- name: CatalogResourceType
  property_count: 0
  slug: kong-catalogresourcetype
- name: CatalogService
  property_count: 8
  slug: kong-catalogservice
- name: CatalogServiceApiMapping
  property_count: 5
  slug: kong-catalogserviceapimapping
- name: CatalogServiceApiMappingFilterParameters
  property_count: 1
  slug: kong-catalogserviceapimappingfilterparameters
- name: CatalogServiceFilterParameters
  property_count: 7
  slug: kong-catalogservicefilterparameters
- name: CatalogServiceRef
  property_count: 3
  slug: kong-catalogserviceref
- name: CatalogServiceScorecard
  property_count: 9
  slug: kong-catalogservicescorecard
- name: CatalogServiceScorecardCriteria
  property_count: 11
  slug: kong-catalogservicescorecardcriteria
- name: Certificate
  property_count: 9
  slug: kong-certificate
- name: CertificateMetadata
  property_count: 10
  slug: kong-certificatemetadata
- name: Chart
  property_count: 0
  slug: kong-chart
- name: ChartTile
  property_count: 3
  slug: kong-charttile
- name: Choropleth map chart
  property_count: 2
  slug: kong-choroplethmapchart
- name: Client Credentials Application
  property_count: 13
  slug: kong-clientcredentialsapplication
- name: ClientSecretCredentialListItem
  property_count: 6
  slug: kong-clientsecretcredentiallistitem
- name: CloudGatewaysStringFieldFilterOverride
  property_count: 5
  slug: kong-cloudgatewaysstringfieldfilteroverride
- name: ConfigStore
  property_count: 4
  slug: kong-configstore
- name: ConfigStoreSecret
  property_count: 4
  slug: kong-configstoresecret
- name: Cloud Gateway Configuration Data-Plane Group
  property_count: 12
  slug: kong-configurationdataplanegroup
- name: ConfigurationDataPlaneGroupAutoscale
  property_count: 0
  slug: kong-configurationdataplanegroupautoscale
- name: Configuration Autoscale Autopilot
  property_count: 3
  slug: kong-configurationdataplanegroupautoscaleautopilot
- name: Configuration Autoscale Static
  property_count: 3
  slug: kong-configurationdataplanegroupautoscalestatic
- name: Configuration Data-Plane Group Config Item
  property_count: 5
  slug: kong-configurationdataplanegroupconfig
- name: Configuration Data-Plane Group Environment
  property_count: 0
  slug: kong-configurationdataplanegroupenvironment
- name: Configuration Data-Plane Group Environment Field
  property_count: 2
  slug: kong-configurationdataplanegroupenvironmentfield
- name: ConfigurationFilterParameters
  property_count: 4
  slug: kong-configurationfilterparameters
- name: ConfigurationId
  property_count: 0
  slug: kong-configurationid
- name: ConfigurationKind
  property_count: 0
  slug: kong-configurationkind
- name: Configuration
  property_count: 11
  slug: kong-configurationmanifest
- name: ConfigurationsFilterParameters
  property_count: 2
  slug: kong-configurationsfilterparameters
- name: ConflictError
  property_count: 5
  slug: kong-conflicterror
- name: ConfluentConsumePlugin
  property_count: 0
  slug: kong-confluentconsumeplugin
- name: ConfluentConsumePluginConfig
  property_count: 6
  slug: kong-confluentconsumepluginconfig
- name: ConfluentPlugin
  property_count: 0
  slug: kong-confluentplugin
- name: ConfluentPluginConfig
  property_count: 6
  slug: kong-confluentpluginconfig
- name: ConsumeFailureMode
  property_count: 0
  slug: kong-consumefailuremode
- name: ConsumeKeyValidationAction
  property_count: 0
  slug: kong-consumekeyvalidationaction
- name: Consumer
  property_count: 6
  slug: kong-consumer
- name: ConsumerGroup
  property_count: 5
  slug: kong-consumergroup
- name: ConsumerGroupInsideWrapper
  property_count: 1
  slug: kong-consumergroupinsidewrapper
- name: ConsumeValueValidationAction
  property_count: 0
  slug: kong-consumevaluevalidationaction
- name: ContainerSpec
  property_count: 1
  slug: kong-containerspec
- name: ControlPlane
  property_count: 7
  slug: kong-controlplane
- name: ControlPlaneAddOnOwner
  property_count: 3
  slug: kong-controlplaneaddonowner
- name: ControlPlaneFilterParameters
  property_count: 4
  slug: kong-controlplanefilterparameters
- name: Control-Plane Geo
  property_count: 0
  slug: kong-controlplanegeo
- name: ControlPlaneGeoFieldEqualsFilter
  property_count: 0
  slug: kong-controlplanegeofieldequalsfilter
- name: ControlPlaneGeoFieldFilter
  property_count: 0
  slug: kong-controlplanegeofieldfilter
- name: ControlPlaneGeoFieldNotEqualsFilter
  property_count: 1
  slug: kong-controlplanegeofieldnotequalsfilter
- name: ControlPlaneGeoFieldOrEqualityFilter
  property_count: 1
  slug: kong-controlplanegeofieldorequalityfilter
- name: ControlPlaneGroupAddOnOwner
  property_count: 3
  slug: kong-controlplanegroupaddonowner
- name: ControlPlaneId
  property_count: 0
  slug: kong-controlplaneid
- name: CorrelationIdPlugin
  property_count: 0
  slug: kong-correlationidplugin
- name: CorrelationIdPluginConfig
  property_count: 6
  slug: kong-correlationidpluginconfig
- name: CorsPlugin
  property_count: 0
  slug: kong-corsplugin
- name: CorsPluginConfig
  property_count: 5
  slug: kong-corspluginconfig
- name: CreateAddOnConfig
  property_count: 0
  slug: kong-createaddonconfig
- name: CreateAddOnRequest
  property_count: 3
  slug: kong-createaddonrequest
- name: CreateAppAuthStrategyRequest
  property_count: 0
  slug: kong-createappauthstrategyrequest
- name: CreateAppAuthStrategyResponse
  property_count: 0
  slug: kong-createappauthstrategyresponse
- name: AWS Resource Endpoint Gateway
  property_count: 3
  slug: kong-createawsresourceendpointgateway
- name: CreateAWSRoleDelegationAuthCredential
  property_count: 2
  slug: kong-createawsroledelegationauthcredential
- name: AWS Transit Gateway
  property_count: 4
  slug: kong-createawstransitgateway
- name: AWS VPC Peering Gateway
  property_count: 4
  slug: kong-createawsvpcpeeringgateway
- name: Azure Transit Gateway
  property_count: 3
  slug: kong-createazuretransitgateway
- name: Azure Virtual Hub Peering Gateway
  property_count: 3
  slug: kong-createazurevhubpeeringgateway
- name: CreateBillingProfileRequest
  property_count: 7
  slug: kong-createbillingprofilerequest
- name: CreateCatalogResourceMapping
  property_count: 2
  slug: kong-createcatalogresourcemapping
- name: CreateCatalogResourceMappingResourceByConfig
  property_count: 3
  slug: kong-createcatalogresourcemappingresourcebyconfig
- name: CreateCatalogService
  property_count: 5
  slug: kong-createcatalogservice
- name: Create Config Store Request
  property_count: 1
  slug: kong-createconfigstore
- name: CreateConfigStoreSecret
  property_count: 2
  slug: kong-createconfigstoresecret
- name: CreateConfigurationDataPlaneGroup
  property_count: 5
  slug: kong-createconfigurationdataplanegroup
- name: CreateConfigurationRequest
  property_count: 6
  slug: kong-createconfigurationrequest
- name: CreateControlPlaneRequest
  property_count: 7
  slug: kong-createcontrolplanerequest
- name: CreateCustomDomainRequest
  property_count: 4
  slug: kong-createcustomdomainrequest
- name: CreateCustomerRequest
  property_count: 8
  slug: kong-createcustomerrequest
- name: CreatedAt
  property_count: 0
  slug: kong-createdat
- name: DcrConfigAuth0InRequest
  property_count: 4
  slug: kong-createdcrconfigauth0inrequest
- name: DcrConfigAzureAdInRequest
  property_count: 2
  slug: kong-createdcrconfigazureadinrequest
- name: DcrConfigCurityInRequest
  property_count: 2
  slug: kong-createdcrconfigcurityinrequest
- name: CreateDcrConfigHttpInRequest
  property_count: 5
  slug: kong-createdcrconfighttpinrequest
- name: DcrConfigOktaInRequest
  property_count: 1
  slug: kong-createdcrconfigoktainrequest
- name: CreateDcrProviderRequest
  property_count: 0
  slug: kong-createdcrproviderrequest
- name: CreateDcrProviderRequestAuth0
  property_count: 6
  slug: kong-createdcrproviderrequestauth0
- name: CreateDcrProviderRequestAzureAd
  property_count: 6
  slug: kong-createdcrproviderrequestazuread
- name: CreateDcrProviderRequestCurity
  property_count: 6
  slug: kong-createdcrproviderrequestcurity
- name: CreateDcrProviderRequestHttp
  property_count: 6
  slug: kong-createdcrproviderrequesthttp
- name: CreateDcrProviderRequestOkta
  property_count: 6
  slug: kong-createdcrproviderrequestokta
- name: CreateDcrProviderResponse
  property_count: 0
  slug: kong-createdcrproviderresponse
- name: CreateGatewayRequest
  property_count: 4
  slug: kong-creategatewayrequest
- name: GCP VPC Peering Transit Gateway
  property_count: 3
  slug: kong-creategcpvpcpeeringtransitgateway
- name: CreateGitHubAppInstallationCredential
  property_count: 2
  slug: kong-creategithubappinstallationcredential
- name: Identity Provider
  property_count: 4
  slug: kong-createidentityprovider
- name: CreateIntegrationInstance
  property_count: 6
  slug: kong-createintegrationinstance
- name: CreateIntegrationInstanceAuthCredential
  property_count: 0
  slug: kong-createintegrationinstanceauthcredential
- name: CreateManagedCacheAddOnConfig
  property_count: 2
  slug: kong-createmanagedcacheaddonconfig
- name: CreateMCPServerRequest
  property_count: 5
  slug: kong-createmcpserverrequest
- name: CreateMeterRequest
  property_count: 9
  slug: kong-createmeterrequest
- name: CreateMultiKeyAuthCredential
  property_count: 2
  slug: kong-createmultikeyauthcredential
- name: CreateNetworkRequest
  property_count: 6
  slug: kong-createnetworkrequest
- name: CreateOAuthCredential
  property_count: 2
  slug: kong-createoauthcredential
- name: CreatePortalCustomDomainRequest
  property_count: 3
  slug: kong-createportalcustomdomainrequest
- name: CreatePortalCustomDomainSSL
  property_count: 0
  slug: kong-createportalcustomdomainssl
- name: http
  property_count: 1
  slug: kong-createportalcustomdomainsslstandard
- name: custom_certificate
  property_count: 4
  slug: kong-createportalcustomdomainsslwithcustomcertificate
- name: CreatePortalIdpTeamGroupMappingRequest
  property_count: 2
  slug: kong-createportalidpteamgroupmappingrequest
- name: CreatePortalPageRequest
  property_count: 7
  slug: kong-createportalpagerequest
- name: CreatePortalSnippetRequest
  property_count: 6
  slug: kong-createportalsnippetrequest
- name: CreatePrivateDnsRequest
  property_count: 2
  slug: kong-createprivatednsrequest
- name: CreateScorecard
  property_count: 5
  slug: kong-createscorecard
- name: CreateScorecardCriteria
  property_count: 5
  slug: kong-createscorecardcriteria
- name: CreateTransitGatewayRequest
  property_count: 0
  slug: kong-createtransitgatewayrequest
- name: CredentialListItem
  property_count: 0
  slug: kong-credentiallistitem
- name: CriteriaEvaluationErrorResult
  property_count: 2
  slug: kong-criteriaevaluationerrorresult
- name: CriteriaEvaluationRelationMap
  property_count: 3
  slug: kong-criteriaevaluationrelationmap
- name: CriteriaEvaluationRelationResult
  property_count: 3
  slug: kong-criteriaevaluationrelationresult
- name: CriteriaEvaluationResultDetails
  property_count: 2
  slug: kong-criteriaevaluationresultdetails
- name: CriteriaParameters
  property_count: 0
  slug: kong-criteriaparameters
- name: CriteriaTemplate
  property_count: 8
  slug: kong-criteriatemplate
- name: CriteriaTemplateFilterParameters
  property_count: 4
  slug: kong-criteriatemplatefilterparameters
- name: CriteriaTemplateName
  property_count: 0
  slug: kong-criteriatemplatename
- name: CriteriaTemplateSchema
  property_count: 0
  slug: kong-criteriatemplateschema
- name: CursorMeta
  property_count: 1
  slug: kong-cursormeta
- name: CursorMetaPage
  property_count: 5
  slug: kong-cursormetapage
- name: CursorMetaWithSizeAndTotal
  property_count: 3
  slug: kong-cursormetawithsizeandtotal
- name: CursorPageParameters
  property_count: 3
  slug: kong-cursorpageparameters
- name: CursorPaginatedMetaWithSizeAndTotal
  property_count: 1
  slug: kong-cursorpaginatedmetawithsizeandtotal
- name: Custom Domain
  property_count: 12
  slug: kong-customdomain
- name: CustomDomainId
  property_count: 0
  slug: kong-customdomainid
- name: CustomDomainKind
  property_count: 0
  slug: kong-customdomainkind
- name: Custom Domain Name
  property_count: 0
  slug: kong-customdomainname
- name: Custom Domain Online Property Status
  property_count: 0
  slug: kong-customdomainonlinepropertystatus
- name: Custom Domain Online Status
  property_count: 2
  slug: kong-customdomainonlinestatus
- name: CustomDomainsFilterParameters
  property_count: 4
  slug: kong-customdomainsfilterparameters
- name: Custom Domain State
  property_count: 0
  slug: kong-customdomainstate
- name: CustomDomainStateFieldEqualsFilter
  property_count: 0
  slug: kong-customdomainstatefieldequalsfilter
- name: CustomDomainStateFieldFilter
  property_count: 0
  slug: kong-customdomainstatefieldfilter
- name: CustomDomainStateFieldNotEqualsFilter
  property_count: 1
  slug: kong-customdomainstatefieldnotequalsfilter
- name: CustomDomainStateFieldOrEqualityFilter
  property_count: 1
  slug: kong-customdomainstatefieldorequalityfilter
- name: CustomerPagePaginatedResponse
  property_count: 2
  slug: kong-customerpagepaginatedresponse
- name: CustomFields
  property_count: 0
  slug: kong-customfields
- name: CustomPlugin
  property_count: 7
  slug: kong-customplugin
- name: Dashboard
  property_count: 2
  slug: kong-dashboard
- name: Dashboard Filter Parameters
  property_count: 5
  slug: kong-dashboardfilterparameters
- name: Dashboard Request
  property_count: 7
  slug: kong-dashboardresponse
- name: Dashboard Request
  property_count: 3
  slug: kong-dashboardupdaterequest
- name: DatadogPlugin
  property_count: 0
  slug: kong-datadogplugin
- name: DatadogPluginConfig
  property_count: 6
  slug: kong-datadogpluginconfig
- name: DatakitPlugin
  property_count: 0
  slug: kong-datakitplugin
- name: DatakitPluginConfig
  property_count: 7
  slug: kong-datakitpluginconfig
- name: DataPlaneClientCertificate
  property_count: 5
  slug: kong-dataplaneclientcertificate
- name: DataPlaneGroupId
  property_count: 0
  slug: kong-dataplanegroupid
- name: RFC3339 Date-Time
  property_count: 0
  slug: kong-datetime
- name: DateTimeFieldFilter
  property_count: 0
  slug: kong-datetimefieldfilter
- name: DcrBaseUrl
  property_count: 0
  slug: kong-dcrbaseurl
- name: DcrConfigAuth0InResponse
  property_count: 3
  slug: kong-dcrconfigauth0inresponse
- name: DcrConfigAzureAdInResponse
  property_count: 1
  slug: kong-dcrconfigazureadinresponse
- name: DcrConfigCurityInResponse
  property_count: 1
  slug: kong-dcrconfigcurityinresponse
- name: DcrConfigHttpInResponse
  property_count: 4
  slug: kong-dcrconfighttpinresponse
- name: DcrConfigOktaInResponse
  property_count: 0
  slug: kong-dcrconfigoktainresponse
- name: DcrConfigPropertyAllowMultipleCredentials
  property_count: 0
  slug: kong-dcrconfigpropertyallowmultiplecredentials
- name: DcrConfigPropertyApiKey
  property_count: 0
  slug: kong-dcrconfigpropertyapikey
- name: DcrConfigPropertyInitialDcrToken
  property_count: 0
  slug: kong-dcrconfigpropertydcrtoken
- name: DcrConfigPropertyDisableEventHooks
  property_count: 0
  slug: kong-dcrconfigpropertydisableeventhooks
- name: DcrConfigPropertyDisableRefreshSecret
  property_count: 0
  slug: kong-dcrconfigpropertydisablerefreshsecret
- name: DcrConfigPropertyInitialClientAudience
  property_count: 0
  slug: kong-dcrconfigpropertyinitialclientaudience
- name: DcrConfigPropertyInitialClientId
  property_count: 0
  slug: kong-dcrconfigpropertyinitialclientid
- name: DcrConfigPropertyInitialClientSecret
  property_count: 0
  slug: kong-dcrconfigpropertyinitialclientsecret
- name: DCR provider - Auth0
  property_count: 2
  slug: kong-dcrproviderauth0
- name: DCR provider - Azure AD
  property_count: 2
  slug: kong-dcrproviderazuread
- name: DcrProviderBase
  property_count: 10
  slug: kong-dcrproviderbase
- name: DCR provider - Curity
  property_count: 2
  slug: kong-dcrprovidercurity
- name: DcrProviderDisplayName
  property_count: 0
  slug: kong-dcrproviderdisplayname
- name: DCR provider - HTTP
  property_count: 2
  slug: kong-dcrproviderhttp
- name: DcrProviderName
  property_count: 0
  slug: kong-dcrprovidername
- name: DCR provider - OKTA
  property_count: 2
  slug: kong-dcrproviderokta
- name: DcrProviderResponse
  property_count: 0
  slug: kong-dcrproviderresponse
- name: DecryptionRecordPart
  property_count: 0
  slug: kong-decryptionrecordpart
- name: DefaultContent
  property_count: 2
  slug: kong-defaultcontent
- name: DefaultEmailTemplate
  property_count: 4
  slug: kong-defaultemailtemplate
- name: DefaultEmailTemplateContent
  property_count: 4
  slug: kong-defaultemailtemplatecontent
- name: Default Resource Configuration
  property_count: 8
  slug: kong-defaultresourceconfiguration
- name: DefaultResourceConfigurationId
  property_count: 0
  slug: kong-defaultresourceconfigurationid
- name: Default Resource Quota
  property_count: 8
  slug: kong-defaultresourcequota
- name: DefaultResourceQuotaId
  property_count: 0
  slug: kong-defaultresourcequotaid
- name: DefaultSubscription
  property_count: 2
  slug: kong-defaultsubscription
- name: Degraphql_route
  property_count: 7
  slug: kong-degraphql-route
- name: Degraphql_routeWithoutParents
  property_count: 7
  slug: kong-degraphql-routewithoutparents
- name: DegraphqlPlugin
  property_count: 0
  slug: kong-degraphqlplugin
- name: DegraphqlPluginConfig
  property_count: 5
  slug: kong-degraphqlpluginconfig
- name: ResourceDescription
  property_count: 0
  slug: kong-description
- name: DeveloperStatus
  property_count: 0
  slug: kong-developerstatus
- name: DNSRecord
  property_count: 3
  slug: kong-dnsrecord
- name: Donut chart
  property_count: 2
  slug: kong-donutchart
- name: EmailDelivery
  property_count: 5
  slug: kong-emaildelivery
- name: EmailDeliveryUpdatePayload
  property_count: 3
  slug: kong-emaildeliveryupdatepayload
- name: EmailDomain
  property_count: 5
  slug: kong-emaildomain
- name: EmailDomainFilterParameters
  property_count: 2
  slug: kong-emaildomainfilterparameters
- name: EmailDomainPayload
  property_count: 1
  slug: kong-emaildomainpayload
- name: EmailDomainVerification
  property_count: 3
  slug: kong-emaildomainverification
- name: EmailTemplate
  property_count: 8
  slug: kong-emailtemplate
- name: EmailTemplateContent
  property_count: 4
  slug: kong-emailtemplatecontent
- name: EmailTemplateName
  property_count: 0
  slug: kong-emailtemplatename
- name: EmailTemplateVariable
  property_count: 4
  slug: kong-emailtemplatevariable
- name: EmailTemplateVariableName
  property_count: 0
  slug: kong-emailtemplatevariablename
- name: EmailTemplateVariablesList
  property_count: 1
  slug: kong-emailtemplatevariableslist
- name: EmailVerificationStatus
  property_count: 0
  slug: kong-emailverificationstatus
- name: EncryptionFailureMode
  property_count: 0
  slug: kong-encryptionfailuremode
- name: EncryptionKey
  property_count: 0
  slug: kong-encryptionkey
- name: EncryptionKeyAWS
  property_count: 2
  slug: kong-encryptionkeyaws
- name: EncryptionKeyStatic
  property_count: 2
  slug: kong-encryptionkeystatic
- name: EncryptionKeyStaticReference
  property_count: 0
  slug: kong-encryptionkeystaticreference
- name: EncryptionKeyStaticReferenceById
  property_count: 1
  slug: kong-encryptionkeystaticreferencebyid
- name: EncryptionKeyStaticReferenceByName
  property_count: 1
  slug: kong-encryptionkeystaticreferencebyname
- name: EncryptionRecordPart
  property_count: 0
  slug: kong-encryptionrecordpart
- name: Entity Type
  property_count: 0
  slug: kong-entitytype
- name: EntityTypes
  property_count: 0
  slug: kong-entitytypes
- name: EnumConfigFieldSchema
  property_count: 7
  slug: kong-enumconfigfieldschema
- name: EventGatewayACLOperation
  property_count: 1
  slug: kong-eventgatewayacloperation
- name: EventGatewayACLPolicyConfig
  property_count: 1
  slug: kong-eventgatewayaclpolicyconfig
- name: EventGatewayACLResourceName
  property_count: 1
  slug: kong-eventgatewayaclresourcename
- name: EventGatewayACLRule
  property_count: 4
  slug: kong-eventgatewayaclrule
- name: EventGatewayACLRuleResourceNamesDynamicArray
  property_count: 0
  slug: kong-eventgatewayaclruleresourcenamesdynamicarray
- name: EventGatewayACLRuleResourceNamesStaticArray
  property_count: 0
  slug: kong-eventgatewayaclruleresourcenamesstaticarray
- name: ACL
  property_count: 7
  slug: kong-eventgatewayaclspolicy
- name: EventGatewayAWSKeySource
  property_count: 1
  slug: kong-eventgatewayawskeysource
- name: EventGatewayClusterPolicyModify
  property_count: 0
  slug: kong-eventgatewayclusterpolicymodify
- name: EventGatewayConsumePolicyCreate
  property_count: 0
  slug: kong-eventgatewayconsumepolicycreate
- name: EventGatewayConsumePolicyUpdate
  property_count: 0
  slug: kong-eventgatewayconsumepolicyupdate
- name: Schema Validation
  property_count: 7
  slug: kong-eventgatewayconsumeschemavalidationpolicy
- name: EventGatewayDataPlaneCertificate
  property_count: 7
  slug: kong-eventgatewaydataplanecertificate
- name: Decrypt
  property_count: 7
  slug: kong-eventgatewaydecryptpolicy
- name: EventGatewayDecryptPolicyConfig
  property_count: 3
  slug: kong-eventgatewaydecryptpolicyconfig
- name: EventGatewayEncryptConfig
  property_count: 3
  slug: kong-eventgatewayencryptconfig
- name: Encrypt
  property_count: 7
  slug: kong-eventgatewayencryptpolicy
- name: EventGatewayInfo
  property_count: 10
  slug: kong-eventgatewayinfo
- name: EventGatewayKeySource
  property_count: 0
  slug: kong-eventgatewaykeysource
- name: EventGatewayListener
  property_count: 8
  slug: kong-eventgatewaylistener
- name: EventGatewayListenerAddresses
  property_count: 0
  slug: kong-eventgatewaylisteneraddresses
- name: EventGatewayListenerPolicy
  property_count: 10
  slug: kong-eventgatewaylistenerpolicy
- name: EventGatewayListenerPolicyCreate
  property_count: 0
  slug: kong-eventgatewaylistenerpolicycreate
- name: EventGatewayListenerPolicyPatch
  property_count: 4
  slug: kong-eventgatewaylistenerpolicypatch
- name: EventGatewayListenerPolicyUpdate
  property_count: 0
  slug: kong-eventgatewaylistenerpolicyupdate
- name: EventGatewayListenerPort
  property_count: 0
  slug: kong-eventgatewaylistenerport
- name: EventGatewayListenerPorts
  property_count: 0
  slug: kong-eventgatewaylistenerports
- name: EventGatewayModifyHeaderAction
  property_count: 0
  slug: kong-eventgatewaymodifyheaderaction
- name: EventGatewayModifyHeaderRemoveAction
  property_count: 2
  slug: kong-eventgatewaymodifyheaderremoveaction
- name: EventGatewayModifyHeaderSetAction
  property_count: 3
  slug: kong-eventgatewaymodifyheadersetaction
- name: Modify Headers
  property_count: 7
  slug: kong-eventgatewaymodifyheaderspolicy
- name: Modify headers
  property_count: 8
  slug: kong-eventgatewaymodifyheaderspolicycreate
- name: EventGatewayNodeError
  property_count: 2
  slug: kong-eventgatewaynodeerror
- name: EventGatewayParsedRecordDecryptFieldsConfig
  property_count: 3
  slug: kong-eventgatewayparsedrecorddecryptfieldsconfig
- name: Decrypt Parsed Record Fields
  property_count: 7
  slug: kong-eventgatewayparsedrecorddecryptfieldspolicy
- name: Decrypt Parsed Record Fields
  property_count: 8
  slug: kong-eventgatewayparsedrecorddecryptfieldspolicycreate
- name: EventGatewayParsedRecordDecryptionSelector
  property_count: 1
  slug: kong-eventgatewayparsedrecorddecryptionselector
- name: EventGatewayParsedRecordEncryptFieldsConfig
  property_count: 2
  slug: kong-eventgatewayparsedrecordencryptfieldsconfig
- name: Encrypt Parsed Record
  property_count: 7
  slug: kong-eventgatewayparsedrecordencryptfieldspolicy
- name: Encrypt Parsed Record Fields
  property_count: 8
  slug: kong-eventgatewayparsedrecordencryptfieldspolicycreate
- name: EventGatewayParsedRecordEncryptionSelector
  property_count: 2
  slug: kong-eventgatewayparsedrecordencryptionselector
- name: EventGatewayPolicy
  property_count: 11
  slug: kong-eventgatewaypolicy
- name: EventGatewayPolicyPatch
  property_count: 5
  slug: kong-eventgatewaypolicypatch
- name: EventGatewayPolicyReference
  property_count: 0
  slug: kong-eventgatewaypolicyreference
- name: EventGatewayProducePolicyCreate
  property_count: 0
  slug: kong-eventgatewayproducepolicycreate
- name: EventGatewayProducePolicyUpdate
  property_count: 0
  slug: kong-eventgatewayproducepolicyupdate
- name: Schema Validation
  property_count: 7
  slug: kong-eventgatewayproduceschemavalidationpolicy
- name: EventGatewayProduceSchemaValidationPolicyConfig
  property_count: 0
  slug: kong-eventgatewayproduceschemavalidationpolicyconfig
- name: EventGatewayProduceSchemaValidationPolicyJsonConfig
  property_count: 4
  slug: kong-eventgatewayproduceschemavalidationpolicyjsonconfig
- name: EventGatewayProduceSchemaValidationPolicySchemaRegistryConfig
  property_count: 4
  slug: kong-eventgatewayproduceschemavalidationpolicyschemaregistryconfi
- name: EventGatewaySkipRecordPolicy
  property_count: 6
  slug: kong-eventgatewayskiprecordpolicy
- name: Skip Record
  property_count: 7
  slug: kong-eventgatewayskiprecordpolicycreate
- name: EventGatewayStaticKey
  property_count: 7
  slug: kong-eventgatewaystatickey
- name: EventGatewayStaticKeyCreate
  property_count: 4
  slug: kong-eventgatewaystatickeycreate
- name: EventGatewayStaticKeySource
  property_count: 1
  slug: kong-eventgatewaystatickeysource
- name: TLS Listener
  property_count: 6
  slug: kong-eventgatewaytlslistenerpolicy
- name: EventGatewayTLSListenerPolicyConfig
  property_count: 4
  slug: kong-eventgatewaytlslistenerpolicyconfig
- name: EventGatewayTLSListenerPolicyConfigSensitiveDataAware
  property_count: 4
  slug: kong-eventgatewaytlslistenerpolicyconfigsensitivedataaware
- name: EventGatewayTLSListenerSensitiveDataAwarePolicy
  property_count: 6
  slug: kong-eventgatewaytlslistenersensitivedataawarepolicy
- name: EventSubscription
  property_count: 5
  slug: kong-eventsubscription
- name: EventSubscriptionResponse
  property_count: 9
  slug: kong-eventsubscriptionresponse
- name: ExitTransformerPlugin
  property_count: 0
  slug: kong-exittransformerplugin
- name: ExitTransformerPluginConfig
  property_count: 6
  slug: kong-exittransformerpluginconfig
- name: ExpiresAt
  property_count: 0
  slug: kong-expiresat
- name: External Resource Key
  property_count: 0
  slug: kong-externalresourcekey
- name: FileLogPlugin
  property_count: 0
  slug: kong-filelogplugin
- name: FileLogPluginConfig
  property_count: 6
  slug: kong-filelogpluginconfig
- name: FilterApplications
  property_count: 3
  slug: kong-filterapplications
- name: ForbiddenError
  property_count: 5
  slug: kong-forbiddenerror
- name: ForwardProxyPlugin
  property_count: 0
  slug: kong-forwardproxyplugin
- name: ForwardProxyPluginConfig
  property_count: 6
  slug: kong-forwardproxypluginconfig
- name: ForwardToClusterByPortMappingConfig
  property_count: 5
  slug: kong-forwardtoclusterbyportmappingconfig
- name: ForwardToClusterBySNIConfig
  property_count: 4
  slug: kong-forwardtoclusterbysniconfig
- name: Forward to Virtual Cluster
  property_count: 6
  slug: kong-forwardtovirtualclusterpolicy
- name: CertificateInput
  property_count: 6
  slug: kong-gateway-admin-certificate-input
- name: CertificateList
  property_count: 3
  slug: kong-gateway-admin-certificate-list
- name: Certificate
  property_count: 9
  slug: kong-gateway-admin-certificate
- name: ConsumerInput
  property_count: 3
  slug: kong-gateway-admin-consumer-input
- name: ConsumerList
  property_count: 3
  slug: kong-gateway-admin-consumer-list
- name: Consumer
  property_count: 6
  slug: kong-gateway-admin-consumer
- name: Error
  property_count: 4
  slug: kong-gateway-admin-error
- name: Healthchecks
  property_count: 3
  slug: kong-gateway-admin-healthchecks
- name: NodeInfo
  property_count: 8
  slug: kong-gateway-admin-node-info
- name: NodeStatus
  property_count: 4
  slug: kong-gateway-admin-node-status
- name: PluginInput
  property_count: 11
  slug: kong-gateway-admin-plugin-input
- name: PluginList
  property_count: 3
  slug: kong-gateway-admin-plugin-list
- name: Plugin
  property_count: 14
  slug: kong-gateway-admin-plugin
- name: RouteInput
  property_count: 20
  slug: kong-gateway-admin-route-input
- name: RouteList
  property_count: 3
  slug: kong-gateway-admin-route-list
- name: Route
  property_count: 23
  slug: kong-gateway-admin-route
- name: ServiceInput
  property_count: 16
  slug: kong-gateway-admin-service-input
- name: ServiceList
  property_count: 3
  slug: kong-gateway-admin-service-list
- name: Service
  property_count: 19
  slug: kong-gateway-admin-service
- name: TargetInput
  property_count: 3
  slug: kong-gateway-admin-target-input
- name: TargetList
  property_count: 3
  slug: kong-gateway-admin-target-list
- name: Target
  property_count: 7
  slug: kong-gateway-admin-target
- name: UpstreamInput
  property_count: 16
  slug: kong-gateway-admin-upstream-input
- name: UpstreamList
  property_count: 3
  slug: kong-gateway-admin-upstream-list
- name: Upstream
  property_count: 19
  slug: kong-gateway-admin-upstream
- name: GatewayDescription
  property_count: 0
  slug: kong-gatewaydescription
- name: GatewayName
  property_count: 0
  slug: kong-gatewayname
- name: GatewayNode
  property_count: 7
  slug: kong-gatewaynode
- name: GatewaySecret
  property_count: 0
  slug: kong-gatewaysecret
- name: GatewaySecretReferenceOrLiteral
  property_count: 0
  slug: kong-gatewaysecretreferenceorliteral
- name: GatewayUnauthorizedError
  property_count: 2
  slug: kong-gatewayunauthorizederror
- name: Gateway Version
  property_count: 0
  slug: kong-gatewayversion
- name: GCP Private Hosted Zone Attachment Config
  property_count: 4
  slug: kong-gcpprivatehostedzoneattachmentconfig
- name: GcpPrivateHostedZoneResponse
  property_count: 8
  slug: kong-gcpprivatehostedzoneresponse
- name: GCP VPC Peering Attachment Config
  property_count: 3
  slug: kong-gcpvpcpeeringattachmentconfig
- name: GCP VPC Peering Transit Gateway
  property_count: 9
  slug: kong-gcpvpcpeeringgatewayresponse
- name: GetAppAuthStrategyResponse
  property_count: 0
  slug: kong-getappauthstrategyresponse
- name: GetApplicationRegistrationResponse
  property_count: 0
  slug: kong-getapplicationregistrationresponse
- name: GetApplicationResponse
  property_count: 0
  slug: kong-getapplicationresponse
- name: GitHubAppInstallationAuth
  property_count: 2
  slug: kong-githubappinstallationauth
- name: GitHubAppInstallationCredential
  property_count: 8
  slug: kong-githubappinstallationcredential
- name: GoneError
  property_count: 5
  slug: kong-goneerror
- name: GoogleAnalytics4Integration
  property_count: 3
  slug: kong-googleanalytics4integration
- name: GoogleAnalytics4IntegrationConfigProperties
  property_count: 2
  slug: kong-googleanalytics4integrationconfigproperties
- name: GoogleTagManagerIntegration
  property_count: 3
  slug: kong-googletagmanagerintegration
- name: GoogleTagManagerIntegrationConfigProperties
  property_count: 9
  slug: kong-googletagmanagerintegrationconfigproperties
- name: Granularity
  property_count: 0
  slug: kong-granularity
- name: GraphQLCostDecoration
  property_count: 8
  slug: kong-graphqlcostdecoration
- name: GraphQLCostDecorationWithoutParents
  property_count: 8
  slug: kong-graphqlcostdecorationwithoutparents
- name: GraphqlProxyCacheAdvancedPlugin
  property_count: 0
  slug: kong-graphqlproxycacheadvancedplugin
- name: GraphqlProxyCacheAdvancedPluginConfig
  property_count: 6
  slug: kong-graphqlproxycacheadvancedpluginconfig
- name: GraphqlRateLimitingAdvancedPlugin
  property_count: 0
  slug: kong-graphqlratelimitingadvancedplugin
- name: GraphqlRateLimitingAdvancedPluginConfig
  property_count: 6
  slug: kong-graphqlratelimitingadvancedpluginconfig
- name: Group
  property_count: 5
  slug: kong-group
- name: GroupConflict
  property_count: 3
  slug: kong-groupconflict
- name: GroupConflictResource
  property_count: 2
  slug: kong-groupconflictresource
- name: GroupMembership
  property_count: 1
  slug: kong-groupmembership
- name: GroupMemberStatus
  property_count: 1
  slug: kong-groupmemberstatus
- name: GroupRole
  property_count: 5
  slug: kong-grouprole
- name: GroupStatus
  property_count: 5
  slug: kong-groupstatus
- name: GrpcGatewayPlugin
  property_count: 0
  slug: kong-grpcgatewayplugin
- name: GrpcGatewayPluginConfig
  property_count: 6
  slug: kong-grpcgatewaypluginconfig
- name: GrpcWebPlugin
  property_count: 0
  slug: kong-grpcwebplugin
- name: GrpcWebPluginConfig
  property_count: 6
  slug: kong-grpcwebpluginconfig
- name: HasApisSelector
  property_count: 2
  slug: kong-hasapisselector
- name: HasDocsSelector
  property_count: 2
  slug: kong-hasdocsselector
- name: HasLabelKeySelector
  property_count: 2
  slug: kong-haslabelkeyselector
- name: HasRelationshipSelectorOperator
  property_count: 0
  slug: kong-hasrelationshipselectoroperator
- name: HasResourcesSelector
  property_count: 2
  slug: kong-hasresourcesselector
- name: HasSelectorParams
  property_count: 2
  slug: kong-hasselectorparams
- name: HeaderCertAuthPlugin
  property_count: 0
  slug: kong-headercertauthplugin
- name: HeaderCertAuthPluginConfig
  property_count: 5
  slug: kong-headercertauthpluginconfig
- name: HMACAuth
  property_count: 6
  slug: kong-hmacauth
- name: HmacAuthPlugin
  property_count: 0
  slug: kong-hmacauthplugin
- name: HmacAuthPluginConfig
  property_count: 5
  slug: kong-hmacauthpluginconfig
- name: HMACAuthWithoutParents
  property_count: 6
  slug: kong-hmacauthwithoutparents
- name: HttpLogPlugin
  property_count: 0
  slug: kong-httplogplugin
- name: HttpLogPluginConfig
  property_count: 6
  slug: kong-httplogpluginconfig
- name: Identity Provider
  property_count: 7
  slug: kong-identityprovider
- name: Identity Provider Enabled Property
  property_count: 0
  slug: kong-identityproviderenabled
- name: Identity Provider Login Path Property
  property_count: 0
  slug: kong-identityproviderloginpath
- name: IdentityProviderType
  property_count: 0
  slug: kong-identityprovidertype
- name: IDFieldFilter
  property_count: 3
  slug: kong-idfieldfilter
- name: IdP Configuration
  property_count: 5
  slug: kong-idp
- name: IDPMappingEnabled
  property_count: 0
  slug: kong-idpmappingenabled
- name: IdpTeamGroupMapping
  property_count: 5
  slug: kong-idpteamgroupmapping
- name: ImageDataUri
  property_count: 0
  slug: kong-imagedatauri
- name: ImageGIFDataUri
  property_count: 0
  slug: kong-imagegifdatauri
- name: ImageICODataUri
  property_count: 0
  slug: kong-imageicodatauri
- name: ImageJPGDataUri
  property_count: 0
  slug: kong-imagejpgdatauri
- name: ImagePNGDataUri
  property_count: 0
  slug: kong-imagepngdatauri
- name: ImageSVGDataUri
  property_count: 0
  slug: kong-imagesvgdatauri
- name: ImageTypeSchema
  property_count: 0
  slug: kong-imagetypeschema
- name: InjectionProtectionPlugin
  property_count: 0
  slug: kong-injectionprotectionplugin
- name: InjectionProtectionPluginConfig
  property_count: 5
  slug: kong-injectionprotectionpluginconfig
- name: Instance Type
  property_count: 4
  slug: kong-instancetype
- name: InstanceTypeName
  property_count: 0
  slug: kong-instancetypename
- name: Instance Types
  property_count: 0
  slug: kong-instancetypes
- name: IntegrationInstance
  property_count: 10
  slug: kong-integrationinstance
- name: IntegrationInstanceAuthConfig
  property_count: 0
  slug: kong-integrationinstanceauthconfig
- name: IntegrationInstanceAuthCredential
  property_count: 0
  slug: kong-integrationinstanceauthcredential
- name: IntegrationInstanceConfig
  property_count: 0
  slug: kong-integrationinstanceconfig
- name: IntegrationInstanceFilterParameters
  property_count: 8
  slug: kong-integrationinstancefilterparameters
- name: IntegrationInstanceRef
  property_count: 3
  slug: kong-integrationinstanceref
- name: IntegrationRef
  property_count: 3
  slug: kong-integrationref
- name: IntegrationRefWithoutInstance
  property_count: 2
  slug: kong-integrationrefwithoutinstance
- name: IntegrationResourceEvent
  property_count: 3
  slug: kong-integrationresourceevent
- name: IntegrationResourceEvents
  property_count: 0
  slug: kong-integrationresourceevents
- name: InvalidParameterChoiceItem
  property_count: 5
  slug: kong-invalidparameterchoiceitem
- name: InvalidParameterDependentItem
  property_count: 5
  slug: kong-invalidparameterdependentitem
- name: InvalidParameterMaximumLength
  property_count: 5
  slug: kong-invalidparametermaximumlength
- name: InvalidParameterMinimumLength
  property_count: 5
  slug: kong-invalidparameterminimumlength
- name: InvalidParameters
  property_count: 0
  slug: kong-invalidparameters
- name: InvalidParameterStandard
  property_count: 4
  slug: kong-invalidparameterstandard
- name: InvalidRules
  property_count: 0
  slug: kong-invalidrules
- name: IPEntries
  property_count: 0
  slug: kong-ipentries
- name: IPEntry
  property_count: 2
  slug: kong-ipentry
- name: IpRestrictionPlugin
  property_count: 0
  slug: kong-iprestrictionplugin
- name: IpRestrictionPluginConfig
  property_count: 7
  slug: kong-iprestrictionpluginconfig
- name: ISO 8601 Duration
  property_count: 0
  slug: kong-iso8601duration
- name: JqPlugin
  property_count: 0
  slug: kong-jqplugin
- name: JqPluginConfig
  property_count: 6
  slug: kong-jqpluginconfig
- name: JsonThreatProtectionPlugin
  property_count: 0
  slug: kong-jsonthreatprotectionplugin
- name: JsonThreatProtectionPluginConfig
  property_count: 5
  slug: kong-jsonthreatprotectionpluginconfig
- name: JweDecryptPlugin
  property_count: 0
  slug: kong-jwedecryptplugin
- name: JweDecryptPluginConfig
  property_count: 5
  slug: kong-jwedecryptpluginconfig
- name: JWT
  property_count: 8
  slug: kong-jwt
- name: JwtPlugin
  property_count: 0
  slug: kong-jwtplugin
- name: JwtPluginConfig
  property_count: 5
  slug: kong-jwtpluginconfig
- name: JwtSignerPlugin
  property_count: 0
  slug: kong-jwtsignerplugin
- name: JwtSignerPluginConfig
  property_count: 5
  slug: kong-jwtsignerpluginconfig
- name: JWTWithoutParents
  property_count: 8
  slug: kong-jwtwithoutparents
- name: KafkaConsumePlugin
  property_count: 0
  slug: kong-kafkaconsumeplugin
- name: KafkaConsumePluginConfig
  property_count: 5
  slug: kong-kafkaconsumepluginconfig
- name: KafkaLogPlugin
  property_count: 0
  slug: kong-kafkalogplugin
- name: KafkaLogPluginConfig
  property_count: 6
  slug: kong-kafkalogpluginconfig
- name: KafkaUpstreamPlugin
  property_count: 0
  slug: kong-kafkaupstreamplugin
- name: KafkaUpstreamPluginConfig
  property_count: 6
  slug: kong-kafkaupstreampluginconfig
- name: Key
  property_count: 10
  slug: kong-key
- name: KeyAuth
  property_count: 6
  slug: kong-keyauth
- name: Key Auth Application
  property_count: 10
  slug: kong-keyauthapplication
- name: KeyAuthEncPlugin
  property_count: 0
  slug: kong-keyauthencplugin
- name: KeyAuthEncPluginConfig
  property_count: 5
  slug: kong-keyauthencpluginconfig
- name: KeyAuthPlugin
  property_count: 0
  slug: kong-keyauthplugin
- name: KeyAuthPluginConfig
  property_count: 5
  slug: kong-keyauthpluginconfig
- name: KeyAuthWithoutParents
  property_count: 6
  slug: kong-keyauthwithoutparents
- name: KeySet
  property_count: 5
  slug: kong-keyset
- name: KeyWithoutParents
  property_count: 10
  slug: kong-keywithoutparents
- name: KongEntitiesResponse
  property_count: 2
  slug: kong-kongentitiesresponse
- name: KongRoute
  property_count: 5
  slug: kong-kongroute
- name: KongService
  property_count: 6
  slug: kong-kongservice
- name: KonnectCPLegacyBadRequestError
  property_count: 1
  slug: kong-konnectcplegacybadrequesterror
- name: Error
  property_count: 1
  slug: kong-konnectcplegacybaseerror
- name: KonnectCPLegacyConflictError
  property_count: 1
  slug: kong-konnectcplegacyconflicterror
- name: KonnectCPLegacyForbiddenError
  property_count: 1
  slug: kong-konnectcplegacyforbiddenerror
- name: KonnectCPLegacyNotFoundError
  property_count: 1
  slug: kong-konnectcplegacynotfounderror
- name: KonnectCPLegacyUnauthorizedError
  property_count: 1
  slug: kong-konnectcplegacyunauthorizederror
- name: Labels
  property_count: 0
  slug: kong-labels
- name: LabelsFieldFilter
  property_count: 0
  slug: kong-labelsfieldfilter
- name: LabelsUpdate
  property_count: 0
  slug: kong-labelsupdate
- name: LastUsedAt
  property_count: 0
  slug: kong-lastusedat
- name: LdapAuthAdvancedPlugin
  property_count: 0
  slug: kong-ldapauthadvancedplugin
- name: LdapAuthAdvancedPluginConfig
  property_count: 5
  slug: kong-ldapauthadvancedpluginconfig
- name: LdapAuthPlugin
  property_count: 0
  slug: kong-ldapauthplugin
- name: LdapAuthPluginConfig
  property_count: 5
  slug: kong-ldapauthpluginconfig
- name: LegacyStringFieldFilter
  property_count: 2
  slug: kong-legacystringfieldfilter
- name: ListAppAuthStrategiesResponse
  property_count: 2
  slug: kong-listappauthstrategiesresponse
- name: ListApplicationDevelopersResponse
  property_count: 2
  slug: kong-listapplicationdevelopersresponse
- name: ListApplicationRegistrationsResponse
  property_count: 2
  slug: kong-listapplicationregistrationsresponse
- name: ListApplicationsResponse
  property_count: 2
  slug: kong-listapplicationsresponse
- name: ListBasicDevelopersResponse
  property_count: 2
  slug: kong-listbasicdevelopersresponse
- name: ListCredentialsResponse
  property_count: 2
  slug: kong-listcredentialsresponse
- name: ListCursorMeta
  property_count: 0
  slug: kong-listcursormeta
- name: ListCustomerEntitlementAccessResponseData
  property_count: 1
  slug: kong-listcustomerentitlementaccessresponsedata
- name: ListCustomersParamsFilter
  property_count: 3
  slug: kong-listcustomersparamsfilter
- name: ListDcrProvidersResponse
  property_count: 2
  slug: kong-listdcrprovidersresponse
- name: ListDevelopersResponse
  property_count: 2
  slug: kong-listdevelopersresponse
- name: ListDomains
  property_count: 2
  slug: kong-listdomains
- name: ListMCPServersCPInfoResponse
  property_count: 2
  slug: kong-listmcpserverscpinforesponse
- name: ListMCPServersResponse
  property_count: 2
  slug: kong-listmcpserversresponse
- name: ListMetersParamsFilter
  property_count: 2
  slug: kong-listmetersparamsfilter
- name: ListPortalPagesResponse
  property_count: 1
  slug: kong-listportalpagesresponse
- name: ListPortalSnippetsResponse
  property_count: 2
  slug: kong-listportalsnippetsresponse
- name: ListPortalTeamsResponse
  property_count: 2
  slug: kong-listportalteamsresponse
- name: ListRolesResponse
  property_count: 1
  slug: kong-listrolesresponse
- name: LLMFilters
  property_count: 0
  slug: kong-llmfilters
- name: LLMMetrics
  property_count: 0
  slug: kong-llmmetrics
- name: LLMQuery
  property_count: 6
  slug: kong-llmquery
- name: LogglyPlugin
  property_count: 0
  slug: kong-logglyplugin
- name: LogglyPluginConfig
  property_count: 6
  slug: kong-logglypluginconfig
- name: ManagedCacheAddOnConfigResponse
  property_count: 4
  slug: kong-managedcacheaddonconfigresponse
- name: ManagedCacheAddOnDataPlaneGroup
  property_count: 6
  slug: kong-managedcacheaddondataplanegroup
- name: ManagedCacheCapacityConfig
  property_count: 0
  slug: kong-managedcachecapacityconfig
- name: MCPCapabilitiesMap
  property_count: 1
  slug: kong-mcpcapabilitiesmap
- name: MCPCapabilityRequest
  property_count: 2
  slug: kong-mcpcapabilityrequest
- name: MCPServerCodeResponse
  property_count: 1
  slug: kong-mcpservercoderesponse
- name: MCPServerCPInfo
  property_count: 2
  slug: kong-mcpservercpinfo
- name: MCPServerInfo
  property_count: 10
  slug: kong-mcpserverinfo
- name: MCPServerPodsStatus
  property_count: 3
  slug: kong-mcpserverpodsstatus
- name: MCPServerSignal
  property_count: 0
  slug: kong-mcpserversignal
- name: MCPServerSignals
  property_count: 1
  slug: kong-mcpserversignals
- name: MCPServerSignalV1
  property_count: 3
  slug: kong-mcpserversignalv1
- name: MCPServerStatusRequest
  property_count: 0
  slug: kong-mcpserverstatusrequest
- name: MCPServerStatusResponse
  property_count: 1
  slug: kong-mcpserverstatusresponse
- name: MCPServerVersionStatus
  property_count: 4
  slug: kong-mcpserverversionstatus
- name: Meter
  property_count: 13
  slug: kong-meter
- name: MeteringAndBillingPlugin
  property_count: 0
  slug: kong-meteringandbillingplugin
- name: MeteringAndBillingPluginConfig
  property_count: 6
  slug: kong-meteringandbillingpluginconfig
- name: Metering Event
  property_count: 9
  slug: kong-meteringevent
- name: MeterPagePaginatedResponse
  property_count: 2
  slug: kong-meterpagepaginatedresponse
- name: Method
  property_count: 0
  slug: kong-method
- name: Filter by a2a_context_id
  property_count: 0
  slug: kong-metricsa2acontextidfilterbyfield
- name: Filter by a2a_error
  property_count: 0
  slug: kong-metricsa2aerrorfilterbyfield
- name: Filter by a2a_method
  property_count: 0
  slug: kong-metricsa2amethodfilterbyfield
- name: Filter by a2a_task_id
  property_count: 0
  slug: kong-metricsa2ataskidfilterbyfield
- name: Absolute time range
  property_count: 4
  slug: kong-metricsabsolutetimerangedtov2
- name: Filter by ai_plugin
  property_count: 0
  slug: kong-metricsaipluginfilterbyfield
- name: Filter by ai_provider
  property_count: 0
  slug: kong-metricsaiproviderfilterbyfield
- name: Filter by ai_request_model
  property_count: 0
  slug: kong-metricsairequestmodelfilterbyfield
- name: Filter by ai_response_model
  property_count: 0
  slug: kong-metricsairesponsemodelfilterbyfield
- name: Filter by api
  property_count: 0
  slug: kong-metricsapifilterbyfield
- name: Filter by api_package
  property_count: 0
  slug: kong-metricsapipackagefilterbyfield
- name: Filter by api_product
  property_count: 0
  slug: kong-metricsapiproductfilterbyfield
- name: Filter by api_product_version
  property_count: 0
  slug: kong-metricsapiproductversionfilterbyfield
- name: Filter by application
  property_count: 0
  slug: kong-metricsapplicationfilterbyfield
- name: Filter by consumer
  property_count: 0
  slug: kong-metricsconsumerfilterbyfield
- name: Filter by control_plane
  property_count: 0
  slug: kong-metricscontrolplanefilterbyfield
- name: Filter by control_plane_group
  property_count: 0
  slug: kong-metricscontrolplanegroupfilterbyfield
- name: Filter by country_code
  property_count: 0
  slug: kong-metricscountrycodefilterbyfield
- name: Filter by data_plane_node
  property_count: 0
  slug: kong-metricsdataplanenodefilterbyfield
- name: Filter by data_plane_node_version
  property_count: 0
  slug: kong-metricsdataplanenodeversionfilterbyfield
- name: Filter by gateway_service
  property_count: 0
  slug: kong-metricsgatewayservicefilterbyfield
- name: Filter by llm_cache_status
  property_count: 0
  slug: kong-metricsllmcachestatusfilterbyfield
- name: Filter by llm_embeddings_model
  property_count: 0
  slug: kong-metricsllmembeddingsmodelfilterbyfield
- name: Filter by llm_embeddings_provider
  property_count: 0
  slug: kong-metricsllmembeddingsproviderfilterbyfield
- name: Filter by mcp_error
  property_count: 0
  slug: kong-metricsmcperrorfilterbyfield
- name: Filter by mcp_method
  property_count: 0
  slug: kong-metricsmcpmethodfilterbyfield
- name: Filter by mcp_session_id
  property_count: 0
  slug: kong-metricsmcpsessionidfilterbyfield
- name: Filter by mcp_tool_name
  property_count: 0
  slug: kong-metricsmcptoolnamefilterbyfield
- name: Filter by portal
  property_count: 0
  slug: kong-metricsportalfilterbyfield
- name: Filter by realm
  property_count: 0
  slug: kong-metricsrealmfilterbyfield
- name: Relative time range
  property_count: 3
  slug: kong-metricsrelativetimerangedtov2
- name: Filter by response_source
  property_count: 0
  slug: kong-metricsresponsesourcefilterbyfield
- name: Filter by route
  property_count: 0
  slug: kong-metricsroutefilterbyfield
- name: Filter by status_code
  property_count: 0
  slug: kong-metricsstatuscodefilterbyfield
- name: Filter by status_code_grouped
  property_count: 0
  slug: kong-metricsstatuscodegroupedfilterbyfield
- name: Filter by upstream_status_code
  property_count: 0
  slug: kong-metricsupstreamstatuscodefilterbyfield
- name: Filter by upstream_status_code_grouped
  property_count: 0
  slug: kong-metricsupstreamstatuscodegroupedfilterbyfield
- name: MinRuntimeVersion
  property_count: 0
  slug: kong-minruntimeversion
- name: MinRuntimeVersionUpdate
  property_count: 0
  slug: kong-minruntimeversionupdate
- name: MissingPermission
  property_count: 2
  slug: kong-missingpermission
- name: MockingPlugin
  property_count: 0
  slug: kong-mockingplugin
- name: MockingPluginConfig
  property_count: 6
  slug: kong-mockingpluginconfig
- name: Move document
  property_count: 2
  slug: kong-movedocumentrequestpayload
- name: MoveEventGatewayPolicy
  property_count: 1
  slug: kong-moveeventgatewaypolicy
- name: MovePage
  property_count: 2
  slug: kong-movepagerequestpayload
- name: MTLSAuth
  property_count: 6
  slug: kong-mtlsauth
- name: MtlsAuthPlugin
  property_count: 0
  slug: kong-mtlsauthplugin
- name: MtlsAuthPluginConfig
  property_count: 5
  slug: kong-mtlsauthpluginconfig
- name: MTLSAuthWithoutParents
  property_count: 6
  slug: kong-mtlsauthwithoutparents
- name: MultiKeyAuth
  property_count: 2
  slug: kong-multikeyauth
- name: MultiKeyAuthCredential
  property_count: 7
  slug: kong-multikeyauthcredential
- name: MutableCondition
  property_count: 0
  slug: kong-mutablecondition
- name: NamespaceExactAllowListItem
  property_count: 1
  slug: kong-namespaceexactallowlistitem
- name: Network
  property_count: 15
  slug: kong-network
- name: NetworkAvailabilityZones
  property_count: 0
  slug: kong-networkavailabilityzones
- name: Network CIDR Block
  property_count: 0
  slug: kong-networkcidrblock
- name: NetworkConfigurationReference
  property_count: 0
  slug: kong-networkconfigurationreference
- name: Network Create State
  property_count: 0
  slug: kong-networkcreatestate
- name: NetworkId
  property_count: 0
  slug: kong-networkid
- name: Network Name
  property_count: 0
  slug: kong-networkname
- name: Network Provider Metadata
  property_count: 2
  slug: kong-networkprovidermetadata
- name: NetworksFilterParameters
  property_count: 2
  slug: kong-networksfilterparameters
- name: Network State
  property_count: 0
  slug: kong-networkstate
- name: NetworkStateFieldFilter
  property_count: 3
  slug: kong-networkstatefieldfilter
- name: Network State Metadata
  property_count: 2
  slug: kong-networkstatemetadata
- name: NodeCompatibilityIssue
  property_count: 6
  slug: kong-nodecompatibilityissue
- name: NodeCompatibilityIssueAffectedResource
  property_count: 4
  slug: kong-nodecompatibilityissueaffectedresource
- name: NotFoundError
  property_count: 5
  slug: kong-notfounderror
- name: Notification
  property_count: 10
  slug: kong-notification
- name: NotificationChannel
  property_count: 2
  slug: kong-notificationchannel
- name: NotificationChannelType
  property_count: 0
  slug: kong-notificationchanneltype
- name: NotificationFilterParameters
  property_count: 5
  slug: kong-notificationfilterparameters
- name: NotificationNamespace
  property_count: 0
  slug: kong-notificationnamespace
- name: NotificationRegion
  property_count: 0
  slug: kong-notificationregion
- name: NotificationStatus
  property_count: 0
  slug: kong-notificationstatus
- name: NotificationUpdatePayload
  property_count: 1
  slug: kong-notificationupdatepayload
- name: NumberSelectorOperator
  property_count: 0
  slug: kong-numberselectoroperator
- name: NumericCustomField
  property_count: 0
  slug: kong-numericcustomfield
- name: NumericFieldFilter
  property_count: 0
  slug: kong-numericfieldfilter
- name: OasValidationPlugin
  property_count: 0
  slug: kong-oasvalidationplugin
- name: OasValidationPluginConfig
  property_count: 6
  slug: kong-oasvalidationpluginconfig
- name: OAuth
  property_count: 3
  slug: kong-oauth
- name: Oauth2IntrospectionPlugin
  property_count: 0
  slug: kong-oauth2introspectionplugin
- name: Oauth2IntrospectionPluginConfig
  property_count: 5
  slug: kong-oauth2introspectionpluginconfig
- name: Oauth2Plugin
  property_count: 0
  slug: kong-oauth2plugin
- name: Oauth2PluginConfig
  property_count: 5
  slug: kong-oauth2pluginconfig
- name: OAuthAuthConfig
  property_count: 4
  slug: kong-oauthauthconfig
- name: OAuthCredential
  property_count: 7
  slug: kong-oauthcredential
- name: OIDCAuthEnabled
  property_count: 0
  slug: kong-oidcauthenabled
- name: OIDC Claim Mappings
  property_count: 3
  slug: kong-oidcidentityproviderclaimmappings
- name: OIDC Identity Provider Login Client Id Property
  property_count: 0
  slug: kong-oidcidentityproviderclientid
- name: OIDC Identity Provider Login Client Secret Property
  property_count: 0
  slug: kong-oidcidentityproviderclientsecret
- name: OIDC Identity Provider Config
  property_count: 5
  slug: kong-oidcidentityproviderconfig
- name: OIDC Identity Provider Issuer Property
  property_count: 0
  slug: kong-oidcidentityproviderissuer
- name: OIDC Identity Provider Scopes Property
  property_count: 0
  slug: kong-oidcidentityproviderscopes
- name: OIDCIdpMappingEnabled
  property_count: 0
  slug: kong-oidcidpmappingenabled
- name: OpaPlugin
  property_count: 0
  slug: kong-opaplugin
- name: OpaPluginConfig
  property_count: 5
  slug: kong-opapluginconfig
- name: OpenidConnectPlugin
  property_count: 0
  slug: kong-openidconnectplugin
- name: OpenidConnectPluginConfig
  property_count: 5
  slug: kong-openidconnectpluginconfig
- name: OpentelemetryPlugin
  property_count: 0
  slug: kong-opentelemetryplugin
- name: OpentelemetryPluginConfig
  property_count: 6
  slug: kong-opentelemetrypluginconfig
- name: PageContent
  property_count: 0
  slug: kong-pagecontent
- name: PageMeta
  property_count: 3
  slug: kong-pagemeta
- name: PageSlug
  property_count: 0
  slug: kong-pageslug
- name: PageTitle
  property_count: 0
  slug: kong-pagetitle
- name: PageVisibilityStatus
  property_count: 0
  slug: kong-pagevisibilitystatus
- name: PaginatedMeta
  property_count: 1
  slug: kong-paginatedmeta
- name: PaginationNextResponse
  property_count: 0
  slug: kong-paginationnextresponse
- name: PaginationOffsetResponse
  property_count: 0
  slug: kong-paginationoffsetresponse
- name: ParentPageId
  property_count: 0
  slug: kong-parentpageid
- name: Partial
  property_count: 0
  slug: kong-partial
- name: PartialAppAuthStrategyConfigKeyAuth
  property_count: 2
  slug: kong-partialappauthstrategyconfigkeyauth
- name: PartialAppAuthStrategyConfigOpenIDConnect
  property_count: 4
  slug: kong-partialappauthstrategyconfigopenidconnect
- name: PartialEmbeddings
  property_count: 7
  slug: kong-partialembeddings
- name: PartialLink
  property_count: 3
  slug: kong-partiallink
- name: PartialModel
  property_count: 7
  slug: kong-partialmodel
- name: PartialRedisCe
  property_count: 7
  slug: kong-partialredisce
- name: PartialRedisEe
  property_count: 7
  slug: kong-partialredisee
- name: PartialVectordb
  property_count: 7
  slug: kong-partialvectordb
- name: PatchAwsPrivateDnsResolver
  property_count: 2
  slug: kong-patchawsprivatednsresolver
- name: PatchAwsResourceEndpointGateway
  property_count: 1
  slug: kong-patchawsresourceendpointgateway
- name: PatchAwsTransitGateway
  property_count: 1
  slug: kong-patchawstransitgateway
- name: PatchAzurePrivateDnsResolver
  property_count: 2
  slug: kong-patchazureprivatednsresolver
- name: PatchGatewayRequest
  property_count: 4
  slug: kong-patchgatewayrequest
- name: PatchMCPServerRequest
  property_count: 6
  slug: kong-patchmcpserverrequest
- name: PatchNetworkRequest
  property_count: 1
  slug: kong-patchnetworkrequest
- name: PatchPortalEmailConfig
  property_count: 4
  slug: kong-patchportalemailconfig
- name: PatchPrivateDnsRequest
  property_count: 0
  slug: kong-patchprivatednsrequest
- name: PatchTransitGatewayRequest
  property_count: 0
  slug: kong-patchtransitgatewayrequest
- name: PATName
  property_count: 0
  slug: kong-patname
- name: PersonalAccessToken
  property_count: 10
  slug: kong-personalaccesstoken
- name: PersonalAccessTokenCreateRequestWithExpiresAt
  property_count: 2
  slug: kong-personalaccesstokencreaterequestwithexpiresat
- name: PersonalAccessTokenCreateRequestWithTTL
  property_count: 2
  slug: kong-personalaccesstokencreaterequestwithttl
- name: PersonalAccessTokenCreateResponse
  property_count: 11
  slug: kong-personalaccesstokencreateresponse
- name: PersonalAccessTokenState
  property_count: 0
  slug: kong-personalaccesstokenstate
- name: Plugin
  property_count: 16
  slug: kong-plugin
- name: PluginBase
  property_count: 10
  slug: kong-pluginbase
- name: PluginWithoutParents
  property_count: 16
  slug: kong-pluginwithoutparents
- name: PortalAllowedIPs
  property_count: 0
  slug: kong-portalallowedips
- name: Portal API Publication Filter Parameters
  property_count: 4
  slug: kong-portalapipublicationfilterparameters
- name: PortalAssignedRoleResponse
  property_count: 5
  slug: kong-portalassignedroleresponse
- name: PortalAssignRoleRequest
  property_count: 4
  slug: kong-portalassignrolerequest
- name: PortalAuthenticationSettingsResponse
  property_count: 7
  slug: kong-portalauthenticationsettingsresponse
- name: PortalAuthenticationSettingsUpdateRequest
  property_count: 11
  slug: kong-portalauthenticationsettingsupdaterequest
- name: PortalClaimMappings
  property_count: 3
  slug: kong-portalclaimmappings
- name: PortalCreateTeamRequest
  property_count: 3
  slug: kong-portalcreateteamrequest
- name: PortalCustomDomain
  property_count: 6
  slug: kong-portalcustomdomain
- name: PortalCustomDomainCnameStatus
  property_count: 0
  slug: kong-portalcustomdomaincnamestatus
- name: PortalCustomDomainSSL
  property_count: 6
  slug: kong-portalcustomdomainssl
- name: PortalCustomDomainValidationErrors
  property_count: 0
  slug: kong-portalcustomdomainvalidationerrors
- name: PortalCustomDomainVerificationMethod
  property_count: 0
  slug: kong-portalcustomdomainverificationmethod
- name: PortalCustomDomainVerificationStatus
  property_count: 0
  slug: kong-portalcustomdomainverificationstatus
- name: PortalCustomization
  property_count: 6
  slug: kong-portalcustomization
- name: PortalDeveloper
  property_count: 6
  slug: kong-portaldeveloper
- name: PortalEmailConfig
  property_count: 7
  slug: kong-portalemailconfig
- name: PortalFilterParameters
  property_count: 12
  slug: kong-portalfilterparameters
- name: PortalFooterMenuSection
  property_count: 2
  slug: kong-portalfootermenusection
- name: PortalIdpTeamGroupMapping
  property_count: 5
  slug: kong-portalidpteamgroupmapping
- name: PortalIdpTeamGroupMappingCollectionResponse
  property_count: 2
  slug: kong-portalidpteamgroupmappingcollectionresponse
- name: PortalImageAsset
  property_count: 0
  slug: kong-portalimageassetblob
- name: PortalImageDataUri
  property_count: 0
  slug: kong-portalimagedatauri
- name: Portal Integrations
  property_count: 2
  slug: kong-portalintegrations
- name: PortalMenuItem
  property_count: 4
  slug: kong-portalmenuitem
- name: PortalPageInfo
  property_count: 10
  slug: kong-portalpageinfo
- name: PortalPageResponse
  property_count: 10
  slug: kong-portalpageresponse
- name: PortalPagesFilterParameters
  property_count: 6
  slug: kong-portalpagesfilterparameters
- name: PortalSnippetInfo
  property_count: 8
  slug: kong-portalsnippetinfo
- name: PortalSnippetResponse
  property_count: 9
  slug: kong-portalsnippetresponse
- name: PortalSnippetsFilterParameters
  property_count: 6
  slug: kong-portalsnippetsfilterparameters
- name: PortalTeamGroupMapping
  property_count: 2
  slug: kong-portalteamgroupmapping
- name: PortalTeamGroupMappingResponse
  property_count: 2
  slug: kong-portalteamgroupmappingresponse
- name: PortalTeamGroupMappingsUpdateRequest
  property_count: 1
  slug: kong-portalteamgroupmappingsupdaterequest
- name: PortalTeamResponse
  property_count: 6
  slug: kong-portalteamresponse
- name: PortalUpdateTeamRequest
  property_count: 3
  slug: kong-portalupdateteamrequest
- name: PostFunctionPlugin
  property_count: 0
  slug: kong-postfunctionplugin
- name: PostFunctionPluginConfig
  property_count: 5
  slug: kong-postfunctionpluginconfig
- name: PostPortalEmailConfig
  property_count: 4
  slug: kong-postportalemailconfig
- name: PreFunctionPlugin
  property_count: 0
  slug: kong-prefunctionplugin
- name: PreFunctionPluginConfig
  property_count: 5
  slug: kong-prefunctionpluginconfig
- name: PrivateDnsFilterParameters
  property_count: 2
  slug: kong-privatednsfilterparameters
- name: PrivateDnsId
  property_count: 0
  slug: kong-privatednsid
- name: Private DNS Name
  property_count: 0
  slug: kong-privatednsname
- name: Private DNS Resolver Config Item
  property_count: 0
  slug: kong-privatednsresolverconfig
- name: PrivateDnsResolverConfigObject
  property_count: 1
  slug: kong-privatednsresolverconfigobject
- name: PrivateDnsResponse
  property_count: 0
  slug: kong-privatednsresponse
- name: Private DNS State
  property_count: 0
  slug: kong-privatednsstate
- name: PrivateDnsStateFieldEqualsFilter
  property_count: 0
  slug: kong-privatednsstatefieldequalsfilter
- name: PrivateDnsStateFieldFilter
  property_count: 0
  slug: kong-privatednsstatefieldfilter
- name: PrivateDnsStateFieldNotEqualsFilter
  property_count: 1
  slug: kong-privatednsstatefieldnotequalsfilter
- name: PrivateDnsStateFieldOrEqualityFilter
  property_count: 1
  slug: kong-privatednsstatefieldorequalityfilter
- name: ProduceFailureMode
  property_count: 0
  slug: kong-producefailuremode
- name: ProduceKeyValidationAction
  property_count: 0
  slug: kong-producekeyvalidationaction
- name: ProduceValueValidationAction
  property_count: 0
  slug: kong-producevaluevalidationaction
- name: PrometheusPlugin
  property_count: 0
  slug: kong-prometheusplugin
- name: PrometheusPluginConfig
  property_count: 6
  slug: kong-prometheuspluginconfig
- name: Provider
  property_count: 2
  slug: kong-provider
- name: Cloud Gateway Provider Account
  property_count: 5
  slug: kong-provideraccount
- name: ProviderAccountId
  property_count: 0
  slug: kong-provideraccountid
- name: ProviderAccountsFilterParameters
  property_count: 1
  slug: kong-provideraccountsfilterparameters
- name: Provider Name
  property_count: 0
  slug: kong-providername
- name: Provider Region
  property_count: 5
  slug: kong-providerregion
- name: Provider Region ID
  property_count: 0
  slug: kong-providerregionid
- name: Provider Region Name
  property_count: 0
  slug: kong-providerregionname
- name: Provider Regions
  property_count: 0
  slug: kong-providerregions
- name: Providers
  property_count: 0
  slug: kong-providers
- name: ProxyCacheAdvancedPlugin
  property_count: 0
  slug: kong-proxycacheadvancedplugin
- name: ProxyCacheAdvancedPluginConfig
  property_count: 7
  slug: kong-proxycacheadvancedpluginconfig
- name: ProxyCachePlugin
  property_count: 0
  slug: kong-proxycacheplugin
- name: ProxyCachePluginConfig
  property_count: 7
  slug: kong-proxycachepluginconfig
- name: ProxyURL
  property_count: 3
  slug: kong-proxyurl
- name: ProxyURLs
  property_count: 0
  slug: kong-proxyurls
- name: Publication List Item
  property_count: 9
  slug: kong-publicationlistitem
- name: PublishedStatus
  property_count: 0
  slug: kong-publishedstatus
- name: RateLimitingAdvancedPlugin
  property_count: 0
  slug: kong-ratelimitingadvancedplugin
- name: RateLimitingAdvancedPluginConfig
  property_count: 7
  slug: kong-ratelimitingadvancedpluginconfig
- name: Rate Limiting configuration
  property_count: 2
  slug: kong-ratelimitingconfig
- name: RateLimitingPlugin
  property_count: 0
  slug: kong-ratelimitingplugin
- name: RateLimitingPluginConfig
  property_count: 7
  slug: kong-ratelimitingpluginconfig
- name: RBACRole
  property_count: 6
  slug: kong-rbacrole
- name: RBACRoleEndpoint
  property_count: 9
  slug: kong-rbacroleendpoint
- name: RBACRoleEntity
  property_count: 9
  slug: kong-rbacroleentity
- name: RBACUser
  property_count: 8
  slug: kong-rbacuser
- name: RBACUserGroup
  property_count: 4
  slug: kong-rbacusergroup
- name: RBACUserRole
  property_count: 4
  slug: kong-rbacuserrole
- name: RedirectPlugin
  property_count: 0
  slug: kong-redirectplugin
- name: RedirectPluginConfig
  property_count: 7
  slug: kong-redirectpluginconfig
- name: Replace Image Payload
  property_count: 1
  slug: kong-replaceimagerequestschema
- name: ReplacePortalImageAsset
  property_count: 1
  slug: kong-replaceportalimageasset
- name: RequestCalloutPlugin
  property_count: 0
  slug: kong-requestcalloutplugin
- name: RequestCalloutPluginConfig
  property_count: 7
  slug: kong-requestcalloutpluginconfig
- name: RequestsFilterType
  property_count: 0
  slug: kong-requestsfiltertype
- name: RequestsFilterTypeEmpty
  property_count: 0
  slug: kong-requestsfiltertypeempty
- name: RequestSizeLimitingPlugin
  property_count: 0
  slug: kong-requestsizelimitingplugin
- name: RequestSizeLimitingPluginConfig
  property_count: 6
  slug: kong-requestsizelimitingpluginconfig
- name: RequestTerminationPlugin
  property_count: 0
  slug: kong-requestterminationplugin
- name: RequestTerminationPluginConfig
  property_count: 7
  slug: kong-requestterminationpluginconfig
- name: RequestTransformerAdvancedPlugin
  property_count: 0
  slug: kong-requesttransformeradvancedplugin
- name: RequestTransformerAdvancedPluginConfig
  property_count: 7
  slug: kong-requesttransformeradvancedpluginconfig
- name: RequestTransformerPlugin
  property_count: 0
  slug: kong-requesttransformerplugin
- name: RequestTransformerPluginConfig
  property_count: 7
  slug: kong-requesttransformerpluginconfig
- name: RequestValidatorPlugin
  property_count: 0
  slug: kong-requestvalidatorplugin
- name: RequestValidatorPluginConfig
  property_count: 6
  slug: kong-requestvalidatorpluginconfig
- name: Resource Configuration
  property_count: 3
  slug: kong-resourceconfiguration
- name: ResourceConfigurationDescription
  property_count: 0
  slug: kong-resourceconfigurationdescription
- name: ResourceConfigurationId
  property_count: 0
  slug: kong-resourceconfigurationid
- name: ResourceConfigurationName
  property_count: 0
  slug: kong-resourceconfigurationname
- name: ResourceConfigurationQualifier
  property_count: 0
  slug: kong-resourceconfigurationqualifier
- name: ResourceConfigurationValue
  property_count: 0
  slug: kong-resourceconfigurationvalue
- name: Resource Key
  property_count: 0
  slug: kong-resourcekey
- name: Resource Quota
  property_count: 7
  slug: kong-resourcequota
- name: ResourceQuotaDescription
  property_count: 0
  slug: kong-resourcequotadescription
- name: ResourceQuotaId
  property_count: 0
  slug: kong-resourcequotaid
- name: ResourceQuotaName
  property_count: 0
  slug: kong-resourcequotaname
- name: ResourceQuotaQualifier
  property_count: 0
  slug: kong-resourcequotaqualifier
- name: ResourceQuotaValue
  property_count: 0
  slug: kong-resourcequotavalue
- name: ResponseRatelimitingPlugin
  property_count: 0
  slug: kong-responseratelimitingplugin
- name: ResponseRatelimitingPluginConfig
  property_count: 6
  slug: kong-responseratelimitingpluginconfig
- name: ResponseTransformerAdvancedPlugin
  property_count: 0
  slug: kong-responsetransformeradvancedplugin
- name: ResponseTransformerAdvancedPluginConfig
  property_count: 7
  slug: kong-responsetransformeradvancedpluginconfig
- name: ResponseTransformerPlugin
  property_count: 0
  slug: kong-responsetransformerplugin
- name: ResponseTransformerPluginConfig
  property_count: 7
  slug: kong-responsetransformerpluginconfig
- name: RevokedAt
  property_count: 0
  slug: kong-revokedat
- name: RevokedBy
  property_count: 0
  slug: kong-revokedby
- name: Kong Gateway Route
  property_count: 23
  slug: kong-route
- name: RouteByHeaderPlugin
  property_count: 0
  slug: kong-routebyheaderplugin
- name: RouteByHeaderPluginConfig
  property_count: 6
  slug: kong-routebyheaderpluginconfig
- name: RouteExpression
  property_count: 15
  slug: kong-routeexpression
- name: RouteJson
  property_count: 21
  slug: kong-routejson
- name: RouteTransformerAdvancedPlugin
  property_count: 0
  slug: kong-routetransformeradvancedplugin
- name: RouteTransformerAdvancedPluginConfig
  property_count: 6
  slug: kong-routetransformeradvancedpluginconfig
- name: RouteWithoutParents
  property_count: 0
  slug: kong-routewithoutparents
- name: SAMLAuthEnabled
  property_count: 0
  slug: kong-samlauthenabled
- name: SAML Identity Provider Config
  property_count: 6
  slug: kong-samlidentityproviderconfig
- name: SAML Identity Provider Metadata
  property_count: 0
  slug: kong-samlidentityprovidermetadata
- name: SAML Identity Provider Metadata URL
  property_count: 0
  slug: kong-samlidentityprovidermetadataurl
- name: SamlPlugin
  property_count: 0
  slug: kong-samlplugin
- name: SamlPluginConfig
  property_count: 5
  slug: kong-samlpluginconfig
- name: SchemaRegistry
  property_count: 8
  slug: kong-schemaregistry
- name: SchemaRegistryAuthenticationBasic
  property_count: 3
  slug: kong-schemaregistryauthenticationbasic
- name: SchemaRegistryAuthenticationBasicSensitiveDataAware
  property_count: 3
  slug: kong-schemaregistryauthenticationbasicsensitivedataaware
- name: SchemaRegistryAuthenticationScheme
  property_count: 0
  slug: kong-schemaregistryauthenticationscheme
- name: SchemaRegistryAuthenticationSensitiveDataAwareScheme
  property_count: 0
  slug: kong-schemaregistryauthenticationsensitivedataawarescheme
- name: SchemaRegistryConfluent
  property_count: 5
  slug: kong-schemaregistryconfluent
- name: SchemaRegistryConfluentConfig
  property_count: 4
  slug: kong-schemaregistryconfluentconfig
- name: SchemaRegistryConfluentConfigSensitiveDataAware
  property_count: 4
  slug: kong-schemaregistryconfluentconfigsensitivedataaware
- name: SchemaRegistryConfluentSensitiveDataAware
  property_count: 5
  slug: kong-schemaregistryconfluentsensitivedataaware
- name: SchemaRegistryCreate
  property_count: 0
  slug: kong-schemaregistrycreate
- name: SchemaRegistryReference
  property_count: 0
  slug: kong-schemaregistryreference
- name: SchemaRegistryReferenceById
  property_count: 1
  slug: kong-schemaregistryreferencebyid
- name: SchemaRegistryReferenceByName
  property_count: 1
  slug: kong-schemaregistryreferencebyname
- name: SchemaRegistryUpdate
  property_count: 0
  slug: kong-schemaregistryupdate
- name: SchemaValidationType
  property_count: 0
  slug: kong-schemavalidationtype
- name: ScopedUuid
  property_count: 0
  slug: kong-scopeduuid
- name: Scorecard
  property_count: 8
  slug: kong-scorecard
- name: ScorecardCriteria
  property_count: 10
  slug: kong-scorecardcriteria
- name: ScorecardCriteriaEvaluation
  property_count: 1
  slug: kong-scorecardcriteriaevaluation
- name: ScorecardCriteriaFilterParameters
  property_count: 1
  slug: kong-scorecardcriteriafilterparameters
- name: ScorecardService
  property_count: 9
  slug: kong-scorecardcriteriaservice
- name: ScorecardCriteriaServiceEvaluation
  property_count: 6
  slug: kong-scorecardcriteriaserviceevaluation
- name: ScorecardCriteriaServiceFilterParameters
  property_count: 10
  slug: kong-scorecardcriteriaservicefilterparameters
- name: ScorecardCriteriaWithEvaluation
  property_count: 11
  slug: kong-scorecardcriteriawithevaluation
- name: ScorecardEntitySelector
  property_count: 0
  slug: kong-scorecardentityselector
- name: ScorecardFilterParameters
  property_count: 3
  slug: kong-scorecardfilterparameters
- name: ScorecardScore
  property_count: 2
  slug: kong-scorecardscore
- name: ScorecardService
  property_count: 9
  slug: kong-scorecardservice
- name: ScorecardServiceFilterParameters
  property_count: 9
  slug: kong-scorecardservicefilterparameters
- name: ScorecardTemplate
  property_count: 4
  slug: kong-scorecardtemplate
- name: ScorecardTemplateCriteria
  property_count: 4
  slug: kong-scorecardtemplatecriteria
- name: ScorecardTemplateFilterParameters
  property_count: 2
  slug: kong-scorecardtemplatefilterparameters
- name: ScorecardTemplateName
  property_count: 0
  slug: kong-scorecardtemplatename
- name: ScorecardWithCriteria
  property_count: 9
  slug: kong-scorecardwithcriteria
- name: SendTestEmailTemplateContent
  property_count: 4
  slug: kong-sendtestemailtemplatecontent
- name: Serverless V1 Provider
  property_count: 2
  slug: kong-serverlessv1provider
- name: ServerlessV1ProviderName
  property_count: 0
  slug: kong-serverlessv1providername
- name: Serverless V1 Provider Region
  property_count: 1
  slug: kong-serverlessv1providerregion
- name: Serverless V1 Provider Region ID
  property_count: 0
  slug: kong-serverlessv1providerregionid
- name: Serverless V1 Provider Regions
  property_count: 0
  slug: kong-serverlessv1providerregions
- name: Serverless V1 Providers
  property_count: 0
  slug: kong-serverlessv1providers
- name: Kong Gateway Service
  property_count: 19
  slug: kong-service
- name: ServiceProtectionPlugin
  property_count: 0
  slug: kong-serviceprotectionplugin
- name: ServiceProtectionPluginConfig
  property_count: 4
  slug: kong-serviceprotectionpluginconfig
- name: ServiceSelector
  property_count: 0
  slug: kong-serviceselector
- name: SessionPlugin
  property_count: 0
  slug: kong-sessionplugin
- name: SessionPluginConfig
  property_count: 5
  slug: kong-sessionpluginconfig
- name: SimpleSchema
  property_count: 2
  slug: kong-simpleschema
- name: Single value chart
  property_count: 3
  slug: kong-singlevaluechart
- name: SNI
  property_count: 6
  slug: kong-sni
- name: SnippetContent
  property_count: 0
  slug: kong-snippetcontent
- name: SnippetName
  property_count: 0
  slug: kong-snippetname
- name: SnippetTitle
  property_count: 0
  slug: kong-snippettitle
- name: PageVisibilityStatus
  property_count: 0
  slug: kong-snippetvisibilitystatus
- name: SNIWithoutParents
  property_count: 6
  slug: kong-sniwithoutparents
- name: SolaceConsumePlugin
  property_count: 0
  slug: kong-solaceconsumeplugin
- name: SolaceConsumePluginConfig
  property_count: 5
  slug: kong-solaceconsumepluginconfig
- name: SolaceLogPlugin
  property_count: 0
  slug: kong-solacelogplugin
- name: SolaceLogPluginConfig
  property_count: 5
  slug: kong-solacelogpluginconfig
- name: SolaceUpstreamPlugin
  property_count: 0
  slug: kong-solaceupstreamplugin
- name: SolaceUpstreamPluginConfig
  property_count: 5
  slug: kong-solaceupstreampluginconfig
- name: SortQuery
  property_count: 0
  slug: kong-sortquery
- name: SourceIPEnabled
  property_count: 0
  slug: kong-sourceipenabled
- name: StandardWebhooksPlugin
  property_count: 0
  slug: kong-standardwebhooksplugin
- name: StandardWebhooksPluginConfig
  property_count: 6
  slug: kong-standardwebhookspluginconfig
- name: StatsdAdvancedPlugin
  property_count: 0
  slug: kong-statsdadvancedplugin
- name: StatsdAdvancedPluginConfig
  property_count: 6
  slug: kong-statsdadvancedpluginconfig
- name: StatsdPlugin
  property_count: 0
  slug: kong-statsdplugin
- name: StatsdPluginConfig
  property_count: 6
  slug: kong-statsdpluginconfig
- name: StringConfigFieldSchema
  property_count: 6
  slug: kong-stringconfigfieldschema
- name: StringFieldContainsFilter
  property_count: 1
  slug: kong-stringfieldcontainsfilter
- name: StringFieldEqualsFilter
  property_count: 1
  slug: kong-stringfieldequalsfilter
- name: StringFieldFilter
  property_count: 5
  slug: kong-stringfieldfilter
- name: StringFieldFilterExact
  property_count: 3
  slug: kong-stringfieldfilterexact
- name: StringFieldSelectorParams
  property_count: 2
  slug: kong-stringfieldselectorparams
- name: StringSelectorOperator
  property_count: 0
  slug: kong-stringselectoroperator
- name: SubscriptionPagePaginatedResponse
  property_count: 2
  slug: kong-subscriptionpagepaginatedresponse
- name: SyslogPlugin
  property_count: 0
  slug: kong-syslogplugin
- name: SyslogPluginConfig
  property_count: 6
  slug: kong-syslogpluginconfig
- name: System Account
  property_count: 6
  slug: kong-systemaccount
- name: System Account Access Token
  property_count: 6
  slug: kong-systemaccountaccesstoken
- name: Target
  property_count: 8
  slug: kong-target
- name: TargetWithoutParents
  property_count: 8
  slug: kong-targetwithoutparents
- name: TcpLogPlugin
  property_count: 0
  slug: kong-tcplogplugin
- name: TcpLogPluginConfig
  property_count: 6
  slug: kong-tcplogpluginconfig
- name: Team
  property_count: 7
  slug: kong-team
- name: TeamGroupMapping
  property_count: 2
  slug: kong-teamgroupmapping
- name: TeamMapping
  property_count: 2
  slug: kong-teammapping
- name: TextCustomField
  property_count: 0
  slug: kong-textcustomfield
- name: TieredCapacityConfig
  property_count: 2
  slug: kong-tieredcapacityconfig
- name: Tile
  property_count: 0
  slug: kong-tile
- name: TimeRange
  property_count: 0
  slug: kong-timerange
- name: Timeseries chart
  property_count: 3
  slug: kong-timeserieschart
- name: TimeValue
  property_count: 2
  slug: kong-timevalue
- name: TLSCertificate
  property_count: 2
  slug: kong-tlscertificate
- name: TLSCertificateSensitiveDataAware
  property_count: 2
  slug: kong-tlscertificatesensitivedataaware
- name: TlsHandshakeModifierPlugin
  property_count: 0
  slug: kong-tlshandshakemodifierplugin
- name: TlsHandshakeModifierPluginConfig
  property_count: 5
  slug: kong-tlshandshakemodifierpluginconfig
- name: TlsMetadataHeadersPlugin
  property_count: 0
  slug: kong-tlsmetadataheadersplugin
- name: TlsMetadataHeadersPluginConfig
  property_count: 5
  slug: kong-tlsmetadataheaderspluginconfig
- name: TLSTrustBundle
  property_count: 7
  slug: kong-tlstrustbundle
- name: TLSTrustBundleConfig
  property_count: 1
  slug: kong-tlstrustbundleconfig
- name: TLSTrustBundleName
  property_count: 0
  slug: kong-tlstrustbundlename
- name: TLSTrustBundleReference
  property_count: 0
  slug: kong-tlstrustbundlereference
- name: TLSTrustBundleReferenceById
  property_count: 1
  slug: kong-tlstrustbundlereferencebyid
- name: TLSTrustBundleReferenceByName
  property_count: 1
  slug: kong-tlstrustbundlereferencebyname
- name: TLSVersionRange
  property_count: 2
  slug: kong-tlsversionrange
- name: Transit Gateway CIDR Blocks
  property_count: 0
  slug: kong-transitgatewaycidrblocks
- name: Transit Gateway DNS Config
  property_count: 0
  slug: kong-transitgatewaydnsconfig
- name: TransitGatewayId
  property_count: 0
  slug: kong-transitgatewayid
- name: Transit Gateway Name
  property_count: 0
  slug: kong-transitgatewayname
- name: TransitGatewayResponse
  property_count: 0
  slug: kong-transitgatewayresponse
- name: TransitGatewaysFilterParameters
  property_count: 2
  slug: kong-transitgatewaysfilterparameters
- name: Transit Gateway State
  property_count: 0
  slug: kong-transitgatewaystate
- name: TransitGatewayStateFieldEqualsFilter
  property_count: 0
  slug: kong-transitgatewaystatefieldequalsfilter
- name: TransitGatewayStateFieldFilter
  property_count: 0
  slug: kong-transitgatewaystatefieldfilter
- name: TransitGatewayStateFieldNotEqualsFilter
  property_count: 1
  slug: kong-transitgatewaystatefieldnotequalsfilter
- name: TransitGatewayStateFieldOrEqualityFilter
  property_count: 1
  slug: kong-transitgatewaystatefieldorequalityfilter
- name: UdpLogPlugin
  property_count: 0
  slug: kong-udplogplugin
- name: UdpLogPluginConfig
  property_count: 6
  slug: kong-udplogpluginconfig
- name: ULID
  property_count: 0
  slug: kong-ulid
- name: UnauthorizedError
  property_count: 5
  slug: kong-unauthorizederror
- name: UnscopedUuid
  property_count: 0
  slug: kong-unscopeduuid
- name: UnsupportedMediaTypeError
  property_count: 5
  slug: kong-unsupportedmediatypeerror
- name: UpdateAddOnConfig
  property_count: 0
  slug: kong-updateaddonconfig
- name: UpdateAddOnRequest
  property_count: 1
  slug: kong-updateaddonrequest
- name: UpdateAppAuthStrategyRequest
  property_count: 5
  slug: kong-updateappauthstrategyrequest
- name: UpdateAppAuthStrategyRequestKeyAuth
  property_count: 1
  slug: kong-updateappauthstrategyrequestkeyauth
- name: UpdateAppAuthStrategyRequestOpenIdConnect
  property_count: 1
  slug: kong-updateappauthstrategyrequestopenidconnect
- name: UpdateAppAuthStrategyResponse
  property_count: 0
  slug: kong-updateappauthstrategyresponse
- name: UpdateApplicationRegistrationRequest
  property_count: 1
  slug: kong-updateapplicationregistrationrequest
- name: UpdateApplicationRegistrationResponse
  property_count: 0
  slug: kong-updateapplicationregistrationresponse
- name: UpdateApplicationRequest
  property_count: 1
  slug: kong-updateapplicationrequest
- name: UpdateCatalogResource
  property_count: 1
  slug: kong-updatecatalogresource
- name: UpdateCatalogService
  property_count: 5
  slug: kong-updatecatalogservice
- name: Update Config Store Request
  property_count: 1
  slug: kong-updateconfigstore
- name: UpdateConfigStoreSecret
  property_count: 1
  slug: kong-updateconfigstoresecret
- name: UpdateControlPlaneRequest
  property_count: 5
  slug: kong-updatecontrolplanerequest
- name: UpdatedAt
  property_count: 0
  slug: kong-updatedat
- name: DcrConfigAuth0InRequest
  property_count: 4
  slug: kong-updatedcrconfigauth0inrequest
- name: DcrConfigAzureAdInRequest
  property_count: 2
  slug: kong-updatedcrconfigazureadinrequest
- name: DcrConfigCurityInRequest
  property_count: 2
  slug: kong-updatedcrconfigcurityinrequest
- name: CreateDcrConfigHttpInRequest
  property_count: 5
  slug: kong-updatedcrconfighttpinrequest
- name: DcrConfigOktaInRequest
  property_count: 1
  slug: kong-updatedcrconfigoktainrequest
- name: UpdateDcrProviderRequest
  property_count: 5
  slug: kong-updatedcrproviderrequest
- name: UpdateDeveloperRequest
  property_count: 1
  slug: kong-updatedeveloperrequest
- name: UpdateGatewayRequest
  property_count: 4
  slug: kong-updategatewayrequest
- name: UpdateGoogleAnalytics4Integration
  property_count: 3
  slug: kong-updategoogleanalytics4integration
- name: UpdateGoogleTagManagerIntegration
  property_count: 3
  slug: kong-updategoogletagmanagerintegration
- name: Identity Provider
  property_count: 3
  slug: kong-updateidentityprovider
- name: UpdateIntegrationInstance
  property_count: 5
  slug: kong-updateintegrationinstance
- name: UpdateManagedCacheAddOnConfig
  property_count: 2
  slug: kong-updatemanagedcacheaddonconfig
- name: UpdateMCPServerRequest
  property_count: 5
  slug: kong-updatemcpserverrequest
- name: UpdatePortalCustomDomainRequest
  property_count: 2
  slug: kong-updateportalcustomdomainrequest
- name: UpdatePortalCustomDomainSSL
  property_count: 3
  slug: kong-updateportalcustomdomainssl
- name: Update Portal Integrations
  property_count: 2
  slug: kong-updateportalintegrations
- name: UpdatePortalPageRequest
  property_count: 7
  slug: kong-updateportalpagerequest
- name: UpdatePortalSnippetRequest
  property_count: 6
  slug: kong-updateportalsnippetrequest
- name: UpdateScorecard
  property_count: 5
  slug: kong-updatescorecard
- name: UpdateScorecardCriteria
  property_count: 6
  slug: kong-updatescorecardcriteria
- name: UpsertAppCustomerDataRequest
  property_count: 2
  slug: kong-upsertappcustomerdatarequest
- name: UpsertBillingProfileRequest
  property_count: 6
  slug: kong-upsertbillingprofilerequest
- name: UpsertCustomerBillingDataRequest
  property_count: 2
  slug: kong-upsertcustomerbillingdatarequest
- name: UpsertCustomerRequest
  property_count: 7
  slug: kong-upsertcustomerrequest
- name: UpsertIntegrationInstanceAuthConfig
  property_count: 0
  slug: kong-upsertintegrationinstanceauthconfig
- name: OAuth Config
  property_count: 5
  slug: kong-upsertoauthauthconfig
- name: Upstream
  property_count: 23
  slug: kong-upstream
- name: UpstreamOauthPlugin
  property_count: 0
  slug: kong-upstreamoauthplugin
- name: UpstreamOauthPluginConfig
  property_count: 7
  slug: kong-upstreamoauthpluginconfig
- name: UpstreamTimeoutPlugin
  property_count: 0
  slug: kong-upstreamtimeoutplugin
- name: UpstreamTimeoutPluginConfig
  property_count: 6
  slug: kong-upstreamtimeoutpluginconfig
- name: UrlCustomField
  property_count: 2
  slug: kong-urlcustomfield
- name: UsageAttributionSubjectKey
  property_count: 0
  slug: kong-usageattributionsubjectkey
- name: User
  property_count: 8
  slug: kong-user
- name: UserConfiguration
  property_count: 6
  slug: kong-userconfiguration
- name: UserId
  property_count: 0
  slug: kong-userid
- name: UUID
  property_count: 0
  slug: kong-uuid
- name: UuidFieldFilter
  property_count: 3
  slug: kong-uuidfieldfilter
- name: API Specification Validation Request Payload
  property_count: 1
  slug: kong-validateapispecrequestpayload
- name: API Specification Validation Success Response
  property_count: 1
  slug: kong-validateapispecsuccessresponse
- name: Vault
  property_count: 8
  slug: kong-vault
- name: VaultAuthPlugin
  property_count: 0
  slug: kong-vaultauthplugin
- name: VaultAuthPluginConfig
  property_count: 5
  slug: kong-vaultauthpluginconfig
- name: VerifyDcrProviderResponse
  property_count: 2
  slug: kong-verifydcrproviderresponse
- name: Version List
  property_count: 0
  slug: kong-versionlist
- name: VirtualCluster
  property_count: 12
  slug: kong-virtualcluster
- name: VirtualClusterACLMode
  property_count: 0
  slug: kong-virtualclusteraclmode
- name: VirtualClusterAuthenticationAnonymous
  property_count: 1
  slug: kong-virtualclusterauthenticationanonymous
- name: VirtualClusterAuthenticationAudience
  property_count: 1
  slug: kong-virtualclusterauthenticationaudience
- name: VirtualClusterAuthenticationClaimsMapping
  property_count: 2
  slug: kong-virtualclusterauthenticationclaimsmapping
- name: VirtualClusterAuthenticationClientCertificate
  property_count: 1
  slug: kong-virtualclusterauthenticationclientcertificate
- name: VirtualClusterAuthenticationJWKS
  property_count: 3
  slug: kong-virtualclusterauthenticationjwks
- name: VirtualClusterAuthenticationOauthBearer
  property_count: 5
  slug: kong-virtualclusterauthenticationoauthbearer
- name: VirtualClusterAuthenticationPrincipal
  property_count: 2
  slug: kong-virtualclusterauthenticationprincipal
- name: VirtualClusterAuthenticationPrincipalSensitiveDataAware
  property_count: 2
  slug: kong-virtualclusterauthenticationprincipalsensitivedataaware
- name: VirtualClusterAuthenticationSaslPlain
  property_count: 3
  slug: kong-virtualclusterauthenticationsaslplain
- name: VirtualClusterAuthenticationSaslPlainSensitiveDataAware
  property_count: 3
  slug: kong-virtualclusterauthenticationsaslplainsensitivedataaware
- name: VirtualClusterAuthenticationSaslScram
  property_count: 2
  slug: kong-virtualclusterauthenticationsaslscram
- name: VirtualClusterAuthenticationScheme
  property_count: 0
  slug: kong-virtualclusterauthenticationscheme
- name: VirtualClusterAuthenticationSchemes
  property_count: 0
  slug: kong-virtualclusterauthenticationschemes
- name: VirtualClusterAuthenticationSensitiveDataAwareScheme
  property_count: 0
  slug: kong-virtualclusterauthenticationsensitivedataawarescheme
- name: VirtualClusterAuthenticationSensitiveDataAwareSchemes
  property_count: 0
  slug: kong-virtualclusterauthenticationsensitivedataawareschemes
- name: VirtualClusterAuthenticationValidate
  property_count: 2
  slug: kong-virtualclusterauthenticationvalidate
- name: VirtualClusterDNSLabel
  property_count: 0
  slug: kong-virtualclusterdnslabel
- name: VirtualClusterName
  property_count: 0
  slug: kong-virtualclustername
- name: VirtualClusterNamespace
  property_count: 3
  slug: kong-virtualclusternamespace
- name: VirtualClusterNamespaceAdditionalProperties
  property_count: 2
  slug: kong-virtualclusternamespaceadditionalproperties
- name: VirtualClusterNamespaceIdSelector
  property_count: 0
  slug: kong-virtualclusternamespaceidselector
- name: VirtualClusterNamespaceIdSelectorExactList
  property_count: 2
  slug: kong-virtualclusternamespaceidselectorexactlist
- name: VirtualClusterNamespaceIdSelectorGlob
  property_count: 2
  slug: kong-virtualclusternamespaceidselectorglob
- name: VirtualClusterNamespaceTopicSelector
  property_count: 0
  slug: kong-virtualclusternamespacetopicselector
- name: VirtualClusterNamespaceTopicSelectorExactList
  property_count: 3
  slug: kong-virtualclusternamespacetopicselectorexactlist
- name: VirtualClusterNamespaceTopicSelectorGlob
  property_count: 3
  slug: kong-virtualclusternamespacetopicselectorglob
- name: VirtualClusterReference
  property_count: 0
  slug: kong-virtualclusterreference
- name: VirtualClusterReferenceById
  property_count: 1
  slug: kong-virtualclusterreferencebyid
- name: VirtualClusterReferenceByName
  property_count: 1
  slug: kong-virtualclusterreferencebyname
- name: VirtualClusterTopicAlias
  property_count: 4
  slug: kong-virtualclustertopicalias
- name: VirtualClusterTopicAliasConflict
  property_count: 0
  slug: kong-virtualclustertopicaliasconflict
- name: VisibilityStatus
  property_count: 0
  slug: kong-visibilitystatus
- name: WebsocketSizeLimitPlugin
  property_count: 0
  slug: kong-websocketsizelimitplugin
- name: WebsocketSizeLimitPluginConfig
  property_count: 6
  slug: kong-websocketsizelimitpluginconfig
- name: WebsocketValidatorPlugin
  property_count: 0
  slug: kong-websocketvalidatorplugin
- name: WebsocketValidatorPluginConfig
  property_count: 6
  slug: kong-websocketvalidatorpluginconfig
- name: Workspace
  property_count: 7
  slug: kong-workspace
- name: XmlThreatProtectionPlugin
  property_count: 0
  slug: kong-xmlthreatprotectionplugin
- name: XmlThreatProtectionPluginConfig
  property_count: 6
  slug: kong-xmlthreatprotectionpluginconfig
- name: ZipkinPlugin
  property_count: 0
  slug: kong-zipkinplugin
- name: ZipkinPluginConfig
  property_count: 6
  slug: kong-zipkinpluginconfig
json_structures:
- name: Kong Gateway Admin Certificate Input Structure
  property_count: 6
  slug: kong-gateway-admin-certificate-input-structure
- name: Kong Gateway Admin Certificate List Structure
  property_count: 3
  slug: kong-gateway-admin-certificate-list-structure
- name: Kong Gateway Admin Certificate Structure
  property_count: 9
  slug: kong-gateway-admin-certificate-structure
- name: Kong Gateway Admin Consumer Input Structure
  property_count: 3
  slug: kong-gateway-admin-consumer-input-structure
- name: Kong Gateway Admin Consumer List Structure
  property_count: 3
  slug: kong-gateway-admin-consumer-list-structure
- name: Kong Gateway Admin Consumer Structure
  property_count: 6
  slug: kong-gateway-admin-consumer-structure
- name: Kong Gateway Admin Error Structure
  property_count: 4
  slug: kong-gateway-admin-error-structure
- name: Kong Gateway Admin Healthchecks Structure
  property_count: 3
  slug: kong-gateway-admin-healthchecks-structure
- name: Kong Gateway Admin Node Info Structure
  property_count: 8
  slug: kong-gateway-admin-node-info-structure
- name: Kong Gateway Admin Node Status Structure
  property_count: 4
  slug: kong-gateway-admin-node-status-structure
- name: Kong Gateway Admin Plugin Input Structure
  property_count: 11
  slug: kong-gateway-admin-plugin-input-structure
- name: Kong Gateway Admin Plugin List Structure
  property_count: 3
  slug: kong-gateway-admin-plugin-list-structure
- name: Kong Gateway Admin Plugin Structure
  property_count: 14
  slug: kong-gateway-admin-plugin-structure
- name: Kong Gateway Admin Route Input Structure
  property_count: 20
  slug: kong-gateway-admin-route-input-structure
- name: Kong Gateway Admin Route List Structure
  property_count: 3
  slug: kong-gateway-admin-route-list-structure
- name: Kong Gateway Admin Route Structure
  property_count: 23
  slug: kong-gateway-admin-route-structure
- name: Kong Gateway Admin Service Input Structure
  property_count: 16
  slug: kong-gateway-admin-service-input-structure
- name: Kong Gateway Admin Service List Structure
  property_count: 3
  slug: kong-gateway-admin-service-list-structure
- name: Kong Gateway Admin Service Structure
  property_count: 19
  slug: kong-gateway-admin-service-structure
- name: Kong Gateway Admin Target Input Structure
  property_count: 3
  slug: kong-gateway-admin-target-input-structure
- name: Kong Gateway Admin Target List Structure
  property_count: 3
  slug: kong-gateway-admin-target-list-structure
- name: Kong Gateway Admin Target Structure
  property_count: 7
  slug: kong-gateway-admin-target-structure
- name: Kong Gateway Admin Upstream Input Structure
  property_count: 16
  slug: kong-gateway-admin-upstream-input-structure
- name: Kong Gateway Admin Upstream List Structure
  property_count: 3
  slug: kong-gateway-admin-upstream-list-structure
- name: Kong Gateway Admin Upstream Structure
  property_count: 19
  slug: kong-gateway-admin-upstream-structure
- name: Kong Structure
  property_count: 0
  slug: kong-structure
jsonld:
- class_count: 2
  name: Kong Context
  property_count: 7
  slug: kong-context
- class_count: 0
  name: Kong Gateway Admin Context
  property_count: 0
  slug: kong-gateway-admin-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Kong
nav: Providers
network: true
overview: 'Kong publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 139 APIs, including Add-Ons API, API Attributes API, API Documentation API, and 136 more. Tagged areas include Kong, API Gateway, AI Gateway, AI Connectivity, and Agent Gateway.


  The Kong catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 3 Spectral governance rulesets.


  Kong''s developer surface includes CLI, authentication, documentation, developer portal, signup flow, getting-started guide, engineering blog, and 58 more developer resources.'
plans:
- name: Kong Plans Pricing
  plan_count: 6
  slug: kong-plans-pricing
- name: Kong Price Estimates
  plan_count: 0
  slug: kong-price-estimates
random_paper: 31
rate_limits:
- limit_count: 0
  name: Kong Rate Limits
  slug: kong-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Kong — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: kong-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Kong API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 3
  slug: kong-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Kong API Rules
  rule_count: 17
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 8
  slug: kong-spectral-rules
score:
  band: exemplar
  composite: 74.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: base
      contribution: 2.06
      facet: open_source
      score: 89.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 68.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.05
  coverage:
    artifact_dirs: 50
    catalog_earned: 66.4
    catalog_earned_first_party: 12.0
    catalog_gap: 48.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 45.5
    contract_quality: 71.8
    developer_ergonomics: 63.4
    discoverability: 75.0
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 89.0
  previous_composite: 74.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 132
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/kong/kong-2026-06-20T184130.png
security:
- kind: authentication
  name: Kong Authentication
  slug: kong-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Kong Domain Security
  slug: kong-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: mcp-list
  slug: kong-mcp-list-skill
  url: https://artifacts.apis.io/kong/skills/kong-mcp-list-skill.md
slug: kong
tags:
- Kong
- API Gateway
- AI Gateway
- AI Connectivity
- Agent Gateway
- Event Gateway
- MCP Registry
- Service Mesh
- LLM
- Kafka
- Konnect
- Open Source
- API Management
use_cases:
- description: Route, secure, and observe traffic to microservices with authentication, rate limiting, and request transformations.
  name: API Gateway for Microservices
- description: Manage APIs across hybrid and multi-cloud environments with centralized control through Kong Konnect.
  name: Multi-Cloud API Management
- description: Implement zero-trust security with mTLS, OAuth2, JWT validation, and API key authentication at the gateway layer.
  name: Zero-Trust Security
- description: Govern LLM, MCP, and agent-to-agent traffic with prompt firewalls, semantic caching, token budgets, and per-agent cost allocation.
  name: AI and Agent Connectivity
- description: Apply per-topic identity-aware policies and quotas to Kafka traffic without rebuilding producers and consumers.
  name: Kafka Governance at Scale
- description: Manage the full API lifecycle from design with Insomnia to deployment, monetization, and monitoring with Kong Konnect.
  name: API Lifecycle Management
- description: Protect backend services with configurable rate limiting, request size limits, and traffic shaping policies.
  name: Rate Limiting and Traffic Control
website: https://konghq.com
---
