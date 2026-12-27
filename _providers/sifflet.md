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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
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
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 1
  name: Sifflet Agentic Access
  operation_count: 67
  slug: sifflet-agentic-access
  summary_line: 67 operations · 39 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Assets API from Sifflet — 3 operation(s) for assets.
  name: Sifflet Assets API
  phrasing_intents:
  - id: publicEditAsset
    intent: Edit an asset's metadata or terms
    question: How do I change the owners or tags on an asset?
  - id: publicGetAsset
    intent: Get an asset by URI
    question: What are the details of a specific asset?
  - id: publicGetAssets
    intent: Search assets
    question: How do I find assets that match a filter?
  phrasing_ops: 3
  slug: sifflet-assets-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Calendars API from Sifflet — 2 operation(s) for calendars.
  name: Sifflet Calendars API
  phrasing_intents:
  - id: publicGetCalendars
    intent: List calendars
    question: Which calendars exist in my Sifflet tenant?
  - id: publicCreateCalendar
    intent: Create a calendar
    question: How do I create a new calendar with its timeslots?
  - id: publicDeleteCalendar
    intent: Delete a calendar
    question: How do I delete a calendar?
  - id: publicGetCalendar
    intent: Get a calendar
    question: What are the details of one calendar?
  - id: publicUpdateCalendar
    intent: Update a calendar
    question: Can I rename a calendar and change its timeslots?
  phrasing_ops: 5
  slug: sifflet-calendars-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Credentials API from Sifflet — 2 operation(s) for credentials.
  name: Sifflet Credentials API
  phrasing_intents:
  - id: publicGetAllCredentials
    intent: List stored credentials
    question: Which credentials have I stored in Sifflet?
  - id: publicCreateCredentials
    intent: Create a stored credential
    question: How do I store a new API key or secret?
  - id: publicDeleteCredentials
    intent: Delete a stored credential
    question: How do I remove a credential I no longer use?
  - id: publicGetCredentials
    intent: Get a stored credential
    question: What value is stored for a credential I named?
  - id: publicUpdateCredentials
    intent: Update a stored credential
    question: Can I rotate the value of an existing credential?
  phrasing_ops: 5
  slug: sifflet-credentials-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The dbt integration API from Sifflet — 1 operation(s) for dbt integration.
  name: Sifflet dbt integration API
  phrasing_intents:
  - id: uploadDbtMetadataFiles
    intent: Submit dbt metadata and refresh a datasource
    question: How do I load a dbt catalog and manifest into Sifflet?
  phrasing_ops: 1
  slug: sifflet-dbt-integration-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Declarative Assets and Lineage API from Sifflet — 2 operation(s) for declarative assets and lineage.
  name: Sifflet Declarative Assets and Lineage API
  phrasing_intents:
  - id: publicSyncAssets
    intent: Sync a workspace's assets and lineage
    question: How do I declare assets and their lineage links in a workspace?
  - id: publicDeleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace I no longer use?
  phrasing_ops: 2
  slug: sifflet-declarative-assets-and-lineage-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Domains API from Sifflet — 2 operation(s) for domains.
  name: Sifflet Domains API
  phrasing_intents:
  - id: publicGetDomains
    intent: List domains
    question: Which domains are defined in my Sifflet tenant?
  - id: publicCreateDomain
    intent: Create a domain
    question: How do I define a new domain for my data assets?
  - id: publicDeleteDomain
    intent: Delete a domain
    question: How do I remove a domain I no longer need?
  - id: publicGetDomain
    intent: Get a domain
    question: What content definition does a specific domain have?
  - id: publicUpdateDomain
    intent: Update a domain
    question: Can I rename an existing domain or change its content definition?
  phrasing_ops: 5
  slug: sifflet-domains-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The External Catalog API from Sifflet — 1 operation(s) for external catalog.
  name: Sifflet External Catalog API
  phrasing_intents:
  - id: publicImportExternalCatalog
    intent: Import external catalog metadata into Sifflet
    question: How do I enrich my Sifflet assets with metadata from an external data catalog?
  phrasing_ops: 1
  slug: sifflet-external-catalog-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Notification Rules API from Sifflet — 2 operation(s) for notification rules.
  name: Sifflet Notification Rules API
  phrasing_intents:
  - id: publicGetNotificationRules
    intent: List notification rules
    question: Which notification rules are set up for my domain?
  - id: publicCreateNotificationRule
    intent: Create a notification rule
    question: How do I get alerts sent to Slack or email when a monitor crosses a threshold?
  - id: publicDeleteNotificationRule
    intent: Delete a notification rule
    question: How do I stop receiving alerts by deleting a notification rule?
  - id: publicGetNotificationRule
    intent: Get a notification rule
    question: What scope does a particular notification rule cover?
  - id: publicUpdateNotificationRule
    intent: Update a notification rule
    question: Can I change which monitors a notification rule covers?
  phrasing_ops: 5
  slug: sifflet-notification-rules-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Rule API from Sifflet — 6 operation(s) for rule.
  name: Sifflet Rule API
  phrasing_intents:
  - id: getAllRule
    intent: List data quality rules
    question: Which data quality rules are set up in Sifflet?
  - id: siffletRuleManualRun
    intent: Run a data quality rule now
    question: Can I trigger a data quality rule immediately instead of waiting for its schedule?
  - id: decryptRuleGroups
    intent: Decrypt encrypted rule groups
    question: How do I decrypt the encrypted rule groups?
  - id: getSiffletRuleDetails
    intent: Get a rule's details
    question: What are the details of a specific data quality rule?
  - id: getSiffletRuleInfo
    intent: Get a rule's information
    question: What information is available about a data quality rule?
  - id: getSiffletRuleOverview
    intent: Get a rule's overview
    question: Can I get a quick overview of a data quality rule?
  phrasing_ops: 6
  slug: sifflet-rule-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Rule Run API from Sifflet — 3 operation(s) for rule run.
  name: Sifflet Rule Run API
  phrasing_intents:
  - id: decryptRuleRunGroups
    intent: Decrypt a rule run's groups
    question: How do I decrypt the groups of a rule run?
  - id: getSiffletRuleRuns
    intent: List a rule's runs
    question: What runs has a rule produced?
  - id: getSiffletRuleRun
    intent: Get one rule run
    question: How do I see the details of a single rule run?
  phrasing_ops: 3
  slug: sifflet-rule-run-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Sources (deprecated) API from Sifflet — 5 operation(s) for sources (deprecated).
  name: Sifflet Sources (deprecated) API
  phrasing_intents:
  - id: publicCreateSource
    intent: Create a deprecated source
    question: How do I create a source through the deprecated sources endpoint?
  - id: publicGetSources
    intent: Search sources with the deprecated endpoint
    question: Can I search sources using the older sources search endpoint?
  - id: testSourceConnection
    intent: Test a source connection
    question: How do I test a connection to a source before creating it?
  - id: publicDeleteSourceById
    intent: Delete a source by id
    question: How do I delete a source by id with the deprecated endpoint?
  - id: publicGetSource
    intent: Get a source by id
    question: How do I look up one source by its id with the deprecated endpoint?
  - id: publicEditSource
    intent: Edit a source by id
    question: How do I edit an existing source through the deprecated endpoint?
  - id: publicSourceIngestionManualRun
    intent: Manually trigger source ingestion
    question: How do I manually trigger a metadata ingestion job for a source?
  phrasing_ops: 7
  slug: sifflet-sources-deprecated-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Sources (v2) API from Sifflet — 9 operation(s) for sources (v2).
  name: Sifflet Sources (v2) API
  phrasing_intents:
  - id: publicGetSourcesV2
    intent: List data sources
    question: Which data sources are connected to my Sifflet tenant?
  - id: publicCreateSourceV2
    intent: Connect a new data source
    question: How do I add a new database or file source to Sifflet?
  - id: publicRunSubsourceV2
    intent: Trigger a subsource metadata job
    question: Can I manually kick off a metadata ingestion job for a subsource URI?
  - id: publicTestSourceConnectionV2
    intent: Test a new source connection
    question: How do I check a new source connection before saving it?
  - id: publicTestSubsourceConnectionV2
    intent: Test a new subsource connection
    question: Can I test a subsource connection with its parameters before saving?
  - id: publicTestSubsourceConnectionByUriV2
    intent: Test an existing subsource's connection
    question: Can I test the connection of a subsource I already have?
  - id: publicDeleteSourceV2
    intent: Delete a data source
    question: How do I remove a source I no longer use?
  - id: publicGetSourceV2
    intent: Get a data source
    question: What are the details of one source?
  phrasing_ops: 12
  slug: sifflet-sources-v2-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Teams API from Sifflet — 2 operation(s) for teams.
  name: Sifflet Teams API
  phrasing_intents:
  - id: publicGetTeams
    intent: List teams
    question: Which teams exist in my Sifflet tenant?
  - id: publicCreateTeam
    intent: Create a team
    question: How do I create a new team?
  - id: publicDeleteTeam
    intent: Delete a team
    question: How do I delete a team?
  - id: publicGetTeam
    intent: Get a team
    question: What are the details of one team?
  - id: publicUpdateTeam
    intent: Update a team
    question: How do I rename a team?
  phrasing_ops: 5
  slug: sifflet-teams-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Users API from Sifflet — 3 operation(s) for users.
  name: Sifflet Users API
  phrasing_intents:
  - id: publicGetUsers
    intent: List users
    question: Who are the users in my Sifflet tenant?
  - id: publicCreateUser
    intent: Create a user
    question: How do I add a new user to my tenant?
  - id: publicDeleteUser
    intent: Delete a user
    question: How do I remove a user from my tenant?
  - id: publicGetUser
    intent: Get a user
    question: What role and permissions does a specific user have?
  - id: publicUpdateUser
    intent: Update a user
    question: Can I change a user's name or role?
  - id: publicResetUserPassword
    intent: Reset a user's password
    question: How do I send a password reset link to a user?
  phrasing_ops: 6
  slug: sifflet-users-api
