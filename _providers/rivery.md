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
    agent_skills: documented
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 2
  name: Rivery Agentic Access
  operation_count: 83
  slug: rivery-agentic-access
  summary_line: 83 operations · 41 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Listing accounts
  name: Rivery Accounts API
  phrasing_intents:
  - id: create_or_update_scim_provisioning
    intent: Set up or update SCIM provisioning
    question: How do I provision users to my SCIM app from Rivery?
  - id: delete_scim_provisioning
    intent: Delete SCIM provisioning
    question: How do I stop SCIM provisioning without deleting synced resources?
  - id: get_scim_provisioning_status
    intent: Check SCIM provisioning status
    question: Is SCIM provisioning enabled for my account?
  phrasing_ops: 3
  slug: rivery-accounts-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Get the Boomi Data Integration activities data with various of GET operations
  name: Rivery Activities API
  phrasing_intents:
  - id: get_activities_statistic
    intent: Get environment activity statistics
    question: How many units did my environment use and how many runs failed in a time range?
  - id: get_river_activities_statistic
    intent: Get a data flow's activity summary
    question: How many units did one data flow use and how many of its runs failed?
  - id: get_river_activities_targets
    intent: List a data flow's target tables and status
    question: Which tables did a multi-table data flow write to in a time range?
  - id: list_river_activities_run_groups
    intent: List a data flow's run groups
    question: What run groups ran a data flow in a time range?
  - id: get_river_activities_run_groups
    intent: Get one data flow run group
    question: What happened in a single run group of a data flow?
  - id: get_river_activities_sub_rivers
    intent: List a data flow's sub flows
    question: Which sub flows ran inside a data flow in a time range?
  - id: list_river_activities_runs
    intent: List a data flow's runs
    question: Which runs of a data flow happened in a time range?
  - id: get_river_activities_run
    intent: Get a data flow run
    question: What was the status of one data flow run?
  phrasing_ops: 14
  slug: rivery-activities-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Listing account's audit events
  name: Rivery Audit Events API
  phrasing_intents:
  - id: list_audit_events
    intent: List audit events in an environment
    question: Who changed what in my Boomi environment over a date range?
  - id: get_audit_event
    intent: Get one audit event
    question: What exactly happened in a single audit event?
  phrasing_ops: 2
  slug: rivery-audit-events-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Management of connection entities
  name: Rivery Connections API
  phrasing_intents:
  - id: list_connections
    intent: List connections in an environment
    question: Which connections are configured in my Boomi environment?
  - id: add_connection
    intent: Create a connection
    question: How do I create a new connection to a data source?
  - id: get_connection_source_names
    intent: List connection source names
    question: What data sources and targets can I create connections to?
  - id: create_connection_link
    intent: Generate a link to edit a connection
    question: How can I let a partner fill in connection credentials without giving them account access?
  - id: test_connection_by_id
    intent: Test a saved connection
    question: How do I check that a saved connection actually works?
  - id: update_connection
    intent: Update a connection
    question: How do I change the credentials on an existing connection?
  - id: delete_connection
    intent: Delete a connection
    question: How do I remove a connection I no longer use?
  - id: add_file
    intent: Upload a file to a connection type
    question: How do I upload a PEM file for a connection type?
  phrasing_ops: 10
  slug: rivery-connections-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Internal endpoints for data flow metadata
  name: Rivery Data Flows Metadata API
  phrasing_intents:
  - id: get_data_source_types
    intent: List data source types
    question: Which data source types can I use in a flow?
  - id: get_target_types
    intent: List target types
    question: What target types are available for a flow?
  phrasing_ops: 2
  slug: rivery-data-flows-metadata-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Management of dataframe entities
  name: Rivery Dataframes API
  phrasing_intents:
  - id: list_dataframes
    intent: List dataframes in an environment
    question: Which dataframes exist in my Rivery environment?
  - id: add_dataframe
    intent: Create a dataframe
    question: How do I create a new dataframe in an environment?
  - id: get_dataframe
    intent: Get a dataframe
    question: What connection settings does a dataframe have?
  - id: delete_dataframe
    intent: Delete a dataframe
    question: How do I delete a dataframe?
  - id: update_dataframe
    intent: Update a dataframe's connection settings
    question: Can I change the connection settings of an existing dataframe?
  - id: download_dataframe
    intent: Download a dataframe
    question: How do I download the data of a dataframe?
  - id: clear_dataframe_values
    intent: Clear a dataframe's data
    question: How do I wipe the data out of a dataframe without deleting it?
  phrasing_ops: 7
  slug: rivery-dataframes-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Listing account's environments
  name: Rivery Environments API
  phrasing_intents:
  - id: list_environments
    intent: List environments in an account
    question: What environments exist in my Rivery account?
  - id: add_environment
    intent: Create an environment
    question: How do I create a new environment in my account?
  - id: get_environment
    intent: Get an environment
    question: What are the details of one environment?
  - id: patch_environment
    intent: Update an environment
    question: How do I rename an existing environment?
  - id: delete_environment
    intent: Delete an environment
    question: How do I delete an environment?
  phrasing_ops: 5
  slug: rivery-environments-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Management of the Logic Python feature
  name: Rivery Logicode API
  phrasing_intents:
  - id: get_logicode_files
    intent: Get a Logicode file's script
    question: Where is the Python script behind a Logicode file?
  - id: add_logicode_file
    intent: Add a Logicode file
    question: How do I upload a Python script as a Logicode file?
  phrasing_ops: 2
  slug: rivery-logicode-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Endpoints exposed by the Boomi Data Integration MCP server. Each carries the tool's usage instructions (parameters, prerequisites, gotchas).
  name: Rivery MCP API
  phrasing_intents:
  - id: get_operation_status
    intent: Check the status of an asynchronous operation
    question: Has the activation or validation of a data flow finished yet?
  - id: list_river_activities_runs
    intent: List runs of a data flow in a time range
    question: Which runs of a data flow ran between two dates?
  - id: get_river_activities_run
    intent: Get a data flow run's details
    question: What was the start, end and error of a specific data flow run?
  - id: get_run_logs
    intent: Download a data flow run's logs
    question: Where can I read the logs from a data flow run?
  - id: add_river
    intent: Create a data flow
    question: How do I create a new source-to-target data flow?
  - id: list_rivers
    intent: List data flows in an environment
    question: What data flows exist in my Boomi environment?
  - id: edit_river
    intent: Update a data flow
    question: How do I change the schedule or settings of an existing data flow?
  - id: delete_river
    intent: Delete a data flow
    question: How do I delete a data flow I no longer need?
  phrasing_ops: 20
  slug: rivery-mcp-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Management of the status response of any given asynchronous operation ID
  name: Rivery Operations API
  phrasing_intents:
  - id: get_operation_status
    intent: Check the status of an asynchronous operation
    question: Has my long-running operation finished yet?
  - id: cancel_pull_request_run
    intent: Cancel a running pull request run
    question: How do I stop a pull request that is still running?
  phrasing_ops: 2
  slug: rivery-operations-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: The River Source API from Rivery — 1 operation(s) for river source.
  name: Rivery River Source API
  phrasing_intents:
  - id: get_source_metadata
    intent: Get metadata for a data source
    question: What metadata is available for a given data source?
  phrasing_ops: 1
  slug: rivery-river-source-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: The Users API from Rivery — 9 operation(s) for users.
  name: Rivery Users API
  phrasing_intents:
  - id: list_users
    intent: List users in an account
    question: Who are the users in my Boomi account?
  - id: get_user
    intent: Get a user
    question: What roles and permissions does a particular user have?
  - id: patch_user
    intent: Update a user's roles and login settings
    question: Can I change which environments a user has roles in?
  - id: get_user_permissions
    intent: Get a user's permissions
    question: What permissions does a user have in each environment?
  - id: update_user_source
    intent: Change a user's source
    question: Can I move a user from a local account to SSO?
  - id: patch_active_user
    intent: Activate or deactivate a user
    question: Can I deactivate a user without deleting them?
  - id: invite_user
    intent: Invite a new user to an account
    question: How do I invite a new person to my Boomi account?
  - id: re_invite_user
    intent: Re-invite a user
    question: Can I resend an invitation to a user who never logged in?
  phrasing_ops: 10
  slug: rivery-users-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: The Variables API from Rivery — 1 operation(s) for variables.
  name: Rivery Variables API
  phrasing_intents:
  - id: list_variables
    intent: List environment variables
    question: What variables are set in my Boomi environment?
  - id: add_or_update_variables
    intent: Create or update environment variables
    question: How do I set a variable's value in an environment?
  - id: delete_variable
    intent: Delete an environment variable
    question: How do I remove a single variable from an environment?
  phrasing_ops: 3
  slug: rivery-variables-api
