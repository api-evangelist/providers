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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: paginated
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: Oracle APEX Agentic Access
  operation_count: 59
  slug: oracle-apex-agentic-access
  summary_line: 59 operations · 27 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: RESTful API for Oracle APEX applications enabling data access and manipulation through REST endpoints.
  name: Oracle APEX REST Data Services API
  slug: oracle-apex-rest-data-services-api
- description: API for accessing SQL Workshop functionality programmatically.
  name: Oracle APEX SQL Workshop API
  slug: oracle-apex-sql-workshop-api
- description: API for managing APEX applications, pages, and components.
  name: Oracle APEX Application API
  slug: oracle-apex-application-api
- description: REST API framework integrated with APEX for creating RESTful services including modules, templates, handlers, privileges, roles, OAuth clients, and AutoREST-enabled objects.
  name: Oracle REST Data Services (ORDS) API
  slug: oracle-rest-data-services-ords-api
- description: REST APIs for provisioning and managing Oracle APEX instances in Oracle Cloud Infrastructure, including workspace and application lifecycle management.
  name: Oracle APEX Cloud REST API
  slug: oracle-apex-cloud-rest-api
- description: PL/SQL and REST APIs for exporting and importing APEX applications, workspaces, and components using APEX_EXPORT and related packages.
  name: Oracle APEX Export and Import API
  slug: oracle-apex-export-and-import-api
- description: PL/SQL APIs for managing approvals, human tasks, and workflows in APEX applications using the APEX_APPROVAL and workflow packages.
  name: Oracle APEX Approval and Workflow API
  slug: oracle-apex-approval-and-workflow-api
- description: The APEX_UTIL PL/SQL package provides utility functions for user management, authentication, session management, and other common APEX operations.
  name: Oracle APEX Utility API
  slug: oracle-apex-utility-api
- description: APIs for integrating generative AI capabilities into APEX applications, including chat, text generation, and vector embeddings introduced in APEX 24.2.
  name: Oracle APEX Generative AI API
  slug: oracle-apex-generative-ai-api
- description: REST API for Oracle Database management and monitoring operations through ORDS, including pluggable database management, data export, and performance monitoring.
  name: Oracle ORDS Database API
  slug: oracle-ords-database-api
- description: REST Administration API enabling APEX instance administrators to perform administrative functions over REST and HTTP protocols for machine-to-machine communication.
  name: Oracle APEX REST Administration API
  slug: oracle-apex-rest-administration-api
- baseURL: https://apex.oracle.com/pls/apex/
  baseurl_source: declared
  description: AutoREST object management. AutoREST enables automatic REST access to database tables and views.
  name: Oracle APEX AutoREST API
  phrasing_intents:
  - id: listAutoRestObjects
    intent: List AutoREST-enabled database objects
    question: Which tables and views in my schema have AutoREST enabled?
  - id: enableAutoRest
    intent: Enable AutoREST on a table or view
    question: How do I get REST endpoints for a table without writing modules and handlers?
  - id: getAutoRestObject
    intent: Get a REST-enabled object
    question: What are the configuration details of one AutoREST object?
  - id: updateAutoRestObject
    intent: Update or disable a REST-enabled object
    question: How do I turn off REST access for a table I no longer expose?
  - id: getAutoRestObjectMetadata
    intent: Get metadata of a REST-enabled object
    question: What columns and data types does a REST-enabled table have?
  - id: getAutoRestSummary
    intent: Count REST-enabled objects in the schema
    question: How many objects have AutoREST enabled in my schema?
  phrasing_ops: 6
  slug: oracle-apex-autorest-api
- baseURL: https://apex.oracle.com/pls/apex/
  baseurl_source: declared
  description: REST template handler management. A handler implements an HTTP method on a template with source code.
  name: Oracle APEX Handlers API
  phrasing_intents:
  - id: listHandlers
    intent: List REST template handlers
    question: Which REST handlers are defined in my schema?
  - id: createHandler
    intent: Create a REST handler on a template
    question: How do I add a new handler to an existing REST template?
  - id: getHandler
    intent: Get a REST template handler
    question: What source and method does a particular REST handler use?
  - id: updateHandler
    intent: Update a REST template handler
    question: How do I change the source code of an existing REST handler?
  - id: deleteHandler
    intent: Delete a REST template handler
    question: How do I remove a REST handler from a template?
  - id: getHandlerSource
    intent: Get a REST handler's source code
    question: What SQL or PL/SQL is a REST handler actually running?
  phrasing_ops: 6
  slug: oracle-apex-handlers-api
