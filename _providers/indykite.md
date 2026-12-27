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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 0
  name: Indykite Agentic Access
  operation_count: 88
  slug: indykite-agentic-access
  summary_line: 88 operations · 56 acting
api_count: 2
apis:
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Application Agent Credential management
  name: Indykite Application Agent Credentials API
  phrasing_intents:
  - id: listApplicationAgentCredentials
    intent: List application agent credentials
    question: Which application agent credentials exist in my project?
  - id: createApplicationAgentCredential
    intent: Register application agent credentials
    question: How do I register a new credential for an application agent?
  - id: deleteApplicationAgentCredential
    intent: Delete an application agent credential
    question: How do I remove an application agent credential?
  - id: getApplicationAgentCredential
    intent: Get an application agent credential
    question: What are the details of one application agent credential?
  phrasing_ops: 4
  slug: indykite-application-agent-credentials-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Application Agent CRUD operations
  name: Indykite Application Agents API
  phrasing_intents:
  - id: listApplicationAgents
    intent: List application agents in a project
    question: Which application agents exist in my project?
  - id: createApplicationAgent
    intent: Create an application agent
    question: How do I create an agent for my application?
  - id: deleteApplicationAgent
    intent: Delete an application agent
    question: How do I delete an application agent?
  - id: getApplicationAgent
    intent: Read an application agent
    question: What API permissions does an application agent have?
  - id: updateApplicationAgent
    intent: Update an application agent
    question: How do I change the API permissions of an existing application agent?
  phrasing_ops: 5
  slug: indykite-application-agents-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Application and agent management
  name: Indykite Applications API
  phrasing_intents:
  - id: listApplications
    intent: List applications in a project
    question: Which applications exist in my project?
  - id: createApplication
    intent: Create an application
    question: How do I create a new application in a project?
  - id: deleteApplication
    intent: Delete an application
    question: How do I delete an application?
  - id: getApplication
    intent: Read an application
    question: What are the details of a specific application?
  - id: updateApplication
    intent: Update an application
    question: How do I rename an existing application?
  phrasing_ops: 5
  slug: indykite-applications-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: KBAC and ContX IQ Policies CRUD operations
  name: Indykite Authorization Policies API
  phrasing_intents:
  - id: listAuthorizationPolicies
    intent: List authorization policies
    question: Which authorization policies exist in my project?
  - id: createAuthorizationPolicy
    intent: Create an authorization policy
    question: How do I create a policy that enforces authorization rules for my application?
  - id: deleteAuthorizationPolicy
    intent: Delete an authorization policy
    question: How do I delete an authorization policy?
  - id: getAuthorizationPolicy
    intent: Read an authorization policy
    question: What does a specific authorization policy contain?
  - id: updateAuthorizationPolicy
    intent: Update an authorization policy
    question: How do I change the policy or status of an existing authorization policy?
  phrasing_ops: 5
  slug: indykite-authorization-policies-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Capture REST API represents the service interface for data capture.
  name: Indykite Capture API
  phrasing_intents:
  - id: createCaptureV1Node
    intent: Upsert nodes in the capture graph
    question: How do I create or update nodes in the capture graph?
  - id: createCaptureV1NodesDelete
    intent: Delete nodes from the capture graph
    question: How do I delete nodes from the capture graph?
  - id: createCaptureV1NodesPropertiesDelete
    intent: Delete node properties
    question: How do I delete properties from nodes?
  - id: createCaptureV1NodesPropertiesMetadataDelete
    intent: Delete node property metadata
    question: How do I delete metadata on node properties?
  - id: createCaptureV1Relationship
    intent: Upsert relationships
    question: How do I create or update relationships between nodes?
  - id: createCaptureV1RelationshipsDelete
    intent: Delete relationships
    question: How do I delete relationships between nodes?
  - id: createCaptureV1RelationshipsPropertiesDelete
    intent: Delete relationship properties
    question: How do I delete properties on relationships?
  phrasing_ops: 7
  slug: indykite-capture-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: ContX IQ API supports CRUD operations on IKG which cooperates with authorization engine.
  name: Indykite ContX IQ API
  phrasing_intents:
  - id: createContxIqV1Execute
    intent: Execute a ContX IQ query
    question: How do I run a ContX IQ query and get its results?
  phrasing_ops: 1
  slug: indykite-contx-iq-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: The Deprecated API from Indykite — 2 operation(s) for deprecated.
  name: Indykite Deprecated API
  phrasing_intents:
  - id: createAccessV1WhatAuthorized
    intent: Check what a subject is authorized to do
    question: What resources is a given subject allowed to act on?
  - id: createAccessV1WhoAuthorized
    intent: Find who is authorized to act on resources
    question: Which users are allowed to perform certain actions on a resource?
  phrasing_ops: 2
  slug: indykite-deprecated-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Entity Matching Pipeline configuration
  name: Indykite Entity Matching API
  phrasing_intents:
  - id: listEntityMatchingPipelines
    intent: List entity matching pipelines
    question: Which entity matching pipelines exist in my project?
  - id: createEntityMatchingPipeline
    intent: Create an entity matching pipeline
    question: How do I create a pipeline that matches entities above a similarity score?
  - id: deleteEntityMatchingPipeline
    intent: Delete an entity matching pipeline
    question: How do I delete an entity matching pipeline?
  - id: getEntityMatchingPipeline
    intent: Get an entity matching pipeline
    question: What similarity cutoff does a matching pipeline use?
  - id: updateEntityMatchingPipeline
    intent: Update an entity matching pipeline
    question: Can I raise the similarity cutoff on an existing matching pipeline?
  - id: getPipelinesPropertyMapping
    intent: Get suggested property mappings for a pipeline
    question: What property mappings does the system suggest for a matching pipeline?
  - id: createPipelinesRun
    intent: Run an entity matching pipeline
    question: How do I kick off an entity matching run?
  - id: getPipelinesByIdStatus
    intent: Check a matching pipeline's status
    question: Is my entity matching run still in progress?
  phrasing_ops: 8
  slug: indykite-entity-matching-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Event Sink configuration
  name: Indykite Event Sinks API
  phrasing_intents:
  - id: listEventSinks
    intent: List event sinks in a project
    question: Which event sinks are configured in my project?
  - id: createEventSink
    intent: Create an event sink
    question: How do I send change data capture events to a destination?
  - id: deleteEventSink
    intent: Delete an event sink
    question: How do I remove an event sink?
  - id: getEventSink
    intent: Read an event sink
    question: What routes and providers does an event sink have?
  - id: updateEventSink
    intent: Update an event sink
    question: How do I change the routes of an existing event sink?
  phrasing_ops: 5
  slug: indykite-event-sinks-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: External Data Resolver configuration
  name: Indykite External Data Resolver API
  phrasing_intents:
  - id: listExternalDataResolvers
    intent: List external data resolvers
    question: Which external data resolvers are configured in my project?
  - id: createExternalDataResolver
    intent: Create an external data resolver
    question: How do I call an external API from a resolver?
  - id: deleteExternalDataResolver
    intent: Delete an external data resolver
    question: How do I remove an external data resolver?
  - id: getExternalDataResolver
    intent: Read an external data resolver
    question: What URL and method does a given external data resolver use?
  - id: updateExternalDataResolver
    intent: Update an external data resolver
    question: How do I change the URL an external data resolver calls?
  phrasing_ops: 5
  slug: indykite-external-data-resolver-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Knowledge Query management
  name: Indykite Knowledge Queries API
  phrasing_intents:
  - id: listKnowledgeQueries
    intent: List knowledge queries in a project
    question: Which knowledge queries are defined in my project?
  - id: createKnowledgeQuery
    intent: Create a knowledge query
    question: How do I define a new knowledge query that filters data?
  - id: deleteKnowledgeQuery
    intent: Delete a knowledge query
    question: How do I remove a knowledge query?
  - id: getKnowledgeQuery
    intent: Read a knowledge query
    question: What does a particular knowledge query contain?
  - id: updateKnowledgeQuery
    intent: Update a knowledge query
    question: How do I change the query behind an existing knowledge query?
  phrasing_ops: 5
  slug: indykite-knowledge-queries-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: MCP Servers configuration
  name: Indykite MCP Servers API
  phrasing_intents:
  - id: listMCPServer
    intent: List MCP server configurations
    question: Which MCP servers are configured in my project?
  - id: createMCPServer
    intent: Create an MCP server configuration
    question: How do I register a new MCP server that introspects tokens?
  - id: deleteMCPServer
    intent: Delete an MCP server configuration
    question: How do I remove an MCP server configuration?
  - id: getMCPServer
    intent: Read an MCP server configuration
    question: How do I look up one MCP server by ID?
  - id: updateMCPServer
    intent: Update an MCP server configuration
    question: How do I disable an MCP server I no longer use?
  phrasing_ops: 5
  slug: indykite-mcp-servers-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Organization operations
  name: Indykite Organizations API
  phrasing_intents:
  - id: listOrganizationsCurrent
    intent: Read the current organization
    question: Which organization is my service account currently scoped to?
  phrasing_ops: 1
  slug: indykite-organizations-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Project CRUD operations
  name: Indykite Projects API
  phrasing_intents:
  - id: listProjects
    intent: List application spaces (projects)
    question: Which application spaces exist in my organization?
  - id: createProject
    intent: Create an application space
    question: How do I create a new application space in an organization?
  - id: deleteProject
    intent: Delete an application space
    question: How do I delete an application space?
  - id: getProject
    intent: Read an application space
    question: What are the details of one application space?
  - id: updateProject
    intent: Update an application space
    question: How do I rename or redescribe an application space?
  phrasing_ops: 5
  slug: indykite-projects-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Service Account Credential management
  name: Indykite Service Account Credentials API
  phrasing_intents:
  - id: listServiceAccountCredentials
    intent: List service account credentials
    question: Which service account credentials exist in my organization?
  - id: createServiceAccountCredential
    intent: Register service account credentials
    question: How do I register a new service account credential?
  - id: deleteServiceAccountCredential
    intent: Delete a service account credential
    question: How do I delete a service account credential?
  - id: getServiceAccountCredential
    intent: Read a service account credential
    question: How do I read one service account credential?
  phrasing_ops: 4
  slug: indykite-service-account-credentials-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Service Account CRUD operations
  name: Indykite Service Accounts API
  phrasing_intents:
  - id: listServiceAccounts
    intent: List service accounts in an organization
    question: Which service accounts exist in my organization?
  - id: createServiceAccount
    intent: Create a service account
    question: How do I create a service account with a role?
  - id: deleteServiceAccount
    intent: Delete a service account
    question: How do I delete a service account?
  - id: getServiceAccount
    intent: Get a service account
    question: What role and details does a service account have?
  - id: updateServiceAccount
    intent: Update a service account
    question: Can I change a service account's display name?
  phrasing_ops: 5
  slug: indykite-service-accounts-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Token introspection configuration
  name: Indykite Token Introspect API
  phrasing_intents:
  - id: listTokenIntrospects
    intent: List token introspection configurations
    question: Which token introspection configurations exist in my project?
  - id: createTokenIntrospect
    intent: Create a token introspection configuration
    question: How do I introspect JWT claims and map them to IKG nodes?
  - id: deleteTokenIntrospect
    intent: Delete a token introspection configuration
    question: How do I remove a token introspection configuration?
  - id: getTokenIntrospect
    intent: Read a token introspection configuration
    question: What claims mapping and matcher does a specific token introspect use?
  - id: updateTokenIntrospect
    intent: Update a token introspection configuration
    question: Can I change the claims mapping on an existing token introspect?
  phrasing_ops: 5
  slug: indykite-token-introspect-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Trust Score Profile management
  name: Indykite Trust Score API
  phrasing_intents:
  - id: listTrustScoreProfiles
    intent: List trust score profiles
    question: Which trust score profiles exist in my project?
  - id: createTrustScoreProfile
    intent: Create a trust score profile
    question: How do I create a trust score profile for a node classification?
  - id: deleteTrustScoreProfile
    intent: Delete a trust score profile
    question: How do I delete a trust score profile?
  - id: getTrustScoreProfile
    intent: Read a trust score profile
    question: What dimensions and schedule does a trust score profile have?
  - id: updateTrustScoreProfile
    intent: Update a trust score profile
    question: Can I change the recalculation schedule of an existing trust score profile?
  phrasing_ops: 5
  slug: indykite-trust-score-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Authorization API implemented according to AuthZEN specification.
  name: Indykite Auth ZEN API
  phrasing_intents:
  - id: createAccessV1Evaluation
    intent: Evaluate one authorization request
    question: Can I check whether a user is allowed to perform an action on a resource?
  - id: createAccessV1Evaluations
    intent: Evaluate many authorization requests at once
    question: Can I check several authorization requests in one call?
  - id: createAccessV1SearchAction
    intent: Find actions a subject is allowed to do
    question: Which actions can a user perform on a given resource?
  - id: createAccessV1SearchResource
    intent: Find resources a subject can act on
    question: Which resources can a user perform an action on?
  - id: createAccessV1SearchSubject
    intent: Find subjects allowed to act on a resource
    question: Who is allowed to perform an action on a resource?
  phrasing_ops: 5
  slug: indykite-auth-zen-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: DataSchema enables customers to define their own data models within the Identity Knowledge Graph (IKG)
  name: Indykite Data Schema API
  phrasing_intents:
  - id: listDataSchemaV1
    intent: Read the data schema for a project
    question: What does the data schema look like for my project?
  phrasing_ops: 1
  slug: indykite-data-schema-api