- baseURL: https://demo.siffletdata.com/api/v2
  baseurl_source: declared
  description: The Workspace API from Sifflet — 1 operation(s) for workspace.
  name: Sifflet Workspace API
  phrasing_intents:
  - id: getAllMonitorsAsCode
    intent: Export all monitors as code
    question: How do I export every monitor as its as-code representation?
  phrasing_ops: 1
  slug: sifflet-workspace-api
artifact_total: 70
asyncapis:
- description: ''
  name: Sifflet Webhooks
  slug: sifflet-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sifflet/capabilities/sifflet-capability-edges.yml
  title: Sifflet Business Capability Map
  type: CapabilityMap
  url: capabilities/sifflet-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sifflet/plans/sifflet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sifflet-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sifflet/agentic-access/sifflet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sifflet-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sifflet/rules/sifflet-rules.yml
  title: ''
  type: Spectral
  url: rules/sifflet-rules.yml
- group: design
  href: https://artifacts.apis.io/sifflet/json-ld/sifflet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sifflet-context.jsonld
- group: design
  href: https://artifacts.apis.io/sifflet/vocabulary/sifflet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sifflet-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/sifflet/hosts/sifflet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sifflet-hosts.yml
- group: other
  href: https://artifacts.apis.io/sifflet/vendors/sifflet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sifflet-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.siffletdata.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://www.siffletdata.com/partners/register-a-deal
