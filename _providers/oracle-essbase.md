---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 229
  human_in_the_loop: 4
  name: Oracle Essbase Agentic Access
  operation_count: 435
  slug: oracle-essbase-agentic-access
  summary_line: 435 operations · 229 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: 'Java API for developing applications that interact with Oracle Essbase for data loading, calculations, and retrievals. Provides libraries, samples, and documentation for building Essbase client tools '
  name: Essbase Java API
  slug: essbase-java-api
- description: 'MaxL is the multi-dimensional database access language for Essbase that provides a scripting-based interface for administering and querying Essbase. It enables automation of administrative operations '
  name: Essbase MaxL Scripting Interface
  slug: essbase-maxl-scripting-interface
- description: Command-line interface for administering and managing Essbase applications and databases. Provides command-line access for common administrative tasks including application management, data operations
  name: Essbase CLI (Command Line Interface)
  slug: essbase-cli-command-line-interface
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage application-level configuration settings
  name: Oracle Essbase Application Configuration API
  slug: oracle-essbase-application-configuration-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage Essbase applications and their lifecycle
  name: Oracle Essbase Applications API
  slug: oracle-essbase-applications-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage global and application-level connections
  name: Oracle Essbase Connections API
  slug: oracle-essbase-connections-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage databases (cubes) within applications
  name: Oracle Essbase Databases API
  slug: oracle-essbase-databases-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: View dimension information, generations, and levels
  name: Oracle Essbase Dimensions API
  slug: oracle-essbase-dimensions-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Upload, download, copy, move, and delete files in the Essbase file catalog
  name: Oracle Essbase Files API
  slug: oracle-essbase-files-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage database security filters
  name: Oracle Essbase Filters API
  slug: oracle-essbase-filters-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage user groups and memberships
  name: Oracle Essbase Groups API
  slug: oracle-essbase-groups-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Execute and monitor asynchronous jobs such as data loads, calculations, and exports
  name: Oracle Essbase Jobs API
  slug: oracle-essbase-jobs-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage locks on database objects and blocks
  name: Oracle Essbase Locks API
  slug: oracle-essbase-locks-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage database partitions
  name: Oracle Essbase Partitions API
  slug: oracle-essbase-partitions-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: MDX reports and drill-through reports
  name: Oracle Essbase Reports API
  slug: oracle-essbase-reports-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Service and application role provisioning
  name: Oracle Essbase Roles API
  slug: oracle-essbase-roles-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage calculation and MDX scripts
  name: Oracle Essbase Scripts API
  slug: oracle-essbase-scripts-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Server properties, configuration, and about information
  name: Oracle Essbase Server API
  slug: oracle-essbase-server-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage active user sessions
  name: Oracle Essbase Sessions API
  slug: oracle-essbase-sessions-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: User login, logout, and password management
  name: Oracle Essbase User Session API
  slug: oracle-essbase-user-session-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Create, search, update, and delete users
  name: Oracle Essbase Users API
  slug: oracle-essbase-users-api