arazzos:
- description: Upsert nodes and a relationship into the Identity Knowledge Graph, then ask AuthZEN/KBAC whether a subject may act on a resource.
  name: Capture graph data then make an authorization decision
  slug: indykite-capture-and-authorize
- description: Create a project, an application and an application agent, then mint an AppAgent credential for data-plane calls.
  name: Provision an IndyKite project and AppAgent credential
  slug: indykite-provision-project-appagent
artifact_total: 58
asyncapis:
- description: ''
  name: Indykite Event Sinks Webhooks
  slug: indykite-event-sinks-webhooks
collections:
- collection_type: open
  name: Config REST Application Agent Credentials API
  slug: open-indykite-application-agent-credentials-api
- collection_type: open
  name: Config REST Application Agent Credentials Application Agents API
  slug: open-indykite-application-agents-api
- collection_type: open
  name: Config REST Application Agent Credentials Applications API
  slug: open-indykite-applications-api
- collection_type: open
  name: Config REST Application Agent Credentials Authorization Policies API
  slug: open-indykite-authorization-policies-api
- collection_type: open
  name: Config REST Application Agent Credentials AuthZEN API
  slug: open-indykite-authzen-api
- collection_type: open
  name: Config REST Application Agent Credentials Capture API
  slug: open-indykite-capture-api