- group: company
  title: ''
  type: Newsroom
  url: https://www.siffletdata.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.siffletdata.com/team
- group: company
  title: ''
  type: Website
  url: https://www.siffletdata.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.siffletdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.siffletdata.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.siffletdata.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.siffletdata.com/docs/cli-command-line-interface
- group: company
  title: ''
  type: Blog
  url: https://www.siffletdata.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.siffletdata.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.siffletdata.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.siffletdata.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/siffletdata
- group: operate
  title: ''
  type: StatusPage
  url: https://status.siffletdata.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.siffletdata.com/changelog
- group: auth
  href: https://artifacts.apis.io/sifflet/security/sifflet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sifflet-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.siffletdata.com/product-security
- group: auth
  title: ''
  type: Security
  url: https://docs.siffletdata.com/docs/how-to-report-a-security-incident
- group: agent
  href: https://artifacts.apis.io/sifflet/llms/sifflet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sifflet-llms.txt
- group: agent
  href: https://artifacts.apis.io/sifflet/mcp/sifflet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sifflet-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sifflet/authentication/sifflet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sifflet-authentication.yml
- group: build
  href: https://artifacts.apis.io/sifflet/packages/sifflet-packages.yml
  title: ''
  type: Packages
  url: packages/sifflet-packages.yml
- group: build
  href: https://artifacts.apis.io/sifflet/packages/sifflet-packages.yml
  title: ''
  type: SDKs
  url: packages/sifflet-packages.yml
- group: build
  href: https://artifacts.apis.io/sifflet/cli/sifflet-cli.yml
  title: ''
  type: CLI
  url: cli/sifflet-cli.yml
- group: design
  href: https://artifacts.apis.io/sifflet/asyncapi/sifflet-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sifflet-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/sifflet/changelog/sifflet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sifflet-changelog.yml
