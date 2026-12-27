---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: '{scheme}://{host}/lakekeeper/v1'
  baseurl_source: declared
  description: Lakekeeper's data-plane API served under /lakekeeper/v1, cataloging non-Iceberg table formats — Lance, Delta, CSV, Parquet — alongside Iceberg tables in the same Warehouse and Namespace, with the same
  name: Lakekeeper Generic Table (Data) API
  phrasing_intents:
  - id: rename_generic_table
    intent: Rename a generic table
    question: How do I rename a non-Iceberg table in Lakekeeper?
  - id: list_generic_tables
    intent: List generic tables in a namespace
    question: Which non-Iceberg tables exist in a namespace?
  - id: create_generic_table
    intent: Create a generic table
    question: How do I create a non-Iceberg table from a schema?
  - id: load_generic_table
    intent: Load a generic table
    question: What format and schema does a generic table have?
  - id: drop_generic_table
    intent: Drop a generic table
    question: How do I delete a non-Iceberg table?
  - id: load_generic_table_credentials
    intent: Get credentials for a generic table
    question: How do I download credentials for a non-Iceberg table?
  phrasing_ops: 6
  slug: lakekeeper-generic-table-data-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: The authorization API from Lakekeeper — 1 operation(s) for authorization.
  name: Lakekeeper Authorization API
  phrasing_intents:
  - id: batch_check_actions
    intent: Check permissions for many catalog actions at once
    question: How do I check whether a user or role can perform several catalog actions in one request?
  phrasing_ops: 1
  slug: lakekeeper-authorization-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: The Catalog API API from Lakekeeper — 16 operation(s) for catalog api.
  name: Lakekeeper Catalog API
  phrasing_intents:
  - id: listNamespaces
    intent: List namespaces in a catalog
    question: Which namespace names exist under a given parent namespace?
  - id: createNamespace
    intent: Create a namespace
    question: How do I create a new namespace in the Iceberg catalog?
  - id: loadNamespaceMetadata
    intent: Get a namespace's metadata
    question: Which properties are stored for a namespace?
  - id: namespaceExists
    intent: Check whether a namespace exists
    question: Does a namespace exist in the catalog?
  - id: dropNamespace
    intent: Drop a namespace
    question: How do I delete a namespace along with all its contents?
  - id: updateProperties
    intent: Set or remove namespace properties
    question: Can I set a property on a namespace?
  - id: listTables
    intent: List tables in a namespace
    question: Which tables are in a given namespace?
  - id: createTable
    intent: Create a table in a namespace
    question: How do I create a table in a namespace?
  phrasing_ops: 28
  slug: lakekeeper-catalog-api-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: The Configuration API API from Lakekeeper — 1 operation(s) for configuration api.
  name: Lakekeeper Configuration API
  phrasing_intents:
  - id: getConfig
    intent: Get the REST catalog configuration
    question: What default and override properties does the Iceberg REST catalog server publish?
  phrasing_ops: 1
  slug: lakekeeper-configuration-api-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: The OAuth2 API API from Lakekeeper — 1 operation(s) for oauth2 api.
  name: Lakekeeper OAuth2 API
  phrasing_intents:
  - id: getToken
    intent: Exchange a subject token for a new token
    question: How do I get a new access token by exchanging a subject token?
  phrasing_ops: 1
  slug: lakekeeper-oauth2-api-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Cedar Authorization Management. Only available if Cedar authorization is enabled.
  name: Lakekeeper Permissions Cedar API
  phrasing_intents:
  - id: list_cedar_entity_sources
    intent: List Cedar entity sources
    question: Which Cedar entity sources are active in Lakekeeper?
  - id: list_cedar_policies
    intent: List active Cedar policies
    question: Which Cedar policies are currently active?
  - id: list_cedar_policy_sources
    intent: List Cedar policy sources
    question: Which sources supply Cedar policies?
  - id: resolve_cedar_entities
    intent: Resolve Cedar entities for a resource
    question: What Cedar entities apply to a given resource?
  - id: get_cedar_schema
    intent: Get the active Cedar schema
    question: What Cedar schema is currently active?
  phrasing_ops: 5
  slug: lakekeeper-permissions-cedar-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Authorization and permissions management using OpenFGA
  name: Lakekeeper Permissions Openfga API
  phrasing_intents:
  - id: check
    intent: Check whether a principal can perform an action
    question: Can a given user or role perform an action on an object?
  - id: get_namespace_by_id
    intent: Get a namespace's authorization properties
    question: What authorization properties does a namespace have?
  - id: get_namespace_access_by_id
    intent: Get my access to a namespace (deprecated)
    question: What access do I have to a namespace through the deprecated endpoint?
  - id: get_namespace_assignments_by_id
    intent: List users and roles assigned to a namespace
    question: Which users and roles have been assigned to a namespace?
  - id: update_namespace_assignments_by_id
    intent: Assign users and roles to a namespace
    question: How do I grant a user or role access to a namespace?
  - id: get_authorizer_namespace_actions
    intent: Get allowed Authorizer actions on a namespace
    question: Which OpenFGA relations allow a user on a namespace?
  - id: set_namespace_managed_access
    intent: Set a namespace's managed access property
    question: How do I mark a namespace as managed access?
  - id: get_project_access
    intent: Get my access to the default project (deprecated)
    question: What access do I have to the default project through the deprecated endpoint?
  phrasing_ops: 39
  slug: lakekeeper-permissions-openfga-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Manage Projects
  name: Lakekeeper Project API
  phrasing_intents:
  - id: get_endpoint_statistics
    intent: Get API call statistics for a warehouse
    question: How many requests did my project make to the Lakekeeper API this hour?
  - id: get_project
    intent: Get the current user's default project
    question: What is my default Lakekeeper project?
  - id: create_project
    intent: Create a new project
    question: How do I create a new project with a specific name?
  - id: delete_project
    intent: Delete the current user's default project
    question: How do I delete the project I'm currently using?
  - id: list_projects
    intent: List all projects I have access to
    question: Which projects can I access?
  - id: get_project_actions
    intent: List actions allowed on a project
    question: What actions can I perform on a given project?
  - id: rename_project
    intent: Rename the current user's default project
    question: How do I rename the project I'm currently using?
  - id: get_project_by_id_deprecated
    intent: Get a project by ID (legacy)
    question: Can I fetch a project by its ID using the older endpoint?
  phrasing_ops: 10
  slug: lakekeeper-project-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Manage Roles
  name: Lakekeeper Role API
  phrasing_intents:
  - id: list_roles
    intent: List roles in a project
    question: Which roles exist in my Lakekeeper project?
  - id: create_role
    intent: Create a role
    question: How do I create a new role with a name and description?
  - id: get_role
    intent: Get a role's details
    question: What are the details of a specific role?
  - id: update_role
    intent: Rename a role
    question: How do I rename an existing role?
  - id: delete_role
    intent: Delete a role
    question: How do I permanently remove a role and its permissions?
  - id: get_role_actions
    intent: List what a role is allowed to do
    question: What actions can a given role perform?
  - id: list_role_member_of
    intent: List roles a role belongs to directly
    question: Which roles is this role a direct member of?
  - id: list_role_transitive_member_of
    intent: List all roles a role belongs to transitively
    question: What roles does this role belong to, including through nested membership?
  phrasing_ops: 15
  slug: lakekeeper-role-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Manage Server
  name: Lakekeeper Server API
  phrasing_intents:
  - id: bootstrap
    intent: Initialize Lakekeeper and set the admin
    question: How do I set up Lakekeeper and create the first admin user?
  - id: get_server_info
    intent: Get server configuration and status
    question: What version and status is my Lakekeeper server running?
  - id: get_server_actions
    intent: List actions allowed on the server
    question: What actions can I perform on the Lakekeeper server?
  phrasing_ops: 3
  slug: lakekeeper-server-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: View & Manage Tasks
  name: Lakekeeper Tasks API
  phrasing_intents:
  - id: get_project_task_queue_config_task_log_cleanup
    intent: Get a project's task log cleanup config
    question: What is the task log cleanup configuration for my project?
  - id: set_project_task_queue_config_task_log_cleanup
    intent: Set a project's task log cleanup config
    question: How do I change how long task logs are kept in my project?
  - id: get_project_task_details
    intent: Get a project task's details
    question: What is the status of a specific project-level task?
  - id: control_project_tasks
    intent: Control project-level tasks
    question: How do I cancel a batch of project-level tasks?
  - id: list_project_tasks
    intent: List project-level tasks
    question: Which project-level tasks have run recently?
  - id: get_task_queue_config_expire_snapshots
    intent: Get a warehouse's snapshot expiration config
    question: What is the configuration for expiring snapshots in a warehouse?
  - id: set_task_queue_config_expire_snapshots
    intent: Set a warehouse's snapshot expiration config
    question: How do I change how long snapshots are kept before expiration?
  - id: schedule_task_expire_snapshots
    intent: Schedule a snapshot expiration task
    question: How do I schedule the removal of old snapshots?
  phrasing_ops: 18
  slug: lakekeeper-tasks-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Manage Users
  name: Lakekeeper User API
  phrasing_intents:
  - id: search_user
    intent: Fuzzy search users by name
    question: How do I find a user whose name I only partly remember?
  - id: list_user
    intent: List users
    question: Who are the users in my Lakekeeper catalog?
  - id: create_user
    intent: Provision a user from a token
    question: How do I provision a new user from an OIDC token?
  - id: get_user
    intent: Get a user by ID
    question: What email and name does a particular user have?
  - id: update_user
    intent: Replace a user's details
    question: How do I change a user's email and type?
  - id: delete_user
    intent: Delete a user and their permissions
    question: How do I permanently remove a user?
  - id: get_user_actions
    intent: List actions a user is allowed to perform
    question: What can a given user do in the catalog?
  - id: list_user_roles
    intent: List a user's direct roles
    question: Which roles is a user directly assigned?
  phrasing_ops: 10
  slug: lakekeeper-user-api