- collection_type: open
  name: Config REST Application Agent Credentials ContX IQ API
  slug: open-indykite-contx-iq-api
- collection_type: open
  name: Config REST Application Agent Credentials DataSchema API
  slug: open-indykite-dataschema-api
- collection_type: open
  name: Config REST Application Agent Credentials Deprecated API
  slug: open-indykite-deprecated-api
- collection_type: open
  name: Config REST Application Agent Credentials Entity Matching API
  slug: open-indykite-entity-matching-api
- collection_type: open
  name: Config REST Application Agent Credentials EntityMatching API
  slug: open-indykite-entitymatching-api
- collection_type: open
  name: Config REST Application Agent Credentials Event Sinks API
  slug: open-indykite-event-sinks-api
- collection_type: open
  name: Config REST Application Agent Credentials External Data Resolver API
  slug: open-indykite-external-data-resolver-api
- collection_type: open
  name: Config REST Application Agent Credentials Knowledge Queries API
  slug: open-indykite-knowledge-queries-api
- collection_type: open
  name: Config REST Application Agent Credentials MCP Servers API
  slug: open-indykite-mcp-servers-api
- collection_type: open
  name: Config REST Application Agent Credentials Organizations API
  slug: open-indykite-organizations-api
- collection_type: open
  name: Config REST Application Agent Credentials Projects API
  slug: open-indykite-projects-api
