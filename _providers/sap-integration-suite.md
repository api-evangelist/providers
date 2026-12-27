---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: SAP Integration Suite Agentic Access
  operation_count: 26
  slug: sap-integration-suite-agentic-access
  summary_line: 26 operations · 7 acting
api_count: 2
apis:
- description: The SAP Integration Advisor API provides access to the library of message implementation guidelines (MIGs) and mapping guidelines (MAGs) used to simplify B2B and A2A integration scenarios. It supports
  name: SAP Integration Advisor API
  slug: sap-integration-advisor
- description: The SAP Open Connectors API (formerly Cloud Elements) provides a unified REST interface to connect to over 160 third-party cloud applications using pre-built connectors. It normalizes disparate API en
  name: SAP Open Connectors API
  slug: sap-open-connectors
- description: The SAP Trading Partner Management API supports setup and management of B2B trading partner relationships, agreements, and communication channels within SAP Integration Suite. It enables automation of
  name: SAP Trading Partner Management API
  slug: sap-trading-partner-management
- description: The SAP Event Mesh API provides access to the event brokering service within SAP Business Technology Platform that enables applications to communicate through asynchronous events. It supports publishi
  name: SAP Event Mesh API
  slug: sap-event-mesh
- description: The SAP Integration Suite Advanced Event Mesh (AEM) REST API provides management capabilities for event brokers, message queues, topic subscriptions, and event broker services. It enables programmatic
  name: SAP Integration Suite Advanced Event Mesh API
  slug: sap-integration-suite-advanced-event-mesh
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Manage API products bundling multiple APIs
  name: SAP Integration Suite API Products API
  phrasing_intents:
  - id: listAPIProducts
    intent: List API products
    question: Which API products are available in my API Management tenant?
  - id: createAPIProduct
    intent: Create an API product
    question: How do I bundle several API proxies into one API product?
  - id: getAPIProduct
    intent: Get an API product
    question: What API proxies are included in a particular API product?
  phrasing_ops: 3
  slug: sap-integration-suite-api-products-api
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Manage API proxy configurations
  name: SAP Integration Suite API Proxies API
  phrasing_intents:
  - id: listAPIProxies
    intent: List API proxies in API Management
    question: Which API proxies are defined in my API Management tenant?
  - id: createAPIProxy
    intent: Create an API proxy
    question: How do I create a new API proxy that routes to a backend service?
  - id: getAPIProxy
    intent: Get an API proxy
    question: What target endpoint and version does a given API proxy have?
  - id: updateAPIProxy
    intent: Update an API proxy
    question: How do I change the target endpoint of an existing API proxy?
  - id: deleteAPIProxy
    intent: Delete an API proxy
    question: How do I delete an API proxy I no longer need?
  phrasing_ops: 5
  slug: sap-integration-suite-api-proxies-api
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Manage developer applications and credentials
  name: SAP Integration Suite Applications API
  phrasing_intents:
  - id: listApplications
    intent: List developer applications
    question: Which developer applications have been registered in the API portal?
  - id: getApplication
    intent: Get a developer application
    question: How do I look up one developer application by ID?
  phrasing_ops: 2
  slug: sap-integration-suite-applications-api
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Manage developer accounts
  name: SAP Integration Suite Developers API
  phrasing_intents:
  - id: listDevelopers
    intent: List developers registered in the portal
    question: Which developers have registered in the API portal?
  phrasing_ops: 1
  slug: sap-integration-suite-developers-api
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Deploy and manage integration flow artifacts
  name: SAP Integration Suite Integration Flows API
  phrasing_intents:
  - id: listIntegrationDesigntimeArtifacts
    intent: List design-time artifacts in a package
    question: Which integration flows and artifacts are in a given integration package?
  - id: getIntegrationDesigntimeArtifact
    intent: Get a design-time integration artifact
    question: How do I fetch the definition of one integration flow in a package?
  - id: deployIntegrationDesigntimeArtifact
    intent: Deploy an integration flow to runtime
    question: How do I compile and deploy an integration flow to the runtime?
  phrasing_ops: 3
  slug: sap-integration-suite-integration-flows-api
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Manage integration packages and their content
  name: SAP Integration Suite Integration Packages API
  phrasing_intents:
  - id: listIntegrationPackages
    intent: List integration packages
    question: Which integration packages exist in my tenant?
  - id: getIntegrationPackage
    intent: Get an integration package
    question: How do I look up one integration package by ID?
  phrasing_ops: 2
  slug: sap-integration-suite-integration-packages-api
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Manage key-value map configurations
  name: SAP Integration Suite Key Value Maps API
  phrasing_intents:
  - id: listKeyValueMaps
    intent: List key-value maps
    question: Which key-value maps are configured in my API Management tenant?
  - id: createKeyValueMap
    intent: Create a key-value map
    question: How do I store configuration data as key-value pairs?
  phrasing_ops: 2
  slug: sap-integration-suite-key-value-maps-api
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Retrieve message processing logs and audit information
  name: SAP Integration Suite Message Processing Logs API
  phrasing_intents:
  - id: listMessageProcessingLogs
    intent: List message processing logs
    question: How do I see the processing logs for all my integration flows?
  - id: getMessageProcessingLog
    intent: Get a message processing log
    question: How do I read one message processing log entry by GUID?
  - id: getMessageProcessingLogAdapterAttributes
    intent: Get adapter attributes of a message log
    question: How do I see the adapter-specific attributes of a message processing log?
  phrasing_ops: 3
  slug: sap-integration-suite-message-processing-logs-api
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Manage deployed runtime artifacts
  name: SAP Integration Suite Runtime Artifacts API
  phrasing_intents:
  - id: listRuntimeArtifacts
    intent: List deployed integration artifacts
    question: Which integration flows and artifacts are deployed in my runtime?
  - id: getRuntimeArtifact
    intent: Get a deployed integration artifact
    question: What is the status of a specific deployed integration artifact?
  - id: undeployRuntimeArtifact
    intent: Undeploy an integration artifact
    question: How do I remove an integration flow from the runtime?
  phrasing_ops: 3
  slug: sap-integration-suite-runtime-artifacts-api
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Discover and manage service endpoints
  name: SAP Integration Suite Service Endpoints API
  phrasing_intents:
  - id: listServiceEndpoints
    intent: List service endpoints in the tenant
    question: Which service endpoints are registered in my Integration Suite tenant?
  phrasing_ops: 1
  slug: sap-integration-suite-service-endpoints-api
