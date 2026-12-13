---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 148
  human_in_the_loop: 5
  name: Oracle Database Agentic Access
  operation_count: 407
  slug: oracle-database-agentic-access
  summary_line: 407 operations · 148 acting · 5 human-in-the-loop
api_count: 3
apis:
- description: MongoDB-compatible API for Oracle Database.
  name: Oracle Database API for MongoDB
  slug: oracle-database-api-for-mongodb
- description: Java Database Connectivity API for Oracle Database.
  name: Oracle Database JDBC
  slug: oracle-database-jdbc
- description: C/C++ API for Oracle Database access.
  name: Oracle Call Interface (OCI)
  slug: oracle-call-interface-oci
- description: RESTful services for Oracle SQL Developer.
  name: Oracle SQL Developer REST API
  slug: oracle-sql-developer-rest-api
- description: Kafka-compatible event streaming and message queuing built into Oracle Database.
  name: Oracle Transactional Event Queues (TxEventQ)
  slug: oracle-transactional-event-queues-txeventq
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Oracle APEX workspace and application management
  name: Oracle Database APEX API
  slug: oracle-database-apex-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage Oracle Autonomous Database instances
  name: Oracle Database Autonomous Databases API
  slug: oracle-database-autonomous-databases-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage database backups
  name: Oracle Database Backups API
  slug: oracle-database-backups-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Bulk insert, delete, and update operations
  name: Oracle Database Bulk Operations API
  slug: oracle-database-bulk-operations-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Collection management operations (create, list, delete)
  name: Oracle Database Collections API
  slug: oracle-database-collections-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Database tables, views, columns, indexes, and object metadata
  name: Oracle Database Data Dictionary API
  slug: oracle-database-data-dictionary-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: High-speed data and metadata export/import operations
  name: Oracle Database Data Pump API
  slug: oracle-database-data-pump-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage Oracle Database Home directories
  name: Oracle Database Homes API
  slug: oracle-database-database-homes-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage databases within DB Systems
  name: Oracle Database Databases API
  slug: oracle-database-databases-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage Oracle Database Cloud Service DB Systems
  name: Oracle Database DB Systems API
  slug: oracle-database-db-systems-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Document CRUD operations (get, insert, update, delete)
  name: Oracle Database Documents API
  slug: oracle-database-documents-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Core database instance status, version, and configuration services
  name: Oracle Database General API
  slug: oracle-database-general-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Collection index management
  name: Oracle Database Indexes API
  slug: oracle-database-indexes-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Collection metadata and catalog operations
  name: Oracle Database Metadata API
  slug: oracle-database-metadata-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Database session monitoring, locks, alerts, and wait metrics
  name: Oracle Database Monitoring API
  slug: oracle-database-monitoring-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Open Service Broker API compliant service provisioning
  name: Oracle Database Open Service Broker API
  slug: oracle-database-open-service-broker-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: PDB snapshot carousel management
  name: Oracle Database PDB Snapshots API
  slug: oracle-database-pdb-snapshots-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: SQL performance analysis, execution plans, and active session history
  name: Oracle Database Performance API
  slug: oracle-database-performance-api
- baseURL_template: https://{host}:{port}/ords/{schema}/soda/{version}
  baseurl_source: spec_template
  description: Query by Example (QBE) and filter operations
  name: Oracle Database Queries API
  slug: oracle-database-queries-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Knowledge graph management using W3C RDF, OWL, and SPARQL standards
  name: Oracle Database RDF Graph API
  slug: oracle-database-rdf-graph-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Custom REST API module, handler, and OAuth management
  name: Oracle Database REST Services API
  slug: oracle-database-rest-services-api
- baseURL_template: https://{host}:{port}/ords
  baseurl_source: spec_template
  description: Oracle Scheduler job management
  name: Oracle Database Scheduler API
  slug: oracle-database-scheduler-api
- description: 'ORDS Database API services for loading, manipulating and analyzing data: data load jobs, cloud storage links, credentials and table surveys.'
  name: Oracle Database Data Tools API
  slug: oracle-database-data-tools-api