- baseURL: https://api.rivery.io
  baseurl_source: declared
  description: Management of data flows
  name: Rivery Dataflows API
  phrasing_intents:
  - id: list_river_versions
    intent: List versions of a data flow
    question: What versions of a data flow have been saved?
  - id: get_river_version
    intent: Get one version of a data flow
    question: Can I fetch a single saved version of a data flow?
  - id: add_river
    intent: Create a data flow
    question: How do I create a new data flow?
  - id: list_rivers
    intent: List data flows in an environment
    question: Which data flows exist in my environment?
  - id: edit_river
    intent: Update a data flow
    question: How do I change a data flow's settings?
  - id: delete_river
    intent: Delete a data flow
    question: How do I delete a data flow?
  - id: get_river
    intent: Get a data flow's details
    question: What are the settings of a data flow?
  - id: copy_river
    intent: Copy a data flow
    question: Can I duplicate a data flow?
  phrasing_ops: 22
  slug: rivery-dataflows-api
artifact_total: 51
common:
- group: other
  href: https://artifacts.apis.io/rivery/capabilities/rivery-capability-edges.yml
  title: Rivery Business Capability Map
  type: CapabilityMap
  url: capabilities/rivery-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rivery/agentic-access/rivery-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rivery-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rivery/plans/rivery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rivery-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rivery/rules/rivery-rules.yml
  title: ''
  type: Spectral
  url: rules/rivery-rules.yml