- baseURL: '{scheme}://{host}/management/v1'
  baseurl_source: declared
  description: Manage Warehouses
  name: Lakekeeper Warehouse API
  phrasing_intents:
  - id: list_warehouses
    intent: List warehouses in a project
    question: Which data warehouses exist in my Lakekeeper project?
  - id: create_warehouse
    intent: Create a data warehouse
    question: How do I create a new warehouse to store my Iceberg tables?
  - id: get_warehouse
    intent: Get a warehouse's details
    question: What storage profile and status does a specific warehouse have?
  - id: delete_warehouse
    intent: Permanently delete a warehouse
    question: How do I permanently remove a warehouse and all its data?
  - id: get_warehouse_actions
    intent: List actions allowed on a warehouse
    question: What can I do with a particular warehouse, as a given user or role?
  - id: activate_warehouse
    intent: Re-enable a deactivated warehouse
    question: How do I turn a deactivated warehouse back on?
  - id: deactivate_warehouse
    intent: Temporarily disable a warehouse
    question: How do I temporarily disable a warehouse without deleting its data?
  - id: update_warehouse_delete_profile
    intent: Set a warehouse's soft-delete profile
    question: How do I configure how long tables stay soft-deleted in a warehouse?
  phrasing_ops: 30
  slug: lakekeeper-warehouse-api
