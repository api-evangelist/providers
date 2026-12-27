---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 0
  name: SAP Business Technology Platform Agentic Access
  operation_count: 176
  slug: sap-btp-agentic-access
  summary_line: 176 operations · 77 acting
api_count: 5
apis:
- description: REST APIs for managing SAP BTP global accounts, subaccounts, directories, and entitlements. Provides programmatic control over the platform hierarchy and service provisioning.
  name: SAP BTP Core Services API
  slug: sap-btp-core-services-api
- description: OAuth 2.0-based authorization and trust management service for SAP BTP. Handles user authentication, client credentials grants, and JWT token issuance for service-to-service communication.
  name: SAP Authorization and Trust Management Service API (XSUAA)
  slug: sap-authorization-and-trust-management-service-api-xsuaa
- description: REST API for retrieving and managing connectivity destinations in SAP BTP. Used by applications to look up connection parameters for remote services and on-premise systems.
  name: SAP Destination Service API
  slug: sap-destination-service-api
- description: APIs for SAP Integration Suite, providing cloud integration, API management, event mesh, and integration advisor capabilities for connecting SAP and third-party systems.
  name: SAP Integration Suite API
  slug: sap-integration-suite-api
- description: REST API for configuring and receiving alerts about events in SAP BTP services. Enables proactive monitoring, incident response, and budget threshold notifications.
  name: SAP Alert Notification Service API
  slug: sap-alert-notification-service-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Agents <br/>SAP Service Manager agents are representatives of the Service Manager's functionality in the platform you use.<br/>They are deployed in your runtime platform (e.g., Kubernetes cluster) and
  name: SAP Business Technology Platform Agents API
  slug: sap-btp-agents-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: The Application API from SAP Business Technology Platform — 4 operation(s) for application.
  name: SAP Business Technology Platform Application API
  slug: sap-btp-application-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to artifacts, e.g. datasets and models
  name: SAP Business Technology Platform Artifact API
  slug: sap-btp-artifact-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to configurations for executions and deployments
  name: SAP Business Technology Platform Configuration API
  slug: sap-btp-configuration-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to deployments
  name: SAP Business Technology Platform Deployment API
  slug: sap-btp-deployment-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to dockerRegistrySecrets
  name: SAP Business Technology Platform Docker Registry Secret API
  slug: sap-btp-docker-registry-secret-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to executables
  name: SAP Business Technology Platform Executable API
  slug: sap-btp-executable-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to executions
  name: SAP Business Technology Platform Execution API
  slug: sap-btp-execution-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to executionSchedules
  name: SAP Business Technology Platform Execution Schedule API
  slug: sap-btp-execution-schedule-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: The File API from SAP Business Technology Platform — 1 operation(s) for file.
  name: SAP Business Technology Platform File API
  slug: sap-btp-file-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to usage information for a tenant
  name: SAP Business Technology Platform KPI API
  slug: sap-btp-kpi-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Metadata about API provider and capabilities
  name: SAP Business Technology Platform Meta API
  slug: sap-btp-meta-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: The Metadata Configurations API from SAP Business Technology Platform — 4 operation(s) for metadata configurations.
  name: SAP Business Technology Platform Metadata Configurations API
  slug: sap-btp-metadata-configurations-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access metrics of training runs
  name: SAP Business Technology Platform Metrics API
  slug: sap-btp-metrics-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to objectStoreSecrets
  name: SAP Business Technology Platform Object Store Secret API
  slug: sap-btp-object-store-secret-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Operations <br/>Operations are long-running background jobs created after specific SAP Service Manager APIs have been called.<br> Use the Operations API to get the status of these jobs.
  name: SAP Business Technology Platform Operations API
  slug: sap-btp-operations-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Run an orchestrated completion inference request
  name: SAP Business Technology Platform Orchestrated Completion API
  slug: sap-btp-orchestrated-completion-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Make an embeddings request
  name: SAP Business Technology Platform Orchestrated Embeddings API
  slug: sap-btp-orchestrated-embeddings-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Lifecycle management of orchestration configs
  name: SAP Business Technology Platform Orchestration Configs API
  slug: sap-btp-orchestration-configs-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Tag for pipelines component
  name: SAP Business Technology Platform Pipelines API
  slug: sap-btp-pipelines-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Platforms<br/>Platforms are OSBAPI-enabled software systems on which applications and services are hosted. <br/> With the SAP Service Manager, you can now register your platform and enable it to consu
  name: SAP Business Technology Platform Platforms API
  slug: sap-btp-platforms-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Lifecycle management of prompt templates
  name: SAP Business Technology Platform Prompt Templates API
  slug: sap-btp-prompt-templates-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: The Repository API from SAP Business Technology Platform — 2 operation(s) for repository.
  name: SAP Business Technology Platform Repository API
  slug: sap-btp-repository-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: The Resource API from SAP Business Technology Platform — 2 operation(s) for resource.
  name: SAP Business Technology Platform Resource API
  slug: sap-btp-resource-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: The Resource Group API from SAP Business Technology Platform — 2 operation(s) for resource group.
  name: SAP Business Technology Platform Resource Group API
  slug: sap-btp-resource-group-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: The Resource Quota API from SAP Business Technology Platform — 7 operation(s) for resource quota.
  name: SAP Business Technology Platform Resource Quota API
  slug: sap-btp-resource-quota-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Tag for retrieval component
  name: SAP Business Technology Platform Retrieval API
  slug: sap-btp-retrieval-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to scenarios
  name: SAP Business Technology Platform Scenario API
  slug: sap-btp-scenario-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Access to generic secrets
  name: SAP Business Technology Platform Secret API
  slug: sap-btp-secret-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: The Service API from SAP Business Technology Platform — 2 operation(s) for service.
  name: SAP Business Technology Platform Service API
  slug: sap-btp-service-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Service Bindings<br/> Service bindings provide access details to existing service instances.</br> The access details are part of the service bindings' ‘credentials’ property, and typically include acc
  name: SAP Business Technology Platform Service Bindings API
  slug: sap-btp-service-bindings-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Service Brokers<br/> Service brokers act as brokers between the SAP Service Manager and a platform’s marketplace to advertise catalogues of service offerings and service plans. </br> They also receive
  name: SAP Business Technology Platform Service Brokers API
  slug: sap-btp-service-brokers-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Service Instances<br/> Service instances are instantiations of service plans that make the functionality of those service plans available for consumption.
  name: SAP Business Technology Platform Service Instances API
  slug: sap-btp-service-instances-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Service Offerings <br/>Service offerings are advertisements of the services that are supported by a service broker.<br/>For example, software that you can consume in the subaccount.</br> Service offer
  name: SAP Business Technology Platform Service Offerings API
  slug: sap-btp-service-offerings-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: 'Service Plans<br/> Service plans represent sets of capabilities provided by a service offering. <br/>For example, database service offerings provide different plans for different database versions or '
  name: SAP Business Technology Platform Service Plans API
  slug: sap-btp-service-plans-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: The Tenant Info API from SAP Business Technology Platform — 1 operation(s) for tenant info.
  name: SAP Business Technology Platform Tenant Info API
  slug: sap-btp-tenant-info-api