- baseURL: https://{host}/api/v1
  baseurl_source: declared
  description: Manage global and local variables
  name: SAP Integration Suite Variables API
  phrasing_intents:
  - id: listVariables
    intent: List integration variables
    question: Which integration variables are defined in my tenant?
  phrasing_ops: 1
  slug: sap-integration-suite-variables-api
arazzos:
- description: Inventory deployed runtime artifacts, inspect a chosen one, and list its service endpoints.
  name: SAP Integration Suite Catalog Runtime Endpoints
  slug: sap-integration-suite-catalog-runtime-endpoints-workflow
- description: Deploy an integration flow, wait for it to start, then verify recent message processing succeeded.
  name: SAP Integration Suite Deploy And Verify Flow
  slug: sap-integration-suite-deploy-and-verify-flow-workflow
- description: Discover an integration flow inside a package, deploy it, and poll the runtime until it starts.
  name: SAP Integration Suite Deploy Flow From Package
  slug: sap-integration-suite-deploy-flow-from-package-workflow
- description: Find failed message processing logs, read the worst offender in detail, and pull its adapter attributes.
  name: SAP Integration Suite Monitor Failed Messages
  slug: sap-integration-suite-monitor-failed-messages-workflow
- description: Compare a package's design-time artifacts against what is deployed in the runtime to surface drift.
  name: SAP Integration Suite Package Deployment Drift
  slug: sap-integration-suite-package-deployment-drift-workflow
- description: List existing key-value maps, and create a new one only if it does not already exist.
  name: SAP Integration Suite Provision Key Value Map
  slug: sap-integration-suite-provision-key-value-map-workflow
- description: Create an API proxy, confirm it, then bundle it into a published API product with a quota.
  name: SAP Integration Suite Publish API Product
  slug: sap-integration-suite-publish-api-product-workflow