- group: design
  href: https://artifacts.apis.io/rivery/json-ld/rivery-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rivery-context.jsonld
- group: design
  href: https://artifacts.apis.io/rivery/vocabulary/rivery-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rivery-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rivery/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rivery/data-model/rivery-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rivery-data-model.yml
- group: design
  href: https://artifacts.apis.io/rivery/conventions/rivery-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rivery-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rivery/authentication/rivery-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rivery-authentication.yml
- group: design
  href: https://artifacts.apis.io/rivery/errors/rivery-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rivery-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rivery/conformance/rivery-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rivery-conformance.yml
- group: other
  href: https://artifacts.apis.io/rivery/hosts/rivery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rivery-hosts.yml
- group: other
  href: https://artifacts.apis.io/rivery/vendors/rivery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rivery-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://rivery.io/integration/webhook/
- group: company
  title: ''
  type: Blog
  url: https://rivery.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.boomi.com/docs/Atomsphere/Platform/quickstart_guides
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.rivery.io/
- group: auth
  href: https://artifacts.apis.io/rivery/security/rivery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rivery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rivery.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.boomi.com/docs/Atomsphere/Data_Integration/Data_Integration_Overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.rivery.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://rivery.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rivery.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rivery.io/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/rivery/terms/rivery-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rivery-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rivery/privacy/rivery-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rivery-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rivery/eligibility/rivery-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rivery-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rivery/data-license/rivery-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rivery-data-license.yml
created: '2026-10-03'
description: Rivery provides a cloud ELT (Extract, Load, Transform) platform that enables organizations to integrate, orchestrate, and automate data pipelines across a wide range of sources and destinations. The low‑code solution supports data ingestion, transformation, CDC replication, reverse ETL, and data‑ops management, offering a unified interface for building scalable data workflows. Rivery’s platform is designed for both technical and business users, featuring AI‑assisted pipeline creation, extensive connector library, and robust security controls, positioning it as a comprehensive data integration tool now part of Boomi.
finops:
- has_sources: true
  method: derived
  name: Rivery Finops
  primary_unit: ''
  service_category: ''
  slug: rivery-finops
  template: true
image: https://rivery.io/wp-content/uploads/2021/07/more_than_an_etl_.jpg
json_schemas:
- name: AddConnectionInput
  property_count: 4
  slug: rivery-add-connection-input