- description: 'ORDS Database API services for the Oracle Database installation: Oracle Homes, databases in a home, DBCA jobs and DBCA templates. Available on Unix-based operating systems only.'
  name: Oracle Database Environment API
  slug: oracle-database-environment-api
- description: Services related to Oracle APEX. The product must be installed in the Oracle database that ORDS is configured to use.
  name: Oracle Database Oracle APEX API
  slug: oracle-database-oracle-apex-api
- description: Services related to Oracle Transactional Event Queues.
  name: Oracle Database Oracle Transactional Event Queues API
  slug: oracle-database-oracle-transactional-event-queues-api
- description: Custom Oracle REST Data Services built with SQL & PL/SQL.
  name: Oracle Database ORDS REST Services API
  slug: oracle-database-ords-rest-services-api
- description: Services related to managing pluggable databases in an Oracle multitenant database instance.
  name: Oracle Database Pluggable Database Lifecycle Management API
  slug: oracle-database-pluggable-database-lifecycle-management-api
- description: The operations from the Vector Database/Inference Operations category.
  name: Oracle Database Vector Database/Inference Operations API
  slug: oracle-database-vector-database-inference-operations-api
- description: The operations from the Vector Database/Models category.
  name: Oracle Database Vector Database/Models API
  slug: oracle-database-vector-database-models-api
- description: The operations from the Vector Database/Summary category.
  name: Oracle Database Vector Database/Summary API
  slug: oracle-database-vector-database-summary-api
- description: The operations from the Vector Database/Vector Indexes category.
  name: Oracle Database Vector Database/Vector Indexes API
  slug: oracle-database-vector-database-vector-indexes-api
- description: The operations from the Vector Database/Vector Operations category.
  name: Oracle Database Vector Database/Vector Operations API
  slug: oracle-database-vector-database-vector-operations-api
- description: The operations from the Vector Database/Vector Search category.
  name: Oracle Database Vector Database/Vector Search API
  slug: oracle-database-vector-database-vector-search-api
- description: The operations from the Vector Database/Vector Tables category.
  name: Oracle Database Vector Database/Vector Tables API
  slug: oracle-database-vector-database-vector-tables-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage Data Guard associations for high availability
  name: Oracle Database Data Guard API
  slug: oracle-database-data-guard-api
- baseURL_template: https://database.{region}.oraclecloud.com/20160918
  baseurl_source: spec_template
  description: Manage pluggable databases in multitenant architecture
  name: Oracle Database Pluggable Databases API
  slug: oracle-database-pluggable-databases-api
artifact_total: 276
asyncapis:
- description: Oracle Transactional Event Queues provide Kafka-compatible event streaming and message queuing capabilities built into Oracle Database. TxEventQ enables event-driven architectures with transactional g
  name: Oracle Transactional Event Queues (TxEventQ) API
  slug: oracle-database-txeventq-asyncapi
collections:
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX API
  slug: postman-oracle-database-apex-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Autonomous Databases API
  slug: postman-oracle-database-autonomous-databases-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Backups API
  slug: postman-oracle-database-backups-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Bulk Operations API
  slug: postman-oracle-database-bulk-operations-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Collections API
  slug: postman-oracle-database-collections-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Dictionary API
  slug: postman-oracle-database-data-dictionary-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Guard API
  slug: postman-oracle-database-data-guard-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Pump API
  slug: postman-oracle-database-data-pump-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Database Homes API
  slug: postman-oracle-database-database-homes-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Databases API
  slug: postman-oracle-database-databases-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX DB Systems API
  slug: postman-oracle-database-db-systems-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Documents API
  slug: postman-oracle-database-documents-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX General API
  slug: postman-oracle-database-general-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Indexes API
  slug: postman-oracle-database-indexes-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Metadata API
  slug: postman-oracle-database-metadata-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Monitoring API
  slug: postman-oracle-database-monitoring-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Open Service Broker API
  slug: postman-oracle-database-open-service-broker-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX PDB Snapshots API
  slug: postman-oracle-database-pdb-snapshots-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Performance API
  slug: postman-oracle-database-performance-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Pluggable Databases API
  slug: postman-oracle-database-pluggable-databases-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Queries API
  slug: postman-oracle-database-queries-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX RDF Graph API
  slug: postman-oracle-database-rdf-graph-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX REST Services API
  slug: postman-oracle-database-rest-services-api