- description: Confirm an API proxy exists, list products to check for dependents, then delete the proxy.
  name: SAP Integration Suite Retire API Proxy
  slug: sap-integration-suite-retire-api-proxy-workflow
- description: Verify a developer exists, read their application, and confirm the API product it subscribes to.
  name: SAP Integration Suite Review Application Access
  slug: sap-integration-suite-review-application-access-workflow
- description: Read a single message processing log by GUID, pull its adapter attributes, and find correlated messages.
  name: SAP Integration Suite Trace Message By GUID
  slug: sap-integration-suite-trace-message-by-guid-workflow
- description: Confirm a runtime artifact is deployed, undeploy it, and verify it is gone.
  name: SAP Integration Suite Undeploy Runtime Artifact
  slug: sap-integration-suite-undeploy-runtime-artifact-workflow
- description: Look up an API proxy by name and update it if it exists, otherwise create it.
  name: SAP Integration Suite Upsert API Proxy
  slug: sap-integration-suite-upsert-api-proxy-workflow
artifact_total: 73
collections:
- collection_type: postman
  name: SAP API Management API
  slug: postman-sap-integration-suite-api-management
- collection_type: postman
  name: SAP Cloud Integration API
  slug: postman-sap-integration-suite-cloud-integration
- collection_type: open
  name: SAP API Management API
  slug: open-sap-integration-suite-api-management
- collection_type: open
  name: SAP API Management API Products API
  slug: open-sap-integration-suite-api-products-api
- collection_type: open
  name: SAP API Management API Products API Proxies API
  slug: open-sap-integration-suite-api-proxies-api
- collection_type: open
  name: SAP API Management API Products Applications API
  slug: open-sap-integration-suite-applications-api
- collection_type: open
  name: SAP Cloud Integration API
  slug: open-sap-integration-suite-cloud-integration
- collection_type: open
  name: SAP API Management API Products Developers API
  slug: open-sap-integration-suite-developers-api
- collection_type: open
  name: SAP API Management API Products Integration Flows API
  slug: open-sap-integration-suite-integration-flows-api
- collection_type: open
  name: SAP API Management API Products Integration Packages API
  slug: open-sap-integration-suite-integration-packages-api
- collection_type: open
  name: SAP API Management API Products Key Value Maps API
  slug: open-sap-integration-suite-key-value-maps-api
- collection_type: open
  name: SAP API Management API Products Message Processing Logs API
  slug: open-sap-integration-suite-message-processing-logs-api
- collection_type: open
  name: SAP API Management API Products Runtime Artifacts API
  slug: open-sap-integration-suite-runtime-artifacts-api
- collection_type: open
  name: SAP API Management API Products Service Endpoints API
  slug: open-sap-integration-suite-service-endpoints-api
- collection_type: open
  name: SAP API Management API Products Variables API
  slug: open-sap-integration-suite-variables-api
common:
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/rules/sap-integration-suite-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-integration-suite-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/rules/sap-integration-suite-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-integration-suite-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/data-model/sap-integration-suite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-integration-suite-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sap-integration-suite/security/sap-integration-suite-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-integration-suite-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/errors/sap-integration-suite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-integration-suite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/conformance/sap-integration-suite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-integration-suite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sap-integration-suite/llms/sap-integration-suite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-integration-suite-llms.txt
- group: other
  href: https://artifacts.apis.io/sap-integration-suite/a2a/sap-integration-suite-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sap-integration-suite-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sap-integration-suite/well-known/sap-integration-suite-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-integration-suite-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-integration-suite/well-known/sap-integration-suite-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-integration-suite-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-integration-suite/well-known/sap-integration-suite-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-integration-suite-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-integration-suite/well-known/sap-integration-suite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-integration-suite-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-integration-suite/hosts/sap-integration-suite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-integration-suite-hosts.yml
- group: other
  href: https://artifacts.apis.io/sap-integration-suite/vendors/sap-integration-suite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-integration-suite-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/sap-integration-suite/plans/sap-integration-suite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-integration-suite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sap-integration-suite/rate-limits/sap-integration-suite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sap-integration-suite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sap-integration-suite/finops/sap-integration-suite-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-integration-suite-finops.yml
