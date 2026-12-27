---
access_model:
  confidence: high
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
  - scopes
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
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 2
  name: Componecat Agentic Access
  operation_count: 113
  slug: componecat-ai-agentic-access
  summary_line: 113 operations · 66 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Built-in MCP server that lets AI agents query and reason over the Componecat catalog, sharing the REST API's authorization model.
  name: Componecat MCP Server
  slug: componecat-mcp-server
- description: GraphQL API at /api/graphql that the Componecat web app runs on, carrying reads the other surfaces lack such as traverseGraph (subgraph traversal) and path finding. Anonymous introspection returns 401
  name: Componecat GraphQL API
  slug: componecat-graphql-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Activity Log API from Componecat — 2 operation(s) for activity log.
  name: Componecat Activity Log API
  slug: componecat-ai-activity-log-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The AI Models API from Componecat — 4 operation(s) for ai models.
  name: Componecat AI Models API
  slug: componecat-ai-ai-models-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Audit Log API from Componecat — 1 operation(s) for audit log.
  name: Componecat Audit Log API
  slug: componecat-ai-audit-log-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Catalog API from Componecat — 5 operation(s) for catalog.
  name: Componecat Catalog API
  slug: componecat-ai-catalog-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Credentials API from Componecat — 6 operation(s) for credentials.
  name: Componecat Credentials API
  slug: componecat-ai-credentials-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Documentation Links API from Componecat — 2 operation(s) for documentation links.
  name: Componecat Documentation Links API
  slug: componecat-ai-documentation-links-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Documentation Sections API from Componecat — 2 operation(s) for documentation sections.
  name: Componecat Documentation Sections API
  slug: componecat-ai-documentation-sections-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Entity Field Definitions API from Componecat — 2 operation(s) for entity field definitions.
  name: Componecat Entity Field Definitions API
  slug: componecat-ai-entity-field-definitions-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Entity Kind Definitions API from Componecat — 2 operation(s) for entity kind definitions.
  name: Componecat Entity Kind Definitions API
  slug: componecat-ai-entity-kind-definitions-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Global Search API from Componecat — 1 operation(s) for global search.
  name: Componecat Global Search API
  slug: componecat-ai-global-search-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Interface Specs API from Componecat — 2 operation(s) for interface specs.
  name: Componecat Interface Specs API
  slug: componecat-ai-interface-specs-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Interfaces API from Componecat — 2 operation(s) for interfaces.
  name: Componecat Interfaces API
  slug: componecat-ai-interfaces-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Kind Field Assignments API from Componecat — 2 operation(s) for kind field assignments.
  name: Componecat Kind Field Assignments API
  slug: componecat-ai-kind-field-assignments-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Kind Relationship Assignments API from Componecat — 2 operation(s) for kind relationship assignments.
  name: Componecat Kind Relationship Assignments API
  slug: componecat-ai-kind-relationship-assignments-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Licensing API from Componecat — 3 operation(s) for licensing.
  name: Componecat Licensing API
  slug: componecat-ai-licensing-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Organization Users API from Componecat — 6 operation(s) for organization users.
  name: Componecat Organization Users API
  slug: componecat-ai-organization-users-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Organizations API from Componecat — 3 operation(s) for organizations.
  name: Componecat Organizations API
  slug: componecat-ai-organizations-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Outgoing Webhooks API from Componecat — 4 operation(s) for outgoing webhooks.
  name: Componecat Outgoing Webhooks API
  slug: componecat-ai-outgoing-webhooks-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Relationship Kind Definitions API from Componecat — 3 operation(s) for relationship kind definitions.
  name: Componecat Relationship Kind Definitions API
  slug: componecat-ai-relationship-kind-definitions-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Relationships API from Componecat — 5 operation(s) for relationships.
  name: Componecat Relationships API
  slug: componecat-ai-relationships-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Scorecards API from Componecat — 4 operation(s) for scorecards.
  name: Componecat Scorecards API
  slug: componecat-ai-scorecards-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Service Accounts API from Componecat — 2 operation(s) for service accounts.
  name: Componecat Service Accounts API
  slug: componecat-ai-service-accounts-api
- baseURL: https://app.componecat.ai/
  baseurl_source: declared
  description: The Teams API from Componecat — 4 operation(s) for teams.
  name: Componecat Teams API
  slug: componecat-ai-teams-api