- baseURL: https://apex.oracle.com/pls/apex/
  baseurl_source: declared
  description: REST module management. A module is a container for one or more templates with an associated base path.
  name: Oracle APEX Modules API
  phrasing_intents:
  - id: listModules
    intent: List REST service modules
    question: Which REST modules are defined in my schema?
  - id: createModule
    intent: Create a REST module
    question: How do I define a new REST module with its own base path?
  - id: getModule
    intent: Get a REST module
    question: What base path and status does a given REST module have?
  - id: updateModule
    intent: Update a REST module
    question: Can I change the base path of an existing REST module?
  - id: getModuleSource
    intent: Get a REST module's PL/SQL source
    question: Where can I see the PL/SQL code behind a REST module?
  phrasing_ops: 5
  slug: oracle-apex-modules-api
- baseURL: https://apex.oracle.com/pls/apex/
  baseurl_source: declared
  description: ORDS OAuth client management. OAuth clients enable third-party applications to access protected resources.
  name: Oracle APEX OAuth Clients API
  phrasing_intents:
  - id: listOAuthClients
    intent: List OAuth clients
    question: Which OAuth clients are registered in my ORDS schema?
  - id: createOAuthClient
    intent: Create an OAuth client
    question: How do I register a third-party app to call my ORDS REST services with OAuth?
  - id: getOAuthClient
    intent: Get an OAuth client
    question: What privileges and redirect URI does a given OAuth client have?
  - id: updateOAuthClient
    intent: Update an OAuth client
    question: Can I change the redirect URI of an existing OAuth client?
  - id: deleteOAuthClient
    intent: Delete an OAuth client
    question: Does deleting an OAuth client revoke its tokens?
  - id: listOAuthClientPrivileges
    intent: List privileges assigned to an OAuth client
    question: Which privileges has a particular OAuth client been granted?
  - id: listOAuthClientRoles
    intent: List roles assigned to an OAuth client
    question: What roles does a specific OAuth client hold?
  - id: updateOAuthClientLogo
    intent: Upload an avatar image for an OAuth client
    question: Can I upload a logo so users recognize my OAuth client during approval?
  phrasing_ops: 8
  slug: oracle-apex-oauth-clients-api
- baseURL: https://apex.oracle.com/pls/apex/
  baseurl_source: declared
  description: ORDS schema overview and REST object summaries.
  name: Oracle APEX Overview API
  phrasing_intents:
  - id: getOverview
    intent: Get counts of REST objects in the schema
    question: How many REST modules, handlers and OAuth clients does my schema have?
  - id: getRecentObjects
    intent: List recently created or modified REST objects
    question: Which REST objects were created or changed most recently?
  phrasing_ops: 2
  slug: oracle-apex-overview-api
- baseURL: https://apex.oracle.com/pls/apex/
  baseurl_source: declared
  description: REST handler parameter management. Parameters define input bindings for handlers.
  name: Oracle APEX Parameters API
  phrasing_intents:
  - id: listParameters
    intent: List REST handler parameters
    question: Which parameters are bound to my REST handlers?
  - id: createParameter
    intent: Add a parameter binding to a REST handler
    question: How do I bind a request parameter to a bind variable in a REST handler?
  - id: getParameter
    intent: Get a REST handler parameter
    question: What source type and access method does one REST handler parameter use?
  - id: updateParameter
    intent: Update a REST handler parameter
    question: Can I change the source type of an existing REST handler parameter?
  - id: deleteParameter
    intent: Delete a REST handler parameter
    question: How do I remove a parameter binding from a REST handler?
  phrasing_ops: 5
  slug: oracle-apex-parameters-api