artifact_total: 25
asyncapis:
- description: ''
  name: Lakekeeper Events
  slug: lakekeeper-events
common:
- group: other
  href: https://artifacts.apis.io/lakekeeper/capabilities/lakekeeper-capability-edges.yml
  title: Lakekeeper Business Capability Map
  type: CapabilityMap
  url: capabilities/lakekeeper-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/lakekeeper/security/lakekeeper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lakekeeper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lakekeeper.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lakekeeper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lakekeeper.io/docs/latest/api-overview/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lakekeeper.io/docs/latest/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lakekeeper.io/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://docs.lakekeeper.io/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lakekeeper
- group: company
  title: ''
  type: Blog
  url: https://vakamo.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://vakamo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.lakekeeper.io/about/license/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lakekeeper.io/about/release-notes/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.lakekeeper.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/lakekeeper/authentication/lakekeeper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lakekeeper-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lakekeeper/scopes/lakekeeper-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lakekeeper-scopes.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/conventions/lakekeeper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lakekeeper-conventions.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/conventions/lakekeeper-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lakekeeper-conventions.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/errors/lakekeeper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lakekeeper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/data-model/lakekeeper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lakekeeper-data-model.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/lifecycle/lakekeeper-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lakekeeper-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lakekeeper/conformance/lakekeeper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lakekeeper-conformance.yml
- group: build
  href: https://artifacts.apis.io/lakekeeper/packages/lakekeeper-packages.yml
  title: ''
  type: Packages
  url: packages/lakekeeper-packages.yml
- group: build
  href: https://artifacts.apis.io/lakekeeper/packages/lakekeeper-packages.yml
  title: ''
  type: SDKs
  url: packages/lakekeeper-packages.yml
- group: build
  href: https://artifacts.apis.io/lakekeeper/cli/lakekeeper-cli.yml
  title: ''
  type: CLI
  url: cli/lakekeeper-cli.yml