- group: other
  href: https://artifacts.apis.io/sap-integration-suite/capabilities/sap-integration-suite-capability-edges.yml
  title: SAP Integration Suite Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-integration-suite-capability-edges.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: agent
  href: https://artifacts.apis.io/sap-integration-suite/agentic-access/sap-integration-suite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-integration-suite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap-integration-suite/security/sap-integration-suite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-integration-suite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-integration-suite/security/sap-integration-suite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-integration-suite-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap-integration-suite/authentication/sap-integration-suite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-integration-suite-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sap-integration-suite/overview
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-catalog-runtime-endpoints-workflow.yml
  title: SAP Integration Suite Catalog Runtime Endpoints
  type: Arazzo
  url: arazzo/sap-integration-suite-catalog-runtime-endpoints-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-deploy-and-verify-flow-workflow.yml
  title: SAP Integration Suite Deploy And Verify Flow
  type: Arazzo
  url: arazzo/sap-integration-suite-deploy-and-verify-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-deploy-flow-from-package-workflow.yml
  title: SAP Integration Suite Deploy Flow From Package
  type: Arazzo
  url: arazzo/sap-integration-suite-deploy-flow-from-package-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-monitor-failed-messages-workflow.yml
  title: SAP Integration Suite Monitor Failed Messages
  type: Arazzo
  url: arazzo/sap-integration-suite-monitor-failed-messages-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-package-deployment-drift-workflow.yml
  title: SAP Integration Suite Package Deployment Drift
  type: Arazzo
  url: arazzo/sap-integration-suite-package-deployment-drift-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-provision-key-value-map-workflow.yml
  title: SAP Integration Suite Provision Key Value Map
  type: Arazzo
  url: arazzo/sap-integration-suite-provision-key-value-map-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-publish-api-product-workflow.yml
  title: SAP Integration Suite Publish API Product
  type: Arazzo
  url: arazzo/sap-integration-suite-publish-api-product-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-retire-api-proxy-workflow.yml
  title: SAP Integration Suite Retire API Proxy
  type: Arazzo
  url: arazzo/sap-integration-suite-retire-api-proxy-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-review-application-access-workflow.yml
  title: SAP Integration Suite Review Application Access
  type: Arazzo
  url: arazzo/sap-integration-suite-review-application-access-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-trace-message-by-guid-workflow.yml
  title: SAP Integration Suite Trace Message By GUID
  type: Arazzo
  url: arazzo/sap-integration-suite-trace-message-by-guid-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-undeploy-runtime-artifact-workflow.yml
  title: SAP Integration Suite Undeploy Runtime Artifact
  type: Arazzo
  url: arazzo/sap-integration-suite-undeploy-runtime-artifact-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/arazzo/sap-integration-suite-upsert-api-proxy-workflow.yml
  title: SAP Integration Suite Upsert API Proxy
  type: Arazzo
  url: arazzo/sap-integration-suite-upsert-api-proxy-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://api.sap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/integration-suite
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/technology-platform/integration-suite.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/integration-suite/sap-integration-suite/what-is-sap-integration-suite
- group: auth
  title: ''
  type: Authentication
  url: https://help.sap.com/docs/integration-suite/sap-integration-suite/setting-up-oauth-inbound-authentication
- group: company
  title: ''
  type: Blog
  url: https://blogs.sap.com/tags/73554900100700002542/
- group: operate
  title: ''
  type: Community
  url: https://community.sap.com/topics/integration-suite
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP-samples
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/agreements/policies/cloud-platform.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sap.com/products/technology-platform/integration-suite/pricing.html
- group: learn
  title: ''
  type: Tutorials
  url: https://developers.sap.com/tutorial-navigator.html?tag=software-product%3Atechnology-platform%2Fsap-integration-suite
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/vocabulary/sap-integration-suite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-integration-suite-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sap-integration-suite/rules/sap-integration-suite-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sap-integration-suite-rules.yml
coverage:
  checked: '2026-11-25'
  detail: SAP Business Accelerator Hub (api.sap.com) serves the Integration Suite API specification downloads only behind an SAP login, returning an HTML login shell to anonymous GETs.
  evidence:
  - status: 200
    url: https://api.sap.com/odata/1.0/catalog.svc/APIContent.APIs('IntegrationContent')/$value?type=json
  reason: customer-only-docs
  state: gated