- baseURL: https://apex.oracle.com/pls/apex/
  baseurl_source: declared
  description: ORDS privilege management. Privileges control access to REST modules and URL patterns.
  name: Oracle APEX Privileges API
  phrasing_intents:
  - id: listPrivileges
    intent: List ORDS privileges
    question: Which ORDS privileges are defined in my schema?
  - id: createPrivilege
    intent: Create an ORDS privilege
    question: How do I create a new ORDS privilege that protects certain URL patterns?
  - id: getPrivilege
    intent: Get an ORDS privilege
    question: What roles and patterns does a particular ORDS privilege cover?
  - id: updatePrivilege
    intent: Update an ORDS privilege
    question: Can I change the label or description of an existing ORDS privilege?
  - id: deletePrivilege
    intent: Delete an ORDS privilege
    question: How do I remove an ORDS privilege I no longer need?
  - id: listPrivilegeRoles
    intent: List roles in a privilege
    question: Which roles are assigned to a given ORDS privilege?
  - id: listPrivilegeModules
    intent: List modules protected by a privilege
    question: Which REST modules does a particular ORDS privilege protect?
  - id: listPrivilegePatterns
    intent: List URL patterns protected by a privilege
    question: What URL patterns does a given ORDS privilege cover?
  phrasing_ops: 9
  slug: oracle-apex-privileges-api
- baseURL: https://apex.oracle.com/pls/apex/
  baseurl_source: declared
  description: ORDS configuration property management.
  name: Oracle APEX Properties API
  phrasing_intents:
  - id: listProperties
    intent: List all ORDS configuration properties
    question: What ORDS configuration properties are set on my instance?
  - id: getProperty
    intent: Get an ORDS instance property value
    question: What is the value of a specific ORDS property on the instance?
  - id: setProperty
    intent: Set an ORDS instance property value
    question: How do I change an ORDS configuration property on the instance?
  - id: unsetProperty
    intent: Unset an ORDS instance property
    question: How do I remove a custom ORDS property so it reverts to the default?
  - id: getSchemaProperty
    intent: Get an ORDS schema property value
    question: What is the value of an ORDS property scoped to one schema?
  - id: setSchemaProperty
    intent: Set an ORDS schema property value
    question: How do I set an ORDS property value for a single schema?
  - id: unsetSchemaProperty
    intent: Unset an ORDS schema property value
    question: How do I clear a schema-scoped ORDS property so it uses the default?
  phrasing_ops: 7
  slug: oracle-apex-properties-api
- baseURL: https://apex.oracle.com/pls/apex/
  baseurl_source: declared
  description: ORDS role management. Roles group privileges for assignment to users and OAuth clients.
  name: Oracle APEX Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles defined in the schema
    question: Which roles are defined in my ORDS schema?
  - id: createRole
    intent: Create an ORDS role
    question: How do I create a new role for my REST services?
  - id: getRole
    intent: Get an ORDS role
    question: What are the details of one ORDS role?
  - id: updateRole
    intent: Update an ORDS role
    question: How do I rename an existing ORDS role?
  - id: deleteRole
    intent: Delete an ORDS role
    question: How do I delete a role I no longer need?
  - id: listRolePrivileges
    intent: List privileges assigned to a role
    question: Which privileges are granted to a particular role?
  phrasing_ops: 6
  slug: oracle-apex-roles-api
- baseURL: https://apex.oracle.com/pls/apex/
  baseurl_source: declared
  description: REST module template management. A template defines a URI pattern within a module for routing requests.
  name: Oracle APEX Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List REST module templates
    question: Which REST module templates are defined in my schema?
  - id: createTemplate
    intent: Create a REST module template
    question: How do I define a URI pattern for a REST module?
  - id: getTemplate
    intent: Get a REST module template
    question: What URI pattern and priority does a template have?
  - id: updateTemplate
    intent: Update a REST module template
    question: How do I change a template's URI pattern or priority?
  - id: deleteTemplate
    intent: Delete a REST module template
    question: Does deleting a template also remove its handlers?
  phrasing_ops: 5
  slug: oracle-apex-templates-api
artifact_total: 81
collections:
- collection_type: postman
  name: Oracle REST Data Services (ORDS) REST AutoREST API
  slug: postman-oracle-apex-autorest-api
- collection_type: postman
  name: Oracle REST Data Services (ORDS) REST AutoREST Handlers API
  slug: postman-oracle-apex-handlers-api
- collection_type: postman
  name: Oracle REST Data Services (ORDS) REST AutoREST Modules API
  slug: postman-oracle-apex-modules-api
- collection_type: postman
  name: Oracle REST Data Services (ORDS) REST AutoREST OAuth Clients API
  slug: postman-oracle-apex-oauth-clients-api
- collection_type: postman
  name: Oracle REST Data Services (ORDS) REST AutoREST Overview API
  slug: postman-oracle-apex-overview-api