- collection_type: open
  name: Config REST Application Agent Credentials Service Account Credentials API
  slug: open-indykite-service-account-credentials-api
- collection_type: open
  name: Config REST Application Agent Credentials Service Accounts API
  slug: open-indykite-service-accounts-api
- collection_type: open
  name: Config REST Application Agent Credentials Token Introspect API
  slug: open-indykite-token-introspect-api
- collection_type: open
  name: Config REST Application Agent Credentials Trust Score API
  slug: open-indykite-trust-score-api
common:
- group: other
  href: https://artifacts.apis.io/indykite/capabilities/indykite-capability-edges.yml
  title: Indykite Business Capability Map
  type: CapabilityMap
  url: capabilities/indykite-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://indykite.com
- group: other
  href: https://artifacts.apis.io/indykite/overlays/indykite-config-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/indykite-config-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/indykite/security/indykite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indykite-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/indykite/agentic-access/indykite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/indykite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/indykite/authentication/indykite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indykite-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.indykite.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.indykite.com/
- group: docs
  title: ''
  type: APIReference
  url: https://openapi.indykite.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.indykite.com/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://forum.indykite.com/
- group: company
  title: ''
  type: Blog
  url: https://www.indykite.ai/blog/all
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/indykite
- group: start
  title: ''
  type: SignUp
  url: https://us.hub.indykite.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.indykite.ai/subscription-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.indykite.ai/privacy