created: '2026-03-16'
description: SAP Integration Suite is an enterprise integration platform as a service (iPaaS) that connects applications, processes, and people across cloud and on-premises environments. It includes capabilities for Cloud Integration, API Management, Integration Advisor, Open Connectors, Trading Partner Management, and Event Mesh as part of SAP Business Technology Platform (BTP). It enables seamless connectivity between SAP and non-SAP systems.
examples:
- key_count: 2
  name: SAP Integration Suite List Integration Packages Example
  slug: sap-integration-suite-list-integration-packages-example
- key_count: 2
  name: SAP Integration Suite List Message Processing Logs Example
  slug: sap-integration-suite-list-message-processing-logs-example
finops:
- has_sources: true
  method: derived
  name: SAP Integration Suite Finops
  primary_unit: ''
  service_category: ''
  slug: sap-integration-suite-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sap-integration-suite.png
json_schemas:
- name: APIProduct
  property_count: 8
  slug: sap-integration-suite-apiproduct
- name: APIProductRequest
  property_count: 4
  slug: sap-integration-suite-apiproductrequest
- name: APIProxy
  property_count: 10
  slug: sap-integration-suite-apiproxy
- name: APIProxyRequest
  property_count: 6
  slug: sap-integration-suite-apiproxyrequest
- name: Application
  property_count: 8
  slug: sap-integration-suite-application
- name: Developer
  property_count: 6
  slug: sap-integration-suite-developer
- name: SAP Integration Package
  property_count: 10
  slug: sap-integration-suite-integration-package
- name: IntegrationArtifact
  property_count: 8
  slug: sap-integration-suite-integrationartifact
- name: IntegrationPackage
  property_count: 10
  slug: sap-integration-suite-integrationpackage
- name: KeyValueMap
  property_count: 4
  slug: sap-integration-suite-keyvaluemap
- name: SAP Message Processing Log
  property_count: 11
  slug: sap-integration-suite-message-processing-log
- name: MessageProcessingLog
  property_count: 11
  slug: sap-integration-suite-messageprocessinglog
- name: RuntimeArtifact
  property_count: 8
  slug: sap-integration-suite-runtimeartifact
- name: ServiceEndpoint
  property_count: 5
  slug: sap-integration-suite-serviceendpoint
- name: Variable
  property_count: 5
  slug: sap-integration-suite-variable
json_structures:
- name: SAP Integration Suite Integration Package Structure
  property_count: 0
  slug: sap-integration-suite-integration-package-structure
- name: SAP Integration Suite Structure
  property_count: 0
  slug: sap-integration-suite-structure
jsonld:
- class_count: 20
  name: Sap Integration Suite Context
  property_count: 6
  slug: sap-integration-suite-context
layout: provider
modified: '2026-08-21'
name: SAP Integration Suite
nav: Providers
network: true
overview: 'SAP Integration Suite publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including API Products API, API Proxies API, Applications API, and 13 more. Tagged areas include API Management, Cloud Integration, Enterprise Integration, Event Mesh, and iPaaS.


  The SAP Integration Suite catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SAP Integration Suite''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, pricing, and 45 more developer resources.'
plans:
- name: SAP Integration Suite Plans Pricing
  plan_count: 0
  slug: sap-integration-suite-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: SAP Integration Suite Rate Limits
  slug: sap-integration-suite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SAP Integration Suite — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sap-integration-suite-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: SAP Integration Suite API Rules
  rule_count: 11
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 10
  slug: sap-integration-suite-rules
scopes:
- name: SAP Integration Suite Scopes
  scope_count: 0
  slug: sap-integration-suite-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.55
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 45.3
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sap-integration-suite/sap-integration-suite-2026-06-20T193428.png
security:
- kind: authentication
  name: SAP Integration Suite Authentication
  slug: sap-integration-suite-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SAP Integration Suite Domain Security
  slug: sap-integration-suite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAP Integration Suite Vulnerability Disclosure
  slug: sap-integration-suite-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sap-integration-suite
tags:
- API Management
- Cloud Integration
- Enterprise Integration
- Event Mesh
- iPaaS
- SAP
- SAP BTP
website: https://www.sap.com/products/technology-platform/integration-suite.html
---