- collection_type: postman
  name: Oracle REST Data Services (ORDS) REST AutoREST Parameters API
  slug: postman-oracle-apex-parameters-api
- collection_type: postman
  name: Oracle REST Data Services (ORDS) REST AutoREST Privileges API
  slug: postman-oracle-apex-privileges-api
- collection_type: postman
  name: Oracle REST Data Services (ORDS) REST AutoREST Properties API
  slug: postman-oracle-apex-properties-api
- collection_type: postman
  name: Oracle REST Data Services (ORDS) REST AutoREST Roles API
  slug: postman-oracle-apex-roles-api
- collection_type: postman
  name: Oracle REST Data Services (ORDS) REST AutoREST Templates API
  slug: postman-oracle-apex-templates-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST AutoREST API
  slug: open-oracle-apex-autorest-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST AutoREST Handlers API
  slug: open-oracle-apex-handlers-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST AutoREST Modules API
  slug: open-oracle-apex-modules-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST AutoREST OAuth Clients API
  slug: open-oracle-apex-oauth-clients-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST AutoREST Overview API
  slug: open-oracle-apex-overview-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST AutoREST Parameters API
  slug: open-oracle-apex-parameters-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST AutoREST Privileges API
  slug: open-oracle-apex-privileges-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST AutoREST Properties API
  slug: open-oracle-apex-properties-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST AutoREST Roles API
  slug: open-oracle-apex-roles-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST AutoREST Templates API
  slug: open-oracle-apex-templates-api
- collection_type: open
  name: Oracle REST Data Services (ORDS) REST API
  slug: open-ords-rest-api
common:
- group: other
  href: https://artifacts.apis.io/oracle-apex/capabilities/oracle-apex-capability-edges.yml
  title: Oracle APEX Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-apex-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-apex/plans/oracle-apex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-apex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-apex/rate-limits/oracle-apex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-apex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-apex/finops/oracle-apex-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-apex-finops.yml
- group: company
  title: ''
  type: Website
  url: https://oracle.com
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-apex/overview
- group: agent
  href: https://artifacts.apis.io/oracle-apex/agentic-access/oracle-apex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-apex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-apex/security/oracle-apex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-apex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-apex/authentication/oracle-apex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-apex-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oracle-apex/scopes/oracle-apex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oracle-apex-scopes.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/database/oracle/apex/
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/apex/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle/apex
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/OracleAPEX
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/application-development/apex/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://apex.oracle.com/en/learn/getting-started/
- group: learn
  title: ''
  type: Tutorials
  url: https://apex.oracle.com/en/learn/tutorials/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://apex.oracle.com/en/learn/documentation/release-notes/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oracle.com/en/database/oracle/apex/24.2/api-references.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/privacy-policy/
- group: operate
  title: ''
  type: FAQ
  url: https://www.oracle.com/tools/technologies/faq-rest-data-services.html
- group: operate
  title: ''
  type: Support
  url: https://apex.oracle.com/community
- group: start
  title: ''
  type: Signup
  url: https://docs.oracle.com/en/cloud/paas/apex/gsadd/sign-up-for-apex-service.html
- group: commercial
  href: https://artifacts.apis.io/oracle-apex/terms/oracle-apex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-apex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-apex/privacy/oracle-apex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oracle-apex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oracle-apex/eligibility/oracle-apex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-apex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-apex/ai-preferences/oracle-apex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-apex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-apex/data-license/oracle-apex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-apex-data-license.yml
created: '2024-01-01'
description: Oracle Application Express (APEX) is a low-code development platform that enables you to build scalable, secure enterprise apps with world-class features.
features:
- description: Visual drag-and-drop application builder for creating enterprise web applications without extensive coding.
  name: Low-Code Application Development
- description: Built-in ORDS integration for exposing database objects and custom logic as REST APIs.
  name: RESTful Web Services
- description: Native AI capabilities including chat, text generation, and vector embeddings for intelligent applications.
  name: Generative AI Integration
- description: Built-in workflow engine with human task management and approval chains for business process automation.
  name: Workflow and Approvals
- description: Build installable progressive web applications with offline capabilities and native-like user experience.
  name: Progressive Web Apps
- description: Seamless deployment and management on Oracle Cloud Infrastructure with automated provisioning.
  name: Oracle Cloud Integration