- baseURL: https://{host}:{port}/essbase/rest/v1
  baseurl_source: declared
  description: Manage server-level and application-level substitution variables
  name: Oracle Essbase Variables API
  slug: oracle-essbase-variables-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The About Essbase API from Oracle Essbase — 2 operation(s) for about essbase.
  name: Oracle Essbase About Essbase API
  slug: oracle-essbase-about-essbase-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Aggregate Storage Load Buffers API from Oracle Essbase — 2 operation(s) for aggregate storage load buffers.
  name: Oracle Essbase Aggregate Storage Load Buffers API
  slug: oracle-essbase-aggregate-storage-load-buffers-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The AI API from Oracle Essbase — 17 operation(s) for ai.
  name: Oracle Essbase AI API
  slug: oracle-essbase-ai-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Application Connections API from Oracle Essbase — 5 operation(s) for application connections.
  name: Oracle Essbase Application Connections API
  slug: oracle-essbase-application-connections-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Application Datasources API from Oracle Essbase — 3 operation(s) for application datasources.
  name: Oracle Essbase Application Datasources API
  slug: oracle-essbase-application-datasources-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Application Logs API from Oracle Essbase — 3 operation(s) for application logs.
  name: Oracle Essbase Application Logs API
  slug: oracle-essbase-application-logs-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Application Role Provisioning API from Oracle Essbase — 2 operation(s) for application role provisioning.
  name: Oracle Essbase Application Role Provisioning API
  slug: oracle-essbase-application-role-provisioning-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Application Settings and Statistics API from Oracle Essbase — 4 operation(s) for application settings and statistics.
  name: Oracle Essbase Application Settings and Statistics API
  slug: oracle-essbase-application-settings-and-statistics-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Audit Trail API from Oracle Essbase — 1 operation(s) for audit trail.
  name: Oracle Essbase Audit Trail API
  slug: oracle-essbase-audit-trail-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Batch Outline Editing API from Oracle Essbase — 1 operation(s) for batch outline editing.
  name: Oracle Essbase Batch Outline Editing API
  slug: oracle-essbase-batch-outline-editing-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The CentralizedURL API from Oracle Essbase — 1 operation(s) for centralizedurl.
  name: Oracle Essbase Centralized URL API
  slug: oracle-essbase-centralizedurl-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Database Settings and Statistics API from Oracle Essbase — 16 operation(s) for database settings and statistics.
  name: Oracle Essbase Database Settings and Statistics API
  slug: oracle-essbase-database-settings-and-statistics-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Database Size Statistics API from Oracle Essbase — 1 operation(s) for database size statistics.
  name: Oracle Essbase Database Size Statistics API
  slug: oracle-essbase-database-size-statistics-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Drill Through Reports API from Oracle Essbase — 3 operation(s) for drill through reports.
  name: Oracle Essbase Drill Through Reports API
  slug: oracle-essbase-drill-through-reports-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Email API from Oracle Essbase — 3 operation(s) for email.
  name: Oracle Essbase Email API
  slug: oracle-essbase-email-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Execute MDX API from Oracle Essbase — 2 operation(s) for execute mdx.
  name: Oracle Essbase Execute MDX API
  slug: oracle-essbase-execute-mdx-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The File Scanner API from Oracle Essbase — 2 operation(s) for file scanner.
  name: Oracle Essbase File Scanner API
  slug: oracle-essbase-file-scanner-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Global Connections API from Oracle Essbase — 6 operation(s) for global connections.
  name: Oracle Essbase Global Connections API
  slug: oracle-essbase-global-connections-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Global Datasources API from Oracle Essbase — 6 operation(s) for global datasources.
  name: Oracle Essbase Global Datasources API
  slug: oracle-essbase-global-datasources-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Grid API from Oracle Essbase — 4 operation(s) for grid.
  name: Oracle Essbase Grid API
  slug: oracle-essbase-grid-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Grid Preferences API from Oracle Essbase — 1 operation(s) for grid preferences.
  name: Oracle Essbase Grid Preferences API
  slug: oracle-essbase-grid-preferences-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Group Provisioning Report API from Oracle Essbase — 6 operation(s) for group provisioning report.
  name: Oracle Essbase Group Provisioning Report API
  slug: oracle-essbase-group-provisioning-report-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Layouts API from Oracle Essbase — 3 operation(s) for layouts.
  name: Oracle Essbase Layouts API
  slug: oracle-essbase-layouts-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Location Aliases API from Oracle Essbase — 2 operation(s) for location aliases.
  name: Oracle Essbase Location Aliases API
  slug: oracle-essbase-location-aliases-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The MDX Reports API from Oracle Essbase — 3 operation(s) for mdx reports.
  name: Oracle Essbase MDX Reports API
  slug: oracle-essbase-mdx-reports-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Outline Viewer API from Oracle Essbase — 7 operation(s) for outline viewer.
  name: Oracle Essbase Outline Viewer API
  slug: oracle-essbase-outline-viewer-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Performance Analyzer API from Oracle Essbase — 4 operation(s) for performance analyzer.
  name: Oracle Essbase Performance Analyzer API
  slug: oracle-essbase-performance-analyzer-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Platform Service Settings API from Oracle Essbase — 3 operation(s) for platform service settings.
  name: Oracle Essbase Platform Service Settings API
  slug: oracle-essbase-platform-service-settings-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Preferences API from Oracle Essbase — 1 operation(s) for preferences.
  name: Oracle Essbase Preferences API
  slug: oracle-essbase-preferences-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Properties API from Oracle Essbase — 2 operation(s) for properties.
  name: Oracle Essbase Properties API
  slug: oracle-essbase-properties-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The ROCluster API from Oracle Essbase — 4 operation(s) for rocluster.
  name: Oracle Essbase RO Cluster API
  slug: oracle-essbase-rocluster-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Rules API from Oracle Essbase — 5 operation(s) for rules.
  name: Oracle Essbase Rules API
  slug: oracle-essbase-rules-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Sandbox Dimension API from Oracle Essbase — 2 operation(s) for sandbox dimension.
  name: Oracle Essbase Sandbox Dimension API
  slug: oracle-essbase-sandbox-dimension-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Scenarios API from Oracle Essbase — 12 operation(s) for scenarios.
  name: Oracle Essbase Scenarios API
  slug: oracle-essbase-scenarios-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Server Variables API from Oracle Essbase — 2 operation(s) for server variables.
  name: Oracle Essbase Server Variables API
  slug: oracle-essbase-server-variables-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Service Role Provisioning API from Oracle Essbase — 2 operation(s) for service role provisioning.
  name: Oracle Essbase Service Role Provisioning API
  slug: oracle-essbase-service-role-provisioning-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Streaming Data Load API from Oracle Essbase — 2 operation(s) for streaming data load.
  name: Oracle Essbase Streaming Data Load API
  slug: oracle-essbase-streaming-data-load-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Streaming Dimension Build API from Oracle Essbase — 3 operation(s) for streaming dimension build.
  name: Oracle Essbase Streaming Dimension Build API
  slug: oracle-essbase-streaming-dimension-build-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Templates and Utilities API from Oracle Essbase — 2 operation(s) for templates and utilities.
  name: Oracle Essbase Templates and Utilities API
  slug: oracle-essbase-templates-and-utilities-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The URLs API from Oracle Essbase — 1 operation(s) for urls.
  name: Oracle Essbase URLs API
  slug: oracle-essbase-urls-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The User Provisioning Report API from Oracle Essbase — 6 operation(s) for user provisioning report.
  name: Oracle Essbase User Provisioning Report API
  slug: oracle-essbase-user-provisioning-report-api