- group: start
  title: ''
  type: Sandbox
  url: https://us.hub.indykite.com/
- group: operate
  href: https://artifacts.apis.io/indykite/changelog/indykite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/indykite-changelog.yml
- group: build
  href: https://artifacts.apis.io/indykite/packages/indykite-packages.yml
  title: ''
  type: Packages
  url: packages/indykite-packages.yml
- group: build
  href: https://artifacts.apis.io/indykite/packages/indykite-packages.yml
  title: ''
  type: SDKs
  url: packages/indykite-packages.yml
- group: design
  href: https://artifacts.apis.io/indykite/conventions/indykite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/indykite-conventions.yml
- group: design
  href: https://artifacts.apis.io/indykite/errors/indykite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/indykite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/indykite/data-model/indykite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indykite-data-model.yml
- group: design
  href: https://artifacts.apis.io/indykite/conformance/indykite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indykite-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.indykite.com/
- group: auth
  href: https://artifacts.apis.io/indykite/security/indykite-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/indykite-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/indykite/security/indykite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/indykite-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.indykite.ai/responsible-disclosure-policy
- group: design
  href: https://artifacts.apis.io/indykite/lifecycle/indykite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/indykite-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/indykite/mcp/indykite-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/indykite-mcp.yml
- group: agent
  href: https://artifacts.apis.io/indykite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/indykite/llms/indykite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indykite-llms.txt
- group: design
  href: https://artifacts.apis.io/indykite/asyncapi/indykite-event-sinks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/indykite-event-sinks-webhooks.yml
- group: design
  href: https://artifacts.apis.io/indykite/arazzo/indykite-provision-project-appagent.yml
  title: Provision an IndyKite project and AppAgent credential
  type: Arazzo
  url: arazzo/indykite-provision-project-appagent.yml