- baseURL: https://api.sap.com
  baseurl_source: declared
  description: Tag for vector component
  name: SAP Business Technology Platform Vector API
  slug: sap-btp-vector-api
artifact_total: 83
common:
- group: other
  href: https://artifacts.apis.io/sap-btp/capabilities/sap-btp-capability-edges.yml
  title: SAP Business Technology Platform Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-btp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sap-btp/agentic-access/sap-btp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-btp-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sap-btp/rules/sap-btp-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-btp-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-btp/json-ld/sap-btp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-btp-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap-btp/vocabulary/sap-btp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-btp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sap-btp/data-model/sap-btp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-btp-data-model.yml
- group: build
  href: https://artifacts.apis.io/sap-btp/cli/sap-btp-cli.yml
  title: ''
  type: CLI
  url: cli/sap-btp-cli.yml
- group: auth
  href: https://artifacts.apis.io/sap-btp/security/sap-btp-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-btp-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap-btp/errors/sap-btp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-btp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap-btp/conformance/sap-btp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-btp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sap-btp/llms/sap-btp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-btp-llms.txt
- group: other
  href: https://artifacts.apis.io/sap-btp/a2a/sap-btp-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sap-btp-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sap-btp/mcp/sap-btp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sap-btp-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sap-btp/well-known/sap-btp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-btp-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-btp/well-known/sap-btp-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-btp-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-btp/well-known/sap-btp-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-btp-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-btp/well-known/sap-btp-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-btp-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-btp/well-known/sap-btp-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-btp-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-btp/well-known/sap-btp-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-btp-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-btp/well-known/sap-btp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-btp-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-btp/hosts/sap-btp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-btp-hosts.yml