- name: AddOrPatchVariablesInput
  property_count: 1
  slug: rivery-add-or-patch-variables-input
- name: AuditEventsResponse
  property_count: 15
  slug: rivery-audit-events-response
- name: ConnectionPaginationResponse
  property_count: 8
  slug: rivery-connection-pagination-response
- name: ConnectionTypeModel
  property_count: 4
  slug: rivery-connection-type-model
- name: ConnectionTypesPaginationResponse
  property_count: 6
  slug: rivery-connection-types-pagination-response
- name: CreateConnectionLinkInput
  property_count: 4
  slug: rivery-create-connection-link-input
- name: CreateFileResponse
  property_count: 2
  slug: rivery-create-file-response
- name: CreateLogicodeFileInput
  property_count: 1
  slug: rivery-create-logicode-file-input
- name: CreateOrUpdateScimTokenResponse
  property_count: 3
  slug: rivery-create-or-update-scim-token-response
- name: DataSourceTypesResponse
  property_count: 6
  slug: rivery-data-source-types-response
- name: DataframeAddInput
  property_count: 2
  slug: rivery-dataframe-add-input
- name: DataframePaginationResponse
  property_count: 8
  slug: rivery-dataframe-pagination-response
- name: DataframeResponse
  property_count: 4
  slug: rivery-dataframe-response
- name: DataframeUpdateInput
  property_count: 1
  slug: rivery-dataframe-update-input
- name: EnvironmentsFields
  property_count: 16
  slug: rivery-environments-fields
- name: GetScimTokenStatusResponse
  property_count: 3
  slug: rivery-get-scim-token-status-response
- name: LogicodeScriptFileResponse
  property_count: 2
  slug: rivery-logicode-script-file-response
- name: OperationResponse
  property_count: 7
  slug: rivery-operation-response
- name: RiverActivityRun
  property_count: 21
  slug: rivery-river-activity-run
- name: RiverVersions
  property_count: 13
  slug: rivery-river-versions
- name: SourcedMetadataModelResponse
  property_count: 4
  slug: rivery-sourced-metadata-model-response
- name: TargetTypesResponse
  property_count: 6
  slug: rivery-target-types-response
- name: UserModel
  property_count: 20
  slug: rivery-user-model
- name: VariablesResponse
  property_count: 1
  slug: rivery-variables-response
- name: WriteRiverInput
  property_count: 14
  slug: rivery-write-river-input
jsonld:
- class_count: 120
  name: Rivery Context
  property_count: 241
  slug: rivery-context
layout: provider
modified: '2026-10-03'
name: Rivery
nav: Providers
network: true
overview: 'Rivery publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Activities API, Audit Events API, and 11 more. Tagged areas include Data Integration, ELT, Cloud, Low-Code, and Boomi.


  The Rivery catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rivery''s developer surface includes authentication, engineering blog, getting-started guide, API reference, documentation, pricing, and 23 more developer resources.'
plans:
- name: Rivery Plans Pricing
  plan_count: 4
  slug: rivery-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Rivery API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 2
  slug: rivery-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.12
  coverage:
    artifact_dirs: 32
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/rivery/rivery-2026-11-03T142332.png
security:
- kind: authentication
  name: Rivery Authentication
  slug: rivery-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Rivery Domain Security
  slug: rivery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: rivery-connections-create-and-test
  slug: rivery-connections-create-and-test
  url: https://artifacts.apis.io/rivery/skills/rivery-connections-create-and-test.md
- name: rivery-create-and-run-data-flow
  slug: rivery-create-and-run-data-flow
  url: https://artifacts.apis.io/rivery/skills/rivery-create-and-run-data-flow.md
- name: rivery-dataframe-create-and-download
  slug: rivery-dataframe-create-and-download
  url: https://artifacts.apis.io/rivery/skills/rivery-dataframe-create-and-download.md
- name: rivery-invite-and-verify-user
  slug: rivery-invite-and-verify-user
  url: https://artifacts.apis.io/rivery/skills/rivery-invite-and-verify-user.md
slug: rivery
tags:
- Data Integration
- ELT
- Cloud
- Low-Code
- Boomi
website: https://rivery.io/
---