- group: design
  href: https://artifacts.apis.io/indykite/arazzo/indykite-capture-and-authorize.yml
  title: Capture graph data then make an authorization decision
  type: Arazzo
  url: arazzo/indykite-capture-and-authorize.yml
- group: commercial
  href: https://artifacts.apis.io/indykite/terms/indykite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/indykite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/indykite/privacy/indykite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/indykite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/indykite/compliance/indykite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/indykite-compliance.yml
- group: other
  href: https://artifacts.apis.io/indykite/eligibility/indykite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/indykite-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/indykite/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/indykite/intent-agent
created: '2026-07-17'
description: IndyKite is the runtime control layer for agentic AI. Its enterprise platform applies trust, context, and runtime control across organizational data so autonomous AI agents can act securely, continuously injecting live signals — identity, provenance, freshness, sensitivity, and compliance status — into AI actions and access decisions at the moment they occur. The platform is built on an Identity Knowledge Graph (IKG) and delivers Knowledge-Based Access Control (KBAC), AuthZEN-based authorization, ContX IQ contextual queries, entity matching, and a hosted regional Model Context Protocol (MCP) server. IndyKite exposes a REST API (Capture, DataSchema, ContX IQ, AuthZEN, Entity Matching) and a Config API for managing organizations, projects, applications, app agents, service accounts, authorization policies, knowledge queries, event sinks, and MCP servers, plus a Go SDK and a Terraform provider. Added to the API Evangelist network via the speedinvest portfolio and enriched from
  the provider's public OpenAPI and documentation.
image: https://docs.indykite.com/img/indykite.svg
layout: provider
mcp_servers:
- description: Remote MCP server at eu.mcp.indykite.com over HTTP; 6 tools listed.
  name: Indykite MCP Server
  slug: indykite
modified: '2026-09-16'
name: Indykite
nav: Providers
network: true
overview: 'Indykite publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Application Agent Credentials API, Application Agents API, Applications API, and 17 more. Tagged areas include Company, Identity, Authorization, Access Control, and Knowledge Graph.


  The Indykite catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Indykite''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 34 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Indykite API Rules
  rule_count: 72
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 17
  slug: indykite-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 50.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.55
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 68.7
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/indykite/indykite-2026-07-25T222343.png
security:
- kind: authentication
  name: Indykite Authentication
  slug: indykite-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Indykite Domain Security
  slug: indykite-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Indykite Vulnerability Disclosure
  slug: indykite-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Indykite Trust Center
  slug: indykite-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, ISO 27001, HIPAA, GDPR, EU-U.S. Data Privacy Framework
skill_count: 7
skills:
- name: indykite-authzen-evaluation
  slug: indykite-authzen-evaluation
  url: https://artifacts.apis.io/indykite/skills/indykite-authzen-evaluation.md
- name: indykite-authzen-kbac-policies
  slug: indykite-authzen-kbac-policies
  url: https://artifacts.apis.io/indykite/skills/indykite-authzen-kbac-policies.md
- name: indykite-authzen-search-resource
  slug: indykite-authzen-search-resource
  url: https://artifacts.apis.io/indykite/skills/indykite-authzen-search-resource.md
- name: indykite-capture-upsert-nodes
  slug: indykite-capture-upsert-nodes
  url: https://artifacts.apis.io/indykite/skills/indykite-capture-upsert-nodes.md
- name: indykite-capture-upsert-relationships
  slug: indykite-capture-upsert-relationships
  url: https://artifacts.apis.io/indykite/skills/indykite-capture-upsert-relationships.md
- name: indykite-ciq-read
  slug: indykite-ciq-read
  url: https://artifacts.apis.io/indykite/skills/indykite-ciq-read.md
- name: indykite-mcp-server
  slug: indykite-mcp-server
  url: https://artifacts.apis.io/indykite/skills/indykite-mcp-server.md
slug: indykite
tags:
- Company
- Identity
- Authorization
- Access Control
- Knowledge Graph
- AI Agents
- MCP
- Security
- AuthZEN
website: https://indykite.com
---