- group: design
  href: https://artifacts.apis.io/sifflet/lifecycle/sifflet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sifflet-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sifflet/lifecycle/sifflet-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sifflet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sifflet/conventions/sifflet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sifflet-conventions.yml
- group: design
  href: https://artifacts.apis.io/sifflet/errors/sifflet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sifflet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sifflet/data-model/sifflet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sifflet-data-model.yml
- group: design
  href: https://artifacts.apis.io/sifflet/conformance/sifflet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sifflet-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sifflet/security/sifflet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sifflet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sifflet/security/sifflet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sifflet-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/sifflet/terms/sifflet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sifflet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sifflet/privacy/sifflet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sifflet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sifflet/eligibility/sifflet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sifflet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sifflet/data-license/sifflet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sifflet-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/siffletdata/cursor-plugin
created: '2026-07-17'
description: Sifflet is a data observability platform positioned as the control plane for Data and AI. It catches data issues before they reach the business, traces them to their root cause, and helps teams fix them fast. The platform unifies a data catalog, data quality monitoring, end-to-end data lineage (including field-level lineage), built-in security and access control, and AI-powered agents (Sentinel auto-monitoring, Sage root-cause analysis, and an AI chat/assistant) into one product. It integrates with major data platforms and tools including Snowflake, Databricks, BigQuery, Amazon Redshift, dbt, Apache Airflow, Fivetran, Tableau, Looker, and Power BI. Developers automate Sifflet through a public REST API (Bearer Access Token auth), a Python CLI, a Terraform provider, Airflow operators, outbound webhooks, and an official MCP server. Sifflet is a portfolio company of EQT Ventures.
finops:
- has_sources: true
  method: derived
  name: Sifflet Finops
  primary_unit: ''
  service_category: ''
  slug: sifflet-finops
  template: true
image: https://cdn.prod.website-files.com/6745ca418d70ad1c8e2b8442/67915a6a3d805d3e9c024aff_sifflet-logo-color.svg
json_schemas:
- name: AsCodeMonitorDto
  property_count: 18
  slug: sifflet-as-code-monitor-dto
- name: GroupDecryptedValuesDto
  property_count: 1
  slug: sifflet-group-decrypted-values-dto
- name: PublicCalendarCreateDto
  property_count: 3
  slug: sifflet-public-calendar-create-dto
- name: PublicCalendarGetDto
  property_count: 6
  slug: sifflet-public-calendar-get-dto
- name: PublicCalendarUpdateDto
  property_count: 3
  slug: sifflet-public-calendar-update-dto
- name: PublicCreateDatabricksJobsSourceV2Dto
  property_count: 5
  slug: sifflet-public-create-databricks-jobs-source-v2-dto
- name: PublicCreateDatabricksSourceV2Dto
  property_count: 5
  slug: sifflet-public-create-databricks-source-v2-dto
- name: PublicCreateDomainDto
  property_count: 4
  slug: sifflet-public-create-domain-dto
- name: PublicCreateMicrostrategySourceV2Dto
  property_count: 5
  slug: sifflet-public-create-microstrategy-source-v2-dto
- name: PublicCreateNotificationRuleDto
  property_count: 6
  slug: sifflet-public-create-notification-rule-dto
- name: PublicCreatePostgresqlSourceV2Dto
  property_count: 5
  slug: sifflet-public-create-postgresql-source-v2-dto
- name: PublicCreateSnowflakeSourceV2Dto
  property_count: 5
  slug: sifflet-public-create-snowflake-source-v2-dto
- name: PublicCreateSourceDto
  property_count: 7
  slug: sifflet-public-create-source-dto
- name: PublicCreateTeamDto
  property_count: 4
  slug: sifflet-public-create-team-dto
- name: PublicCredentialsCreateDto
  property_count: 3
  slug: sifflet-public-credentials-create-dto
- name: PublicCredentialsGetDto
  property_count: 2
  slug: sifflet-public-credentials-get-dto
- name: PublicCredentialsPageDtoPublicCredentialsGetDto
  property_count: 2
  slug: sifflet-public-credentials-page-dto-public-credentials-get-dto
- name: PublicCredentialsPatchDto
  property_count: 2
  slug: sifflet-public-credentials-patch-dto
- name: PublicDeclarativePayloadDto
  property_count: 4
  slug: sifflet-public-declarative-payload-dto
- name: PublicExternalCatalogImportDto
  property_count: 2
  slug: sifflet-public-external-catalog-import-dto