- baseURL: https://{host}/essbase/rest/v1
  baseurl_source: declared
  description: The Workbook Utilities API from Oracle Essbase — 1 operation(s) for workbook utilities.
  name: Oracle Essbase Workbook Utilities API
  slug: oracle-essbase-workbook-utilities-api
artifact_total: 156
collections:
- collection_type: postman
  name: Oracle Essbase REST Application Configuration API
  slug: postman-oracle-essbase-application-configuration-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Applications API
  slug: postman-oracle-essbase-applications-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Connections API
  slug: postman-oracle-essbase-connections-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Databases API
  slug: postman-oracle-essbase-databases-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Dimensions API
  slug: postman-oracle-essbase-dimensions-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Files API
  slug: postman-oracle-essbase-files-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Filters API
  slug: postman-oracle-essbase-filters-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Groups API
  slug: postman-oracle-essbase-groups-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Jobs API
  slug: postman-oracle-essbase-jobs-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Locks API
  slug: postman-oracle-essbase-locks-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Partitions API
  slug: postman-oracle-essbase-partitions-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Reports API
  slug: postman-oracle-essbase-reports-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Roles API
  slug: postman-oracle-essbase-roles-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Scripts API
  slug: postman-oracle-essbase-scripts-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Server API
  slug: postman-oracle-essbase-server-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Sessions API
  slug: postman-oracle-essbase-sessions-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration User Session API
  slug: postman-oracle-essbase-user-session-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Users API
  slug: postman-oracle-essbase-users-api
- collection_type: postman
  name: Oracle Essbase REST Application Configuration Variables API
  slug: postman-oracle-essbase-variables-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration API
  slug: open-oracle-essbase-application-configuration-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Applications API
  slug: open-oracle-essbase-applications-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Connections API
  slug: open-oracle-essbase-connections-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Databases API
  slug: open-oracle-essbase-databases-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Dimensions API
  slug: open-oracle-essbase-dimensions-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Files API
  slug: open-oracle-essbase-files-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Filters API
  slug: open-oracle-essbase-filters-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Groups API
  slug: open-oracle-essbase-groups-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Jobs API
  slug: open-oracle-essbase-jobs-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Locks API
  slug: open-oracle-essbase-locks-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Partitions API
  slug: open-oracle-essbase-partitions-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Reports API
  slug: open-oracle-essbase-reports-api
- collection_type: open
  name: Oracle Essbase REST API
  slug: open-oracle-essbase-rest-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Roles API
  slug: open-oracle-essbase-roles-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Scripts API
  slug: open-oracle-essbase-scripts-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Server API
  slug: open-oracle-essbase-server-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Sessions API
  slug: open-oracle-essbase-sessions-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration User Session API
  slug: open-oracle-essbase-user-session-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Users API
  slug: open-oracle-essbase-users-api