- group: other
  href: https://artifacts.apis.io/sap-btp/vendors/sap-btp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-btp-vendors.yml
- group: build
  href: https://artifacts.apis.io/sap-btp/packages/sap-btp-packages.yml
  title: ''
  type: SDKs
  url: packages/sap-btp-packages.yml
- group: build
  href: https://artifacts.apis.io/sap-btp/packages/sap-btp-packages.yml
  title: ''
  type: Packages
  url: packages/sap-btp-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/btp/sap-business-technology-platform/btp-getting-started
- group: auth
  href: https://artifacts.apis.io/sap-btp/authentication/sap-btp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-btp-authentication.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: auth
  href: https://artifacts.apis.io/sap-btp/security/sap-btp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-btp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-btp/security/sap-btp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-btp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/technology-platform.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/btp/sap-business-technology-platform/sap-business-technology-platform
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/SAP
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/sap-developers
- group: company
  title: ''
  type: Blog
  url: https://community.sap.com/t5/technology-blog-posts-by-sap/bg-p/technology-blog-sap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sap.com/products/technology-platform/pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: other
  title: ''
  type: X
  url: https://twitter.com/sapCommBlogs
- group: commercial
  href: https://artifacts.apis.io/sap-btp/plans/sap-btp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-btp-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/sap-btp/finops/sap-btp-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-btp-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sap.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP
created: '2026-06-13'
description: Cloud platform with REST APIs for application development, integration, data management, AI services, and analytics across the SAP ecosystem. SAP BTP unifies AI agents, applications, and data across SAP and third-party landscapes with secure, API-ready integrations.
finops:
- has_sources: false
  method: generated
  name: SAP Business Technology Platform Finops
  primary_unit: ''
  service_category: ''
  slug: sap-btp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sap-btp.png
json_schemas:
- name: AiArtifact
  property_count: 12
  slug: sap-btp-ai-artifact
- name: AiDeploymentResponseWithDetails
  property_count: 19
  slug: sap-btp-ai-deployment-response-with-details
- name: AiExecutionResponseWithDetails
  property_count: 16
  slug: sap-btp-ai-execution-response-with-details
- name: BckndArgoCDApplicationStatus
  property_count: 9
  slug: sap-btp-bcknd-argo-cdapplication-status
- name: BckndobjectStoreSecretStatus
  property_count: 2
  slug: sap-btp-bckndobject-store-secret-status
- name: BckndobjectStoreSecretWithSensitiveDataRequestForPostCall
  property_count: 9
  slug: sap-btp-bckndobject-store-secret-with-sensitive-data-request-for-post-call
- name: CompletionPostRequest
  property_count: 0
  slug: sap-btp-completion-post-request
- name: CompletionPostResponse
  property_count: 4
  slug: sap-btp-completion-post-response
- name: CompletionPostResponseStreaming
  property_count: 4
  slug: sap-btp-completion-post-response-streaming
- name: ConfigurationDocument
  property_count: 6
  slug: sap-btp-configuration-document