- collection_type: postman
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Scheduler API
  slug: postman-oracle-database-scheduler-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX API
  slug: open-oracle-database-apex-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Autonomous Databases API
  slug: open-oracle-database-autonomous-databases-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Backups API
  slug: open-oracle-database-backups-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Bulk Operations API
  slug: open-oracle-database-bulk-operations-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Collections API
  slug: open-oracle-database-collections-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Dictionary API
  slug: open-oracle-database-data-dictionary-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Guard API
  slug: open-oracle-database-data-guard-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Data Pump API
  slug: open-oracle-database-data-pump-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Database Homes API
  slug: open-oracle-database-database-homes-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Databases API
  slug: open-oracle-database-databases-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX DB Systems API
  slug: open-oracle-database-db-systems-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Documents API
  slug: open-oracle-database-documents-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX General API
  slug: open-oracle-database-general-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Indexes API
  slug: open-oracle-database-indexes-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Metadata API
  slug: open-oracle-database-metadata-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Monitoring API
  slug: open-oracle-database-monitoring-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database API
  slug: open-oracle-database-oci
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Open Service Broker API
  slug: open-oracle-database-open-service-broker-api
- collection_type: open
  name: Oracle Database Oracle REST Data Services (ORDS) API
  slug: open-oracle-database-ords
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX PDB Snapshots API
  slug: open-oracle-database-pdb-snapshots-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Performance API
  slug: open-oracle-database-performance-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Pluggable Databases API
  slug: open-oracle-database-pluggable-databases-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Queries API
  slug: open-oracle-database-queries-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX RDF Graph API
  slug: open-oracle-database-rdf-graph-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX REST Services API
  slug: open-oracle-database-rest-services-api
- collection_type: open
  name: Oracle Database Oracle Cloud Infrastructure Database APEX Scheduler API
  slug: open-oracle-database-scheduler-api
- collection_type: open
  name: Oracle Database Oracle SODA (Simple Oracle Document Access) REST API
  slug: open-oracle-database-soda
common:
- group: design
  href: https://artifacts.apis.io/oracle-database/rules/oracle-database-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-database-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/rules/oracle-database-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-database-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/rules/oracle-database-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/oracle-database-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/vocabulary/oracle-database-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oracle-database-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oracle-database/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/data-model/oracle-database-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oracle-database-data-model.yml
- group: build
  href: https://artifacts.apis.io/oracle-database/cli/oracle-database-cli.yml
  title: ''
  type: CLI
  url: cli/oracle-database-cli.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/conventions/oracle-database-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oracle-database-conventions.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/conventions/oracle-database-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oracle-database-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oracle-database/security/oracle-database-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oracle-database-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/lifecycle/oracle-database-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oracle-database-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/errors/oracle-database-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oracle-database-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oracle-database/conformance/oracle-database-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oracle-database-conformance.yml
- group: build
  href: https://artifacts.apis.io/oracle-database/mcp/oracle-database-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/oracle-database-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/oracle-database/mcp/oracle-database-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oracle-database-mcp.yml
- group: other
  href: https://artifacts.apis.io/oracle-database/hosts/oracle-database-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oracle-database-hosts.yml
- group: build
  href: https://artifacts.apis.io/oracle-database/integrations/oracle-database-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/oracle-database-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oracle-database/vendors/oracle-database-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oracle-database-vendors.yml
- group: build
  href: https://artifacts.apis.io/oracle-database/packages/oracle-database-packages.yml
  title: ''
  type: Packages
  url: packages/oracle-database-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.oracle.com/human-capital-management/taleo/signin/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.oracle.com/health/whats-new/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oracle.com/iaas/Content/General/Reference/docconventions.htm