- collection_type: open
  name: Oracle Essbase REST Application Configuration Variables API
  slug: open-oracle-essbase-variables-api
common:
- group: agent
  href: https://artifacts.apis.io/oracle-essbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/conventions/oracle-essbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oracle-essbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/rules/oracle-essbase-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-essbase-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/rules/oracle-essbase-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-essbase-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/json-ld/oracle-essbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oracle-essbase-context.jsonld
- group: design
  href: https://artifacts.apis.io/oracle-essbase/vocabulary/oracle-essbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-essbase-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/data-model/oracle-essbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-essbase-data-model.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/errors/oracle-essbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-essbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-essbase/conformance/oracle-essbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-essbase-conformance.yml
- group: other
  href: https://artifacts.apis.io/oracle-essbase/hosts/oracle-essbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-essbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/oracle-essbase/vendors/oracle-essbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-essbase-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-essbase/plans/oracle-essbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-essbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-essbase/rate-limits/oracle-essbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-essbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-essbase/finops/oracle-essbase-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-essbase-finops.yml
- group: other
  href: https://artifacts.apis.io/oracle-essbase/capabilities/oracle-essbase-capability-edges.yml
  title: Oracle Essbase Business Capability Map
  type: CapabilityMap
  url: capabilities/oracle-essbase-capability-edges.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-essbase/overview
- group: agent
  href: https://artifacts.apis.io/oracle-essbase/agentic-access/oracle-essbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-essbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-essbase/security/oracle-essbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-essbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-essbase/authentication/oracle-essbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-essbase-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/essst/what-is-oracle-essbase.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/database/other-databases/essbase/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/essoa/weblogic-authentication.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/proactivesupportepm/category/pse-essbase-on-premise
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle-quickstart/oci-essbase
- group: operate
  title: ''
  type: Community
  url: https://community.oracle.com/customerconnect/categories/oci-essbase
- group: company
  title: ''
  type: Website
  url: https://docs.oracle.com/en/database/other-databases/essbase/
- group: start
  title: ''
  type: Login
  url: https://www.oracle.com/cloud/sign-in.html
- group: start
  title: ''
  type: Signup
  url: https://www.oracle.com/cloud/free/
- group: other
  title: ''
  type: Licensing
  url: https://www.oracle.com/corporate/pricing/specialty-topics.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/essop/index.html
- group: commercial
  href: https://artifacts.apis.io/oracle-essbase/terms/oracle-essbase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-essbase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-essbase/eligibility/oracle-essbase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-essbase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-essbase/ai-preferences/oracle-essbase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-essbase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-essbase/data-license/oracle-essbase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-essbase-data-license.yml
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/tutorials.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oracle.com/en/database/other-databases/essbase/21/essrt/rest-endpoints.html
created: '2024-01-01'
description: Oracle Essbase is a multi-dimensional database management system that provides a multidimensional analytical platform for business intelligence applications, financial consolidation, planning, budgeting, and forecasting. Oracle publishes a 383-operation REST API (Swagger 2.0) for Essbase 21c, alongside Java API, MaxL scripting and a command line interface for automating application, database, calculation and security administration on self-managed and OCI-deployed Essbase servers.
finops:
- has_sources: true
  method: generated
  name: Oracle Essbase Finops
  primary_unit: ''
  service_category: Analytics
  slug: oracle-essbase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-essbase.png
json_schemas:
- name: AboutInfo
  property_count: 3
  slug: oracle-essbase-aboutinfo
- name: Oracle Essbase Application
  property_count: 18
  slug: oracle-essbase-application
- name: ApplicationList
  property_count: 7
  slug: oracle-essbase-applicationlist
- name: AttributeOutlineSettings
  property_count: 13
  slug: oracle-essbase-attribute-outline-settings
- name: Oracle Essbase Connection
  property_count: 10
  slug: oracle-essbase-connection
- name: ConnectionInput
  property_count: 8
  slug: oracle-essbase-connectioninput
- name: CreateApplication
  property_count: 9
  slug: oracle-essbase-createapplication
- name: Oracle Essbase Database
  property_count: 16
  slug: oracle-essbase-database
- name: DatabaseList
  property_count: 6
  slug: oracle-essbase-databaselist
- name: Datasource
  property_count: 20
  slug: oracle-essbase-datasource
- name: Oracle Essbase Dimension
  property_count: 5
  slug: oracle-essbase-dimension