artifact_total: 103
common:
- group: other
  href: https://artifacts.apis.io/componecat-ai/capabilities/componecat-ai-capability-edges.yml
  title: Componecat Business Capability Map
  type: CapabilityMap
  url: capabilities/componecat-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/componecat-ai/agentic-access/componecat-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/componecat-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/componecat-ai/plans/componecat-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/componecat-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/componecat-ai/rules/componecat-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/componecat-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/componecat-ai/json-ld/componecat-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/componecat-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/componecat-ai/vocabulary/componecat-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/componecat-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/componecat-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/componecat-ai/data-model/componecat-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/componecat-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/componecat-ai/changelog/componecat-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/componecat-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/componecat-ai/conventions/componecat-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/componecat-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/componecat-ai/scopes/componecat-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/componecat-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/componecat-ai/lifecycle/componecat-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/componecat-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/componecat-ai/lifecycle/componecat-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/componecat-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/componecat-ai/errors/componecat-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/componecat-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/componecat-ai/errors/componecat-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/componecat-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/componecat-ai/conformance/componecat-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/componecat-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/componecat-ai/overlays/componecat-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/componecat-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/componecat-ai/llms/componecat-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/componecat-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/componecat-ai/mcp/componecat-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/componecat-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/componecat-ai/mcp/componecat-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/componecat-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/componecat-ai/well-known/componecat-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/componecat-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/componecat-ai/hosts/componecat-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/componecat-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/componecat-ai/integrations/componecat-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/componecat-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/componecat-ai/vendors/componecat-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/componecat-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/componecat-ai/authentication/componecat-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/componecat-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/componecat-ai/security/componecat-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/componecat-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.componecat.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.componecat.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.componecat.ai/app/reference/apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.componecat.ai/app/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.componecat.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.componecat.ai/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.componecat.ai/pricing/
- group: commercial
  title: ''
  type: PlansAndLimits
  url: https://docs.componecat.ai/app/reference/plans-and-limits/
- group: design
  title: ''
  type: Webhooks
  url: https://docs.componecat.ai/app/reference/outgoing-webhooks/
- group: start
  title: ''
  type: SignUp
  url: https://app.componecat.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.componecat.ai/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/componecat
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shaftware.com/legal/componecat/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shaftware.com/legal/componecat/privacy.html
- group: operate
  title: ''
  type: Support
  url: mailto:contact@shaftware.com
- group: commercial
  href: https://artifacts.apis.io/componecat-ai/terms/componecat-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/componecat-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/componecat-ai/privacy/componecat-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/componecat-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/componecat-ai/eligibility/componecat-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/componecat-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/componecat-ai/data-license/componecat-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/componecat-ai-data-license.yml
created: '2026-11-04'
description: Componecat is a software catalog and MCP context service for AI agents, built by Shaftware. It catalogs an organization's systems, services and libraries with their owning teams, dependencies, API endpoint definitions and documentation, kept current from Git repositories. AI coding agents query the catalog over a built-in MCP server (https://app.componecat.ai/api/mcp), and scripts and CI/CD pipelines use a REST API at /api/rest/v1 authenticated with personal access tokens.
image: https://www.componecat.ai/sdk/icon-600x600.png
json_schemas:
- name: AddOrganizationUserRequest
  property_count: 2
  slug: componecat-ai-add-organization-user-request
- name: AddPendingOrganizationUserRequest
  property_count: 2
  slug: componecat-ai-add-pending-organization-user-request
- name: AddTeamMembersRequest
  property_count: 2
  slug: componecat-ai-add-team-members-request
- name: AddTeamMembersResponse
  property_count: 1
  slug: componecat-ai-add-team-members-response
- name: AIModelEntryResource
  property_count: 11
  slug: componecat-ai-aimodel-entry-resource
- name: AIModelResource
  property_count: 10
  slug: componecat-ai-aimodel-resource
- name: BulkUpsertRelationshipsRequest
  property_count: 2
  slug: componecat-ai-bulk-upsert-relationships-request
- name: CreateAIModelRequest
  property_count: 7
  slug: componecat-ai-create-aimodel-request
- name: CreateCatalogActivityLogEntryRequest
  property_count: 2
  slug: componecat-ai-create-catalog-activity-log-entry-request
- name: CreateCatalogDocumentationLinkRequest
  property_count: 4
  slug: componecat-ai-create-catalog-documentation-link-request
- name: CreateCatalogDocumentationSectionRequest
  property_count: 5
  slug: componecat-ai-create-catalog-documentation-section-request
- name: CreateCatalogEntityRequest
  property_count: 10
  slug: componecat-ai-create-catalog-entity-request
- name: CreateCatalogInterfaceRequest
  property_count: 27
  slug: componecat-ai-create-catalog-interface-request