- group: commercial
  href: https://artifacts.apis.io/oracle-database/plans/oracle-database-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oracle-database-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oracle-database/rate-limits/oracle-database-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oracle-database-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-database/finops/oracle-database-finops.yml
  title: ''
  type: FinOps
  url: finops/oracle-database-finops.yml
- group: other
  href: https://artifacts.apis.io/oracle-database/capabilities/oracle-database-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/oracle-database-capability-edges.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-database/overview
- group: agent
  href: https://artifacts.apis.io/oracle-database/agentic-access/oracle-database-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oracle-database-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oracle-database/security/oracle-database-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oracle-database-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oracle-database/authentication/oracle-database-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oracle-database-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/oracleautonomousdatabase
- group: start
  title: ''
  type: Portal
  url: https://www.oracle.com/database/technologies/application-development.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/database/oracle/oracle-database/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.oracle.com/database/free/get-started/
- group: operate
  title: ''
  type: Support
  url: https://www.oracle.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/database/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/database/
- group: start
  title: ''
  type: Console
  url: https://cloud.oracle.com/
- group: start
  title: ''
  type: Signup
  url: https://signup.cloud.oracle.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: operate
  title: ''
  type: Community
  url: https://forums.oracle.com/ords/apexds/domain/dev-community
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/oracle
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/Oracle
- group: commercial
  href: https://artifacts.apis.io/oracle-database/terms/oracle-database-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oracle-database-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oracle-database/privacy/oracle-database-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oracle-database-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oracle-database/eligibility/oracle-database-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oracle-database-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oracle-database/ai-preferences/oracle-database-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oracle-database-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oracle-database/data-license/oracle-database-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oracle-database-data-license.yml
created: '2024-01-20'
description: APIs and interfaces for Oracle Database management, querying, and administration.
finops:
- has_sources: true
  method: generated
  name: Oracle Database Finops
  primary_unit: ''
  service_category: Database
  slug: oracle-database-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oracle-database.png
json_schemas:
- name: ActiveSessionHistoryList
  property_count: 1
  slug: oracle-database-activesessionhistorylist
- name: ActiveSessionWaitList
  property_count: 1
  slug: oracle-database-activesessionwaitlist
- name: AddDataGuardDatabaseRequest
  property_count: 2
  slug: oracle-database-adddataguarddatabaserequest
- name: AlertList
  property_count: 1
  slug: oracle-database-alertlist
- name: AlertSummaryList
  property_count: 1
  slug: oracle-database-alertsummarylist
- name: APEXApplicationList
  property_count: 1
  slug: oracle-database-apexapplicationlist
- name: APEXApplicationRequest
  property_count: 2
  slug: oracle-database-apexapplicationrequest
- name: APEXApplicationsItem
  property_count: 11
  slug: oracle-database-apexapplications-item
- name: APEXDatasets
  property_count: 6
  slug: oracle-database-apexdatasets
- name: APEXOverview
  property_count: 3
  slug: oracle-database-apexoverview
- name: APEXUsageStatistics
  property_count: 6
  slug: oracle-database-apexusage-statistics
- name: APEXWorkspace
  property_count: 3
  slug: oracle-database-apexworkspace
- name: APEXWorkspaceList
  property_count: 1
  slug: oracle-database-apexworkspacelist
- name: Oracle Autonomous Database
  property_count: 27
  slug: oracle-database-autonomous-database
- name: AutonomousDatabase
  property_count: 20
  slug: oracle-database-autonomousdatabase
- name: AutonomousDatabaseBackup
  property_count: 9
  slug: oracle-database-autonomousdatabasebackup
- name: AutonomousDatabaseBackupSummary
  property_count: 7
  slug: oracle-database-autonomousdatabasebackupsummary
- name: AutonomousDatabaseSummary
  property_count: 10
  slug: oracle-database-autonomousdatabasesummary
- name: AutoRESTRequest
  property_count: 4
  slug: oracle-database-autorestrequest
- name: AutoSnapshotConfig
  property_count: 3
  slug: oracle-database-autosnapshotconfig
- name: Backup
  property_count: 8
  slug: oracle-database-backup