- name: PublicExternalCatalogImportResponseDto
  property_count: 3
  slug: sifflet-public-external-catalog-import-response-dto
- name: PublicGetAssetDto
  property_count: 20
  slug: sifflet-public-get-asset-dto
- name: PublicGetDomainDto
  property_count: 7
  slug: sifflet-public-get-domain-dto
- name: PublicGetNotificationRuleDto
  property_count: 7
  slug: sifflet-public-get-notification-rule-dto
- name: PublicGetSourceDto
  property_count: 9
  slug: sifflet-public-get-source-dto
- name: PublicGetTeamDto
  property_count: 5
  slug: sifflet-public-get-team-dto
- name: PublicPageDtoPublicCalendarGetDto
  property_count: 2
  slug: sifflet-public-page-dto-public-calendar-get-dto
- name: PublicPageDtoPublicGetDomainDto
  property_count: 2
  slug: sifflet-public-page-dto-public-get-domain-dto
- name: PublicPageDtoPublicGetNotificationRuleDto
  property_count: 2
  slug: sifflet-public-page-dto-public-get-notification-rule-dto
- name: PublicPageDtoPublicGetSourceV2Dto
  property_count: 2
  slug: sifflet-public-page-dto-public-get-source-v2-dto
- name: PublicPageDtoPublicGetTeamDto
  property_count: 2
  slug: sifflet-public-page-dto-public-get-team-dto
- name: PublicPageDtoPublicUserGetDto
  property_count: 2
  slug: sifflet-public-page-dto-public-user-get-dto
- name: PublicUpdateDomainDto
  property_count: 3
  slug: sifflet-public-update-domain-dto
- name: PublicUpdateNotificationRuleDto
  property_count: 5
  slug: sifflet-public-update-notification-rule-dto
- name: PublicUpdateSourceDto
  property_count: 7
  slug: sifflet-public-update-source-dto
- name: PublicUpdateTeamDto
  property_count: 4
  slug: sifflet-public-update-team-dto
- name: PublicUserCreateDto
  property_count: 5
  slug: sifflet-public-user-create-dto
- name: PublicUserGetDto
  property_count: 8
  slug: sifflet-public-user-get-dto
- name: PublicUserResetPasswordDto
  property_count: 1
  slug: sifflet-public-user-reset-password-dto
- name: PublicUserUpdateDto
  property_count: 4
  slug: sifflet-public-user-update-dto
- name: RuleInfoDto
  property_count: 30
  slug: sifflet-rule-info-dto
- name: RuleRunDto
  property_count: 18
  slug: sifflet-rule-run-dto
- name: SearchCollectionRuleRunDto
  property_count: 2
  slug: sifflet-search-collection-rule-run-dto
- name: WorkspaceApplyResponseDto
  property_count: 1
  slug: sifflet-workspace-apply-response-dto
jsonld:
- class_count: 120
  name: Sifflet Context
  property_count: 189
  slug: sifflet-context
layout: provider
mcp_servers:
- description: Official Sifflet MCP (Model Context Protocol) Server. Bridges Sifflet's data observability APIs into IDEs and agent tools (e.g. Cursor). Authenticates with a Sifflet Access Token.
  name: Sifflet MCP Server
  slug: sifflet-mcp
modified: '2026-07-21'
name: Sifflet
nav: Providers
network: true
overview: 'Sifflet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Assets API, Calendars API, Credentials API, and 12 more. Tagged areas include Company, Data Analytics, Data Observability, Data Quality, and Data Catalog.


  The Sifflet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sifflet''s developer surface includes support, signup flow, documentation, API reference, getting-started guide, engineering blog, pricing, and 41 more developer resources.'
plans:
- name: Sifflet Plans Pricing
  plan_count: 3
  slug: sifflet-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Sifflet API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: sifflet-rules
score:
  band: exemplar
  composite: 73.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.09
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 35.6
    contract_quality: 74.8
    developer_ergonomics: 78.4
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 73.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sifflet/sifflet-2026-08-17T081845.png
security:
- kind: authentication
  name: Sifflet Authentication
  slug: sifflet-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sifflet Domain Security
  slug: sifflet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sifflet Vulnerability Disclosure
  slug: sifflet-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Sifflet Trust Center
  slug: sifflet-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: sifflet
tags:
- Company
- Data Analytics
- Data Observability
- Data Quality
- Data Catalog
- Data Lineage
- Data Governance
- Monitoring
- Metadata
- AI Agents
website: https://www.siffletdata.com/
---