- name: CreateEntityFieldDefinitionRequest
  property_count: 8
  slug: componecat-ai-create-entity-field-definition-request
- name: CreateEntityKindDefinitionRequest
  property_count: 11
  slug: componecat-ai-create-entity-kind-definition-request
- name: CreateFederationRequest
  property_count: 8
  slug: componecat-ai-create-federation-request
- name: CreateKindFieldAssignmentRequest
  property_count: 5
  slug: componecat-ai-create-kind-field-assignment-request
- name: CreateKindRelationshipAssignmentRequest
  property_count: 5
  slug: componecat-ai-create-kind-relationship-assignment-request
- name: CreateOrganizationRequest
  property_count: 3
  slug: componecat-ai-create-organization-request
- name: CreateRelationshipKindDefinitionRequest
  property_count: 13
  slug: componecat-ai-create-relationship-kind-definition-request
- name: CreateRelationshipRequest
  property_count: 4
  slug: componecat-ai-create-relationship-request
- name: CreateServiceAccountRequest
  property_count: 2
  slug: componecat-ai-create-service-account-request
- name: CreateTeamRequest
  property_count: 3
  slug: componecat-ai-create-team-request
- name: CreateUserRequest
  property_count: 4
  slug: componecat-ai-create-user-request
- name: CreatedServiceAccountResource
  property_count: 3
  slug: componecat-ai-created-service-account-resource
- name: CredentialResource
  property_count: 11
  slug: componecat-ai-credential-resource
- name: GlobalSearchResponseResource
  property_count: 2
  slug: componecat-ai-global-search-response-resource
- name: JsonElement
  property_count: 0
  slug: componecat-ai-json-element
- name: LicenseHistoryResource
  property_count: 5
  slug: componecat-ai-license-history-resource
- name: LicenseResource
  property_count: 8
  slug: componecat-ai-license-resource
- name: OrganizationResource
  property_count: 6
  slug: componecat-ai-organization-resource
- name: OrganizationUserResource
  property_count: 9
  slug: componecat-ai-organization-user-resource
- name: OutgoingWebhookResource
  property_count: 13
  slug: componecat-ai-outgoing-webhook-resource
- name: OverageResource
  property_count: 4
  slug: componecat-ai-overage-resource
- name: RestApiListResponseOfCatalogActivityLogEntryDetail
  property_count: 2
  slug: componecat-ai-rest-api-list-response-of-catalog-activity-log-entry-detail
- name: RestApiListResponseOfCatalogDocumentationSectionListItem
  property_count: 2
  slug: componecat-ai-rest-api-list-response-of-catalog-documentation-section-list-item
- name: RestApiListResponseOfEntityFieldDefinitionListItem
  property_count: 2
  slug: componecat-ai-rest-api-list-response-of-entity-field-definition-list-item
- name: RestApiListResponseOfEntityKindDefinitionListItem
  property_count: 2
  slug: componecat-ai-rest-api-list-response-of-entity-kind-definition-list-item
- name: RestApiListResponseOfKindRelationshipAssignmentItem
  property_count: 2
  slug: componecat-ai-rest-api-list-response-of-kind-relationship-assignment-item
- name: RestApiListResponseOfRelationshipKindDefinitionItem
  property_count: 2
  slug: componecat-ai-rest-api-list-response-of-relationship-kind-definition-item
- name: RestApiListResponseOfRelationshipKindTemplateItem
  property_count: 2
  slug: componecat-ai-rest-api-list-response-of-relationship-kind-template-item
- name: RestApiListResponseOfScorecardListItem
  property_count: 2
  slug: componecat-ai-rest-api-list-response-of-scorecard-list-item
- name: RestApiListResponseOfTeamListItem
  property_count: 2
  slug: componecat-ai-rest-api-list-response-of-team-list-item
- name: RestApiResponseOfCatalogActivityLogEntryDetail
  property_count: 1
  slug: componecat-ai-rest-api-response-of-catalog-activity-log-entry-detail
- name: RestApiResponseOfCatalogDocumentationLinkDetail
  property_count: 1
  slug: componecat-ai-rest-api-response-of-catalog-documentation-link-detail
- name: RestApiResponseOfCatalogDocumentationSectionDetail
  property_count: 1
  slug: componecat-ai-rest-api-response-of-catalog-documentation-section-detail
- name: RestApiResponseOfCatalogRelationshipItem_2
  property_count: 1
  slug: componecat-ai-rest-api-response-of-catalog-relationship-item-2
- name: RestApiResponseOfCatalogRelationshipItem
  property_count: 1
  slug: componecat-ai-rest-api-response-of-catalog-relationship-item