- name: BackupSummary
  property_count: 6
  slug: oracle-database-backupsummary
- name: BulkDeleteResponse
  property_count: 2
  slug: oracle-database-bulkdeleteresponse
- name: BulkInsertResponse
  property_count: 2
  slug: oracle-database-bulkinsertresponse
- name: BulkUpdateRequest
  property_count: 1
  slug: oracle-database-bulkupdaterequest
- name: BulkUpdateResponse
  property_count: 2
  slug: oracle-database-bulkupdateresponse
- name: CatalogResponse
  property_count: 2
  slug: oracle-database-catalogresponse
- name: cloud-storage-links
  property_count: 1
  slug: oracle-database-cloud-storage-links
- name: Oracle SODA Collection
  property_count: 3
  slug: oracle-database-collection
- name: CollectionList
  property_count: 2
  slug: oracle-database-collectionlist
- name: CollectionMetadata
  property_count: 5
  slug: oracle-database-collectionmetadata
- name: CollectionSchema
  property_count: 4
  slug: oracle-database-collectionschema
- name: ColumnList
  property_count: 1
  slug: oracle-database-columnlist
- name: ColumnMetadata
  property_count: 7
  slug: oracle-database-columnmetadata
- name: ComponentList
  property_count: 1
  slug: oracle-database-componentlist
- name: CreateAutonomousDatabaseBackupDetails
  property_count: 4
  slug: oracle-database-createautonomousdatabasebackupdetails
- name: CreateAutonomousDatabaseDetails
  property_count: 13
  slug: oracle-database-createautonomousdatabasedetails
- name: CreateBackupDetails
  property_count: 2
  slug: oracle-database-createbackupdetails
- name: CreateDatabaseDetails
  property_count: 6
  slug: oracle-database-createdatabasedetails
- name: CreateDataGuardConfigRequest
  property_count: 2
  slug: oracle-database-createdataguardconfigrequest
- name: CreateDbHomeDetails
  property_count: 3
  slug: oracle-database-createdbhomedetails
- name: CreateOAuthClientRequest
  property_count: 4
  slug: oracle-database-createoauthclientrequest
- name: CreatePDBRequest
  property_count: 5
  slug: oracle-database-createpdbrequest
- name: CreatePluggableDatabaseDetails
  property_count: 5
  slug: oracle-database-createpluggabledatabasedetails
- name: CreatePrivilegeRequest
  property_count: 4
  slug: oracle-database-createprivilegerequest
- name: CreateRESTHandlerRequest
  property_count: 3
  slug: oracle-database-createresthandlerrequest
- name: CreateRESTModuleRequest
  property_count: 4
  slug: oracle-database-createrestmodulerequest
- name: CreateRoleRequest
  property_count: 2
  slug: oracle-database-createrolerequest
- name: DatabasePluggableSnapshotWithFileItem
  property_count: 11
  slug: oracle-database-database-pluggable-snapshot-with-file-item
- name: DatabasePluggableSnapshots
  property_count: 6
  slug: oracle-database-database-pluggable-snapshots
- name: Database
  property_count: 11
  slug: oracle-database-database
- name: DatabaseLink
  property_count: 5
  slug: oracle-database-databaselink
- name: DatabaseLinkList
  property_count: 1
  slug: oracle-database-databaselinklist
- name: DatabaseParameter
  property_count: 7
  slug: oracle-database-databaseparameter
- name: DatabaseStatus
  property_count: 5
  slug: oracle-database-databasestatus
- name: DatabaseSummary
  property_count: 6
  slug: oracle-database-databasesummary
- name: DatabaseVersion
  property_count: 3
  slug: oracle-database-databaseversion
- name: DatafileList
  property_count: 1
  slug: oracle-database-datafilelist
- name: DataGuardAssociationSummary
  property_count: 11
  slug: oracle-database-dataguardassociationsummary
- name: DataGuardConfiguration
  property_count: 4
  slug: oracle-database-dataguardconfiguration
- name: DataGuardDatabase
  property_count: 5
  slug: oracle-database-dataguarddatabase