- group: start
  href: https://artifacts.apis.io/lakekeeper/sandbox/lakekeeper-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lakekeeper-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/lakekeeper/plans/lakekeeper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lakekeeper-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lakekeeper/rate-limits/lakekeeper-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lakekeeper-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/lakekeeper/changelog/lakekeeper-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lakekeeper-changelog.yml
- group: agent
  href: https://artifacts.apis.io/lakekeeper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lakekeeper/llms/lakekeeper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lakekeeper-llms.txt
- group: other
  href: https://artifacts.apis.io/lakekeeper/overlays/lakekeeper-management-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lakekeeper-management-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/lakekeeper/terms/lakekeeper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lakekeeper-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/lakekeeper/data-license/lakekeeper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lakekeeper-data-license.yml
created: '2026-08-27'
description: Lakekeeper is an open-source Apache Iceberg REST Catalog written in Rust and maintained by Vakamo. It manages Iceberg tables, views and namespaces for query engines such as Apache Spark, Trino, StarRocks, DuckDB, Athena, Flink and PyIceberg, vending short-lived, prefix-scoped storage credentials for S3, GCS, Azure ADLS and Microsoft OneLake/Fabric instead of handing long-lived keys to engines. It exposes three distinct HTTP APIs — the standard Iceberg REST Catalog API at /catalog/v1, a Lakekeeper-specific Management API at /management/v1 for bootstrapping, projects, warehouses, users, roles, tasks and fine-grained permissions, and a Data API at /lakekeeper/v1 that catalogs non-Iceberg generic tables such as Lance, Delta and Parquet. Authorization is pluggable (OpenFGA for RBAC/ ReBAC, Open Policy Agent bridge, Cedar in the commercial Lakekeeper+ distribution), authentication is OIDC/OAuth2 or Kubernetes service accounts, and change events are published as CloudEvents to Kafka
  or NATS. Lakekeeper is self-hosted software under Apache 2.0; commercial Lakekeeper+ and Lakekeeper Cloud are sold by Vakamo.
finops:
- has_sources: true
  method: derived
  name: Lakekeeper Finops
  primary_unit: ''
  service_category: ''
  slug: lakekeeper-finops
  template: true
image: https://docs.lakekeeper.io/assets/logos/LAKEKEEPER_IMAGE_TEXT_SIDE.svg
layout: provider
modified: '2026-08-27'
name: Lakekeeper
nav: Providers
network: true
overview: 'Lakekeeper publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Generic Table (Data) API, Authorization API, Catalog API, and 10 more. Tagged areas include Apache Iceberg, Data Catalog, Lakehouse, Open Source, and Rust.


  The Lakekeeper catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lakekeeper''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 27 more developer resources.'
plans:
- name: Lakekeeper Plans Pricing
  plan_count: 2
  slug: lakekeeper-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Lakekeeper Rate Limits
  slug: lakekeeper-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Lakekeeper API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 8
  slug: lakekeeper-rules
scopes:
- name: Lakekeeper Scopes
  scope_count: 1
  slug: lakekeeper-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.77
  coverage:
    artifact_dirs: 37
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 57.2
    developer_ergonomics: 80.8
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 52.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 14.3
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/lakekeeper/lakekeeper-2026-09-02T150205.png
security:
- kind: authentication
  name: Lakekeeper Authentication
  slug: lakekeeper-authentication
  summary_line: http/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Lakekeeper Domain Security
  slug: lakekeeper-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: lakekeeper-grant-table-access
  slug: lakekeeper-grant-table-access
  url: https://artifacts.apis.io/lakekeeper/skills/lakekeeper-grant-table-access.md
- name: lakekeeper-provision-warehouse
  slug: lakekeeper-provision-warehouse
  url: https://artifacts.apis.io/lakekeeper/skills/lakekeeper-provision-warehouse.md
- name: lakekeeper-read-table-with-vended-credentials
  slug: lakekeeper-read-table-with-vended-credentials
  url: https://artifacts.apis.io/lakekeeper/skills/lakekeeper-read-table-with-vended-credentials.md
- name: lakekeeper-recover-dropped-table
  slug: lakekeeper-recover-dropped-table
  url: https://artifacts.apis.io/lakekeeper/skills/lakekeeper-recover-dropped-table.md
slug: lakekeeper
tags:
- Apache Iceberg
- Data Catalog
- Lakehouse
- Open Source
- Rust
- Data Governance
- Access Control
- Object Storage
- Metadata
- Self-Hosted
- openfga
- Data Engineering
website: https://lakekeeper.io/
---