- name: RestApiResponseOfEntityFieldDefinitionDetail
  property_count: 1
  slug: componecat-ai-rest-api-response-of-entity-field-definition-detail
- name: RestApiResponseOfEntityKindDefinitionDetail
  property_count: 1
  slug: componecat-ai-rest-api-response-of-entity-kind-definition-detail
- name: RestApiResponseOfEntityScorecardResultItem
  property_count: 1
  slug: componecat-ai-rest-api-response-of-entity-scorecard-result-item
- name: RestApiResponseOfInterfaceSpecDetail
  property_count: 1
  slug: componecat-ai-rest-api-response-of-interface-spec-detail
- name: RestApiResponseOfKindRelationshipAssignmentItem
  property_count: 1
  slug: componecat-ai-rest-api-response-of-kind-relationship-assignment-item
- name: RestApiResponseOfListOfCatalogDocumentationLinkListItem
  property_count: 1
  slug: componecat-ai-rest-api-response-of-list-of-catalog-documentation-link-list-item
- name: RestApiResponseOfRelationshipCountResult
  property_count: 1
  slug: componecat-ai-rest-api-response-of-relationship-count-result
- name: RestApiResponseOfRelationshipKindDefinitionItem
  property_count: 1
  slug: componecat-ai-rest-api-response-of-relationship-kind-definition-item
- name: RestApiResponseOfScorecardDetail
  property_count: 1
  slug: componecat-ai-rest-api-response-of-scorecard-detail
- name: RestApiResponseOfScorecardReportItem
  property_count: 1
  slug: componecat-ai-rest-api-response-of-scorecard-report-item
- name: RestApiResponseOfTransitiveRelationshipItem
  property_count: 1
  slug: componecat-ai-rest-api-response-of-transitive-relationship-item
- name: ServiceAccountResource
  property_count: 4
  slug: componecat-ai-service-account-resource
- name: TestAIModelConnectionRequest
  property_count: 5
  slug: componecat-ai-test-aimodel-connection-request
- name: TestAIModelConnectionResult
  property_count: 3
  slug: componecat-ai-test-aimodel-connection-result
- name: UpdateAIModelRequest
  property_count: 8
  slug: componecat-ai-update-aimodel-request
- name: UpdateOrganizationUserRoleRequest
  property_count: 1
  slug: componecat-ai-update-organization-user-role-request
- name: UpdateServiceAccountRequest
  property_count: 2
  slug: componecat-ai-update-service-account-request
- name: UpdatedServiceAccountResource
  property_count: 3
  slug: componecat-ai-updated-service-account-resource
jsonld:
- class_count: 120
  name: Componecat Ai Context
  property_count: 219
  slug: componecat-ai-context
layout: provider
mcp_servers:
- description: Official remote MCP server (Streamable HTTP) built into Componecat, the main way for AI agents to query and edit the software catalog. On a self-hosted install the endpoint is <your host>/api/mcp.
  name: Componecat MCP Server
  slug: componecat-mcp-server
modified: '2026-11-04'
name: Componecat
nav: Providers
network: true
overview: 'Componecat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Activity Log API, AI Models API, Audit Log API, and 22 more. Tagged areas include Company, Software Catalog, MCP, AI Agents, and Developer Portal.


  The Componecat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Componecat''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Componecat Plans Pricing
  plan_count: 4
  slug: componecat-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Componecat Rate Limits
  slug: componecat-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Componecat API Rules
  rule_count: 53
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 6
  slug: componecat-ai-rules
scopes:
- name: Componecat Scopes
  scope_count: 4
  slug: componecat-ai-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.96
  coverage:
    artifact_dirs: 36
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 64.6
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Componecat Authentication
  slug: componecat-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Componecat Domain Security
  slug: componecat-ai-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: document-entity
  slug: componecat-ai-document-entity
  url: https://artifacts.apis.io/componecat-ai/skills/componecat-ai-document-entity.md
- name: find-catalog-entity
  slug: componecat-ai-find-catalog-entity
  url: https://artifacts.apis.io/componecat-ai/skills/componecat-ai-find-catalog-entity.md
- name: map-dependencies
  slug: componecat-ai-map-dependencies
  url: https://artifacts.apis.io/componecat-ai/skills/componecat-ai-map-dependencies.md
slug: componecat-ai
tags:
- Company
- Software Catalog
- MCP
- AI Agents
- Developer Portal
- Service Ownership
- Dependencies
- Documentation
website: https://www.componecat.ai/
---