- name: DataGuardDatabaseList
  property_count: 1
  slug: oracle-database-dataguarddatabaselist
- name: DataPumpExportRequest
  property_count: 6
  slug: oracle-database-datapumpexportrequest
- name: DataPumpImportRequest
  property_count: 5
  slug: oracle-database-datapumpimportrequest
- name: DataPumpJob
  property_count: 7
  slug: oracle-database-datapumpjob
- name: DataPumpJobList
  property_count: 1
  slug: oracle-database-datapumpjoblist
- name: DatasetItem
  property_count: 10
  slug: oracle-database-dataset-item
- name: DbHome
  property_count: 7
  slug: oracle-database-dbhome
- name: DbHomeSummary
  property_count: 5
  slug: oracle-database-dbhomesummary
- name: DbSystem
  property_count: 18
  slug: oracle-database-dbsystem
- name: DbSystemSummary
  property_count: 8
  slug: oracle-database-dbsystemsummary
- name: Document
  property_count: 7
  slug: oracle-database-document
- name: Oracle SODA Document
  property_count: 7
  slug: oracle-database-document
- name: DocumentList
  property_count: 7
  slug: oracle-database-documentlist
- name: DocumentMetadata
  property_count: 4
  slug: oracle-database-documentmetadata
- name: EnvironmentDatabasesItem
  property_count: 3
  slug: oracle-database-environment-databases-item
- name: EnvironmentDatabases
  property_count: 6
  slug: oracle-database-environment-databases
- name: EnvironmentDbcaJobsItem
  property_count: 8
  slug: oracle-database-environment-dbca-jobs-item
- name: EnvironmentDbcaJobs
  property_count: 6
  slug: oracle-database-environment-dbca-jobs
- name: EnvironmentDbcaTemplates
  property_count: 2
  slug: oracle-database-environment-dbca-templates
- name: EnvironmentHomes
  property_count: 6
  slug: oracle-database-environment-homes
- name: Error
  property_count: 2
  slug: oracle-database-error
- name: Oracle Transactional Event Queue Message
  property_count: 8
  slug: oracle-database-event-message
- name: ExecutionPlan
  property_count: 3
  slug: oracle-database-executionplan
- name: FeatureUsageList
  property_count: 1
  slug: oracle-database-featureusagelist
- name: ForeignKeyList
  property_count: 1
  slug: oracle-database-foreignkeylist
- name: FunctionList
  property_count: 1
  slug: oracle-database-functionlist
- name: FunctionMetadata
  property_count: 5
  slug: oracle-database-functionmetadata
- name: GenerateAutonomousDatabaseWalletDetails
  property_count: 2
  slug: oracle-database-generateautonomousdatabasewalletdetails
- name: IndexList
  property_count: 1
  slug: oracle-database-indexlist
- name: IndexMetadata
  property_count: 6
  slug: oracle-database-indexmetadata
- name: IndexSpecification
  property_count: 6
  slug: oracle-database-indexspecification
- name: InsertResponse
  property_count: 2
  slug: oracle-database-insertresponse
- name: ItemsCollection
  property_count: 6
  slug: oracle-database-items-collection
- name: JsonPatchOperation
  property_count: 4
  slug: oracle-database-jsonpatchoperation
- name: LaunchDbSystemDetails
  property_count: 14
  slug: oracle-database-launchdbsystemdetails
- name: Link
  property_count: 2
  slug: oracle-database-link
- name: live-table-feeds
  property_count: 1
  slug: oracle-database-live-table-feeds
- name: ModelItem
  property_count: 5
  slug: oracle-database-model-item
- name: ModelsCollection
  property_count: 6
  slug: oracle-database-models-collection
- name: OAuthClientList
  property_count: 1
  slug: oracle-database-oauthclientlist
- name: ORDSPropertyList
  property_count: 1
  slug: oracle-database-ordspropertylist
- name: ORDSPropertyValue
  property_count: 1
  slug: oracle-database-ordspropertyvalue
- name: PaginatedResponse
  property_count: 6
  slug: oracle-database-paginatedresponse
- name: ParameterList
  property_count: 1
  slug: oracle-database-parameterlist