- name: DrillthroughBean
  property_count: 10
  slug: oracle-essbase-drillthrough-bean
- name: Error
  property_count: 3
  slug: oracle-essbase-error
- name: FileItem
  property_count: 4
  slug: oracle-essbase-fileitem
- name: FileList
  property_count: 7
  slug: oracle-essbase-filelist
- name: Oracle Essbase Filter
  property_count: 4
  slug: oracle-essbase-filter
- name: FilterInput
  property_count: 3
  slug: oracle-essbase-filterinput
- name: FilterList
  property_count: 1
  slug: oracle-essbase-filterlist
- name: FilterRow
  property_count: 2
  slug: oracle-essbase-filterrow
- name: Group
  property_count: 6
  slug: oracle-essbase-group
- name: GroupInput
  property_count: 4
  slug: oracle-essbase-groupinput
- name: GroupList
  property_count: 6
  slug: oracle-essbase-grouplist
- name: Oracle Essbase Job
  property_count: 13
  slug: oracle-essbase-job
- name: JobInput
  property_count: 4
  slug: oracle-essbase-jobinput
- name: JobList
  property_count: 6
  slug: oracle-essbase-joblist
- name: JobParameters
  property_count: 33
  slug: oracle-essbase-jobparameters
- name: JobRecord
  property_count: 13
  slug: oracle-essbase-jobrecord
- name: Link
  property_count: 4
  slug: oracle-essbase-link
- name: Lock
  property_count: 5
  slug: oracle-essbase-lock
- name: MemberBean
  property_count: 19
  slug: oracle-essbase-member-bean
- name: RuntimeSubstitutionVariable
  property_count: 6
  slug: oracle-essbase-runtimesubstitutionvariable
- name: Oracle Essbase Script
  property_count: 5
  slug: oracle-essbase-script
- name: ScriptInput
  property_count: 2
  slug: oracle-essbase-scriptinput
- name: ScriptList
  property_count: 1
  slug: oracle-essbase-scriptlist
- name: Oracle Essbase Session
  property_count: 10
  slug: oracle-essbase-session
- name: StorageStatistics
  property_count: 23
  slug: oracle-essbase-storage-statistics
- name: Oracle Essbase User
  property_count: 8
  slug: oracle-essbase-user
- name: UserInput
  property_count: 6
  slug: oracle-essbase-userinput
- name: UserList
  property_count: 6
  slug: oracle-essbase-userlist
- name: Variable
  property_count: 2
  slug: oracle-essbase-variable
- name: VariablesSetting
  property_count: 2
  slug: oracle-essbase-variablessetting
json_structures:
- name: Oracle Essbase Structure
  property_count: 0
  slug: oracle-essbase-structure
jsonld:
- class_count: 0
  name: Oracle Essbase Context
  property_count: 13
  slug: oracle-essbase-context
layout: provider
modified: '2026-11-25'
name: Oracle Essbase
nav: Providers
network: true
overview: 'Oracle Essbase publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Application Configuration API, Applications API, Connections API, and 61 more. Tagged areas include Analytics, Budgeting, Business Intelligence, Financial Consolidation, and Multi-Dimensional Database.


  The Oracle Essbase catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Oracle Essbase''s developer surface includes authentication, developer portal, getting-started guide, documentation, engineering blog, support, signup flow, and 35 more developer resources.'
plans:
- name: Oracle Essbase Plans Pricing
  plan_count: 2
  slug: oracle-essbase-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Oracle Essbase Rate Limits
  slug: oracle-essbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Oracle Essbase — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: oracle-essbase-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Oracle Essbase API Rules
  rule_count: 67
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 23
  slug: oracle-essbase-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 50.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.3
  coverage:
    artifact_dirs: 41
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 58.7
    discoverability: 57.1
    operational_transparency: 38.1
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 61
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/oracle-essbase/oracle-essbase-2026-06-20T191127.png
security:
- kind: authentication
  name: Oracle Essbase Authentication
  slug: oracle-essbase-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Oracle Essbase Domain Security
  slug: oracle-essbase-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: manage-essbase-applications
  slug: oracle-essbase-manage-applications
- name: run-essbase-job
  slug: oracle-essbase-run-essbase-job
slug: oracle-essbase
tags:
- Analytics
- Budgeting
- Business Intelligence
- Financial Consolidation
- Multi-Dimensional Database
- OLAP
- Planning
website: https://docs.oracle.com/en/database/other-databases/essbase/
---