- name: createPipeline
  property_count: 0
  slug: sap-btp-create-pipeline
- name: CreateServiceBindingRequestPayload
  property_count: 5
  slug: sap-btp-create-service-binding-request-payload
- name: CreatedServiceInstanceResponseObject
  property_count: 14
  slug: sap-btp-created-service-instance-response-object
- name: EmbeddingsPostRequest
  property_count: 2
  slug: sap-btp-embeddings-post-request
- name: EmbeddingsPostResponse
  property_count: 3
  slug: sap-btp-embeddings-post-response
- name: getPipeline
  property_count: 0
  slug: sap-btp-get-pipeline
- name: MetadataConfigurationRequest
  property_count: 6
  slug: sap-btp-metadata-configuration-request
- name: OperationResponseObject
  property_count: 16
  slug: sap-btp-operation-response-object
- name: OrchestrationConfigGetResponse
  property_count: 9
  slug: sap-btp-orchestration-config-get-response
- name: OrchestrationConfigPostRequest
  property_count: 4
  slug: sap-btp-orchestration-config-post-request
- name: OrchestrationConfigPostResponse
  property_count: 5
  slug: sap-btp-orchestration-config-post-response
- name: patchPipeline
  property_count: 2
  slug: sap-btp-patch-pipeline
- name: PromptTemplateGetResponse
  property_count: 9
  slug: sap-btp-prompt-template-get-response
- name: PromptTemplatePostRequest
  property_count: 4
  slug: sap-btp-prompt-template-post-request
- name: PromptTemplatePostResponse
  property_count: 5
  slug: sap-btp-prompt-template-post-response
- name: RetrievalSearchInput
  property_count: 3
  slug: sap-btp-retrieval-search-input
- name: ServiceBindingResponseObject
  property_count: 13
  slug: sap-btp-service-binding-response-object
- name: ServiceInstanceResponseObject
  property_count: 17
  slug: sap-btp-service-instance-response-object
- name: ServiceOfferingResponseObject
  property_count: 16
  slug: sap-btp-service-offering-response-object
jsonld:
- class_count: 120
  name: Sap Btp Context
  property_count: 106
  slug: sap-btp-context
- class_count: 0
  name: Sap Btp Context
  property_count: 0
  slug: sap-btp
layout: provider
mcp_servers:
- description: ''
  name: SAP BTP MCP servers
  slug: sap-btp-mcp-servers
modified: '2026-11-25'
name: SAP Business Technology Platform
nav: Providers
network: true
overview: 'SAP Business Technology Platform publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Agents API, Application API, Artifact API, and 39 more. Tagged areas include SAP, Cloud Platform, Integration, Artificial Intelligence, and Data Management.


  The SAP Business Technology Platform catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  SAP Business Technology Platform''s developer surface includes CLI, getting-started guide, authentication, documentation, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: SAP Business Technology Platform Plans Pricing
  plan_count: 0
  slug: sap-btp-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: SAP Business Technology Platform Rate Limits
  slug: sap-btp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: SAP Business Technology Platform API Rules
  rule_count: 61
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 14
  slug: sap-btp-rules
scopes:
- name: SAP Business Technology Platform Scopes
  scope_count: 0
  slug: sap-btp-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 15.1
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 45.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.07
  coverage:
    artifact_dirs: 31
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 48.8
    discoverability: 86.7
    operational_transparency: 28.6
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 78.4
      derived: 0
      marker_coverage: 78.4
      total: 37
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/sap-btp/sap-btp-2026-06-20T193421.png
security:
- kind: authentication
  name: SAP Business Technology Platform Authentication
  slug: sap-btp-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: SAP Business Technology Platform Domain Security
  slug: sap-btp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAP Business Technology Platform Vulnerability Disclosure
  slug: sap-btp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sap-btp
tags:
- SAP
- Cloud Platform
- Integration
- Artificial Intelligence
- Data Management
- Analytics
- Application Development
- Enterprise
website: https://www.sap.com/products/technology-platform.html
---