- name: PDB
  property_count: 6
  slug: oracle-database-pdb
- name: PDBList
  property_count: 1
  slug: oracle-database-pdblist
- name: Oracle Pluggable Database
  property_count: 14
  slug: oracle-database-pluggable-database
- name: PluggableDatabase
  property_count: 8
  slug: oracle-database-pluggabledatabase
- name: PluggableDatabaseSummary
  property_count: 6
  slug: oracle-database-pluggabledatabasesummary
- name: ProvisionRequest
  property_count: 3
  slug: oracle-database-provisionrequest
- name: QBEFilter
  property_count: 0
  slug: oracle-database-qbefilter
- name: RDFModelList
  property_count: 1
  slug: oracle-database-rdfmodellist
- name: RDFNetwork
  property_count: 2
  slug: oracle-database-rdfnetwork
- name: RDFNetworkList
  property_count: 1
  slug: oracle-database-rdfnetworklist
- name: ResourceItem
  property_count: 1
  slug: oracle-database-resource-item
- name: RestClientCollectionItem
  property_count: 29
  slug: oracle-database-rest-client-collection-item
- name: RestClientSecretItem
  property_count: 5
  slug: oracle-database-rest-client-secret-item
- name: RESTHandlerList
  property_count: 1
  slug: oracle-database-resthandlerlist
- name: RESTModule
  property_count: 5
  slug: oracle-database-restmodule
- name: RESTModuleList
  property_count: 1
  slug: oracle-database-restmodulelist
- name: SchedulerJob
  property_count: 8
  slug: oracle-database-schedulerjob
- name: SchedulerJobList
  property_count: 1
  slug: oracle-database-schedulerjoblist
- name: ServiceCatalog
  property_count: 1
  slug: oracle-database-servicecatalog
- name: SessionDetail
  property_count: 10
  slug: oracle-database-sessiondetail
- name: SessionlessTransaction
  property_count: 1
  slug: oracle-database-sessionlesstransaction
- name: SessionLimitList
  property_count: 1
  slug: oracle-database-sessionlimitlist
- name: SessionList
  property_count: 1
  slug: oracle-database-sessionlist
- name: SessionLockList
  property_count: 1
  slug: oracle-database-sessionlocklist
- name: Snapshot
  property_count: 4
  slug: oracle-database-snapshot
- name: SnapshotList
  property_count: 1
  slug: oracle-database-snapshotlist
- name: SnapshotMode
  property_count: 1
  slug: oracle-database-snapshotmode
- name: SPARQLResults
  property_count: 2
  slug: oracle-database-sparqlresults
- name: SQLHistoryList
  property_count: 1
  slug: oracle-database-sqlhistorylist
- name: SQLStatementDetail
  property_count: 8
  slug: oracle-database-sqlstatementdetail
- name: SQLStatementList
  property_count: 1
  slug: oracle-database-sqlstatementlist
- name: SQLText
  property_count: 2
  slug: oracle-database-sqltext
- name: StorageInfo
  property_count: 3
  slug: oracle-database-storageinfo
- name: SummaryItem
  property_count: 3
  slug: oracle-database-summary-item
- name: Oracle Database Table
  property_count: 14
  slug: oracle-database-table
- name: TableList
  property_count: 1
  slug: oracle-database-tablelist
- name: TableMetadata
  property_count: 7
  slug: oracle-database-tablemetadata
- name: Tablespace
  property_count: 7
  slug: oracle-database-tablespace
- name: TablespaceList
  property_count: 1
  slug: oracle-database-tablespacelist
- name: UpdateAutonomousDatabaseDetails
  property_count: 7
  slug: oracle-database-updateautonomousdatabasedetails
- name: UpdateDatabaseDetails
  property_count: 2
  slug: oracle-database-updatedatabasedetails
- name: UpdateDataGuardConfigRequest
  property_count: 2
  slug: oracle-database-updatedataguardconfigrequest
- name: UpdateDataGuardDatabaseRequest
  property_count: 1
  slug: oracle-database-updatedataguarddatabaserequest