finops:
- has_sources: true
  method: derived
  name: Oracle APEX Finops
  primary_unit: function invocation
  service_category: ''
  slug: oracle-apex-finops
  template: false
image: /assets/icons/oracle-apex.png
integrations:
- description: Native integration with Oracle Database for data access, PL/SQL execution, and database object management.
  name: Oracle Database
- description: Deploy APEX applications on OCI with autonomous database and cloud-native infrastructure services.
  name: Oracle Cloud Infrastructure
- description: ORDS provides the REST API layer for APEX applications and database services.
  name: Oracle REST Data Services
- description: Single sign-on and identity management integration for enterprise authentication.
  name: Oracle Identity Cloud
- description: LDAP-based authentication and user synchronization with Active Directory environments.
  name: Microsoft Active Directory
json_schemas:
- name: Oracle APEX Application
  property_count: 27
  slug: oracle-apex-application
- name: AutoRestEnable
  property_count: 4
  slug: oracle-apex-autorestenable
- name: HandlerCreate
  property_count: 8
  slug: oracle-apex-handlercreate
- name: ItemsCollection
  property_count: 6
  slug: oracle-apex-itemscollection
- name: LinkRelation
  property_count: 2
  slug: oracle-apex-linkrelation
- name: ModuleCreate
  property_count: 7
  slug: oracle-apex-modulecreate
- name: OAuthClientCreate
  property_count: 8
  slug: oracle-apex-oauthclientcreate
- name: ParameterCreate
  property_count: 6
  slug: oracle-apex-parametercreate
- name: PrivilegeCreate
  property_count: 8
  slug: oracle-apex-privilegecreate
- name: ResourceItem
  property_count: 1
  slug: oracle-apex-resourceitem
- name: RoleCreate
  property_count: 2
  slug: oracle-apex-rolecreate
- name: TemplateCreate
  property_count: 7
  slug: oracle-apex-templatecreate
- name: TemplateUpdate
  property_count: 5
  slug: oracle-apex-templateupdate
json_structures:
- name: Oracle APEX Structure
  property_count: 0
  slug: oracle-apex-structure
jsonld:
- class_count: 5
  name: Oracle Apex Context
  property_count: 21
  slug: oracle-apex-context
layout: provider
modified: '2026-09-16'
name: Oracle APEX
nav: Providers
network: true
overview: 'Oracle APEX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including AutoREST API, Handlers API, Modules API, and 18 more. Tagged areas include APEX, Cloud, Database, Development Platform, and Enterprise.


  The Oracle APEX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oracle APEX''s developer surface includes authentication, documentation, engineering blog, YouTube channel, pricing, getting-started guide, release notes, and 22 more developer resources.'
plans:
- name: Oracle APEX Plans Pricing
  plan_count: 7
  slug: oracle-apex-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Oracle APEX Rate Limits
  slug: oracle-apex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Oracle APEX — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: oracle-apex-jsonschema-spectral-rules
scopes:
- name: Oracle APEX Scopes
  scope_count: 0
  slug: oracle-apex-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 17.9
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.43
  coverage:
    artifact_dirs: 31
    catalog_earned: 64.3
    catalog_earned_first_party: 12.0
    catalog_gap: 50.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 9.8
    contract_quality: 63.9
    developer_ergonomics: 33.7
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oracle-apex/oracle-apex-2026-06-20T191118.png
security:
- kind: authentication
  name: Oracle APEX Authentication
  slug: oracle-apex-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Oracle APEX Domain Security
  slug: oracle-apex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oracle-apex
tags:
- APEX
- Cloud
- Database
- Development Platform
- Enterprise
- Generative AI
- Low-Code
- Oracle
- ORDS
- PL/SQL
- REST API
- Web Applications
- Workflows
use_cases:
- description: Rapidly build and deploy internal enterprise applications for HR, finance, and operations.
  name: Enterprise Application Development
- description: Expose Oracle Database tables and views as RESTful services using ORDS AutoREST.
  name: Database REST API Creation
- description: Automate business approval processes and multi-step workflows with the APEX workflow engine.
  name: Workflow Automation
- description: Build self-service data entry and management portals for business users with built-in validation.
  name: Data Management Portals
- description: Integrate generative AI features into business applications for intelligent data processing and insights.
  name: AI-Enhanced Applications
website: https://oracle.com
---