- name: UpdateDbSystemDetails
  property_count: 5
  slug: oracle-database-updatedbsystemdetails
- name: UpdatePDBRequest
  property_count: 2
  slug: oracle-database-updatepdbrequest
- name: UpdatePluggableDatabaseDetails
  property_count: 2
  slug: oracle-database-updatepluggabledatabasedetails
- name: UserList
  property_count: 1
  slug: oracle-database-userlist
- name: VecDBJobCollection
  property_count: 6
  slug: oracle-database-vec-dbjob-collection
- name: VecDBJobItem
  property_count: 7
  slug: oracle-database-vec-dbjob-item
- name: VecDBJobLogItem
  property_count: 8
  slug: oracle-database-vec-dbjob-log-item
- name: VecDBSearchItem
  property_count: 4
  slug: oracle-database-vec-dbsearch-item
- name: VecDBTableCollection
  property_count: 6
  slug: oracle-database-vec-dbtable-collection
- name: VecDBTableNoLinks
  property_count: 14
  slug: oracle-database-vec-dbtable-no-links
- name: VecDBVectorVectorCollection
  property_count: 4
  slug: oracle-database-vec-dbvector-vector-collection
- name: VectorDebugFlags
  property_count: 18
  slug: oracle-database-vector-debug-flags
- name: VectorEmbedRequest
  property_count: 3
  slug: oracle-database-vector-embed-request
- name: VectorEmbedResponse
  property_count: 1
  slug: oracle-database-vector-embed-response
- name: VectorIndexParams
  property_count: 5
  slug: oracle-database-vector-index-params
- name: VectorRerankRequest
  property_count: 5
  slug: oracle-database-vector-rerank-request
- name: VectorRerankResponse
  property_count: 0
  slug: oracle-database-vector-rerank-response
- name: WaitClassMetricList
  property_count: 1
  slug: oracle-database-waitclassmetriclist
- name: WaitClassTotalList
  property_count: 1
  slug: oracle-database-waitclasstotallist
json_structures:
- name: Oracle Database Structure
  property_count: 0
  slug: oracle-database-structure
jsonld:
- class_count: 12
  name: Oracle Database Context
  property_count: 30
  slug: oracle-database-context
layout: provider
mcp_servers:
- description: MCP server; 5 tools listed.
  name: Oracle SQLcl MCP Server
  slug: oracle-sqlcl-mcp-server
modified: '2026-09-16'
name: Oracle Database
nav: Providers
network: true
overview: 'Oracle Database publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Oracle Transactional Event Queues (TxEventQ), APEX API, Autonomous Databases API, and 39 more. Tagged areas include Cloud, Database, Enterprise, Oracle, and REST API.


  The Oracle Database catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Oracle Database''s developer surface includes CLI, pricing, changelog, API reference, authentication, developer portal, documentation, and 48 more developer resources.'
plans:
- name: Oracle Database Plans Pricing
  plan_count: 6
  slug: oracle-database-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: Oracle Database Rate Limits
  slug: oracle-database-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Oracle Database — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: oracle-database-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Oracle Database — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: oracle-database-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Oracle Database API Rules
  rule_count: 66
  severity_counts:
    error: 42
    hint: 0
    info: 10
    warn: 14
  slug: oracle-database-rules
scopes:
- name: Oracle Database Scopes
  scope_count: 0
  slug: oracle-database-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.3
  coverage:
    artifact_dirs: 45
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.2
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 75.0
    discoverability: 45.0
    operational_transparency: 54.8
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 35.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/oracle-database/oracle-database-2026-06-20T191126.png
security:
- kind: authentication
  name: Oracle Database Authentication
  slug: oracle-database-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Oracle Database Domain Security
  slug: oracle-database-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oracle Database Vulnerability Disclosure
  slug: oracle-database-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: oracle-database-autonomous-database-lifecycle
  slug: oracle-database-autonomous-database-lifecycle
slug: oracle-database
tags:
- Cloud
- Database
- Enterprise
- Oracle
- REST API
- SQL
website: https://www.oracle.com/database/
---
