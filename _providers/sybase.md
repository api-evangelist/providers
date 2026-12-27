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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Sybase Agentic Access
  operation_count: 16
  slug: sybase-agentic-access
  summary_line: 16 operations · 4 acting
api_count: 1
apis:
- description: APIs for Sybase mobile application development and management.
  name: SAP Mobile Platform API
  slug: sap-mobile-platform-api
- description: SAP SQL Anywhere includes a built-in HTTP web server that exposes database objects as OData and REST web services. Developers can create SERVICE objects that transform SQL query results into XML, HTML
  name: SAP SQL Anywhere HTTP Web Services
  slug: sap-sql-anywhere-http-web-services
- description: The SDK for SAP Adaptive Server Enterprise is a set of libraries and utilities for developing client applications. It includes SAP Open Client for C-language applications, Embedded SQL precompilers fo
  name: SDK for SAP ASE
  slug: sdk-for-sap-ase
- description: SAP Replication Server provides real-time data replication between SAP ASE databases and heterogeneous data sources. It uses Replication Command Language (RCL) to manage replication definitions, publi
  name: SAP Replication Server
  slug: sap-replication-server
- description: SAP ASE Cockpit is a web-based administration and management console for SAP Adaptive Server Enterprise. It provides monitoring, configuration, and management capabilities for ASE servers through a br
  name: SAP ASE Cockpit
  slug: sap-ase-cockpit
- baseURL: https://{server}:{port}/ase/v1
  baseurl_source: declared
  description: Operations for managing database backup and recovery operations including scheduling and status monitoring.
  name: Sybase Backups API
  phrasing_intents:
  - id: listBackups
    intent: List backup history for a server
    question: What backups have run on my SAP ASE server?
  - id: createBackup
    intent: Back up a database
    question: How do I back up a database on SAP ASE?
  phrasing_ops: 2
  slug: sybase-backups-api
- baseURL: https://{server}:{port}/ase/v1
  baseurl_source: declared
  description: Operations for viewing and modifying SAP ASE server configuration parameters via sp_configure equivalents.
  name: Sybase Configuration API
  phrasing_intents:
  - id: getConfiguration
    intent: Get SAP ASE server configuration
    question: What server configuration parameters are set on my SAP ASE instance?
  - id: updateConfiguration
    intent: Update SAP ASE server configuration
    question: How do I change a server configuration parameter on SAP ASE?
  phrasing_ops: 2
  slug: sybase-configuration-api
- baseURL: https://{server}:{port}/ase/v1
  baseurl_source: declared
  description: Operations for managing databases within an SAP ASE server including creation, configuration, and status monitoring.
  name: Sybase Databases API
  phrasing_intents:
  - id: listDatabases
    intent: List databases on an ASE server
    question: Which databases exist on my SAP ASE server?
  - id: createDatabase
    intent: Create a database on an ASE server
    question: How do I create a new database on an SAP ASE server?
  - id: getDatabase
    intent: Get details of one database
    question: What size and space usage does a specific database have?
  phrasing_ops: 3
  slug: sybase-databases-api
- baseURL: https://{server}:{port}/ase/v1
  baseurl_source: declared
  description: Operations for managing database devices and disk storage resources used by SAP ASE.
  name: Sybase Devices API
  phrasing_intents:
  - id: listDevices
    intent: List database devices on a server
    question: Which database devices are configured on my ASE server?
  phrasing_ops: 1
  slug: sybase-devices-api
- baseURL: https://{server}:{port}/ase/v1
  baseurl_source: declared
  description: Operations for monitoring server performance metrics including cache statistics, lock activity, and resource utilization.
  name: Sybase Performance API
  phrasing_intents:
  - id: getPerformanceMetrics
    intent: Get overall SAP ASE server performance metrics
    question: How busy is my SAP ASE server right now in terms of CPU and I/O?
  - id: getCacheMetrics
    intent: Get SAP ASE cache performance statistics
    question: What is the data cache hit ratio on my SAP ASE server?
  - id: getLockMetrics
    intent: Get SAP ASE lock activity statistics
    question: Is my SAP ASE server suffering from lock contention or deadlocks?
  phrasing_ops: 3
  slug: sybase-performance-api
- baseURL: https://{server}:{port}/ase/v1
  baseurl_source: declared
  description: Operations for retrieving server information, status, and configuration details for SAP ASE instances.
  name: Sybase Servers API
  phrasing_intents:
  - id: listServers
    intent: List ASE server instances
    question: Which SAP ASE server instances can I administer through this API?
  - id: getServer
    intent: Get details of an ASE server
    question: What version and status is a particular ASE server running?
  - id: getServerStatus
    intent: Get the status of an ASE server
    question: Is a specific ASE server up and how many connections does it have?
  phrasing_ops: 3
  slug: sybase-servers-api
- baseURL: https://{server}:{port}/ase/v1
  baseurl_source: declared
  description: Operations for managing server logins and database users including role assignments and permission management.
  name: Sybase Users API
  phrasing_intents:
  - id: listLogins
    intent: List server logins
    question: Which server logins exist on my ASE instance?
  - id: createLogin
    intent: Create a server login
    question: How do I create a new server login on ASE?
  phrasing_ops: 2
  slug: sybase-users-api
artifact_total: 65
collections:
- collection_type: postman
  name: Sybase ASE REST Backups API
  slug: postman-sybase-backups-api
- collection_type: postman
  name: Sybase ASE REST Backups Configuration API
  slug: postman-sybase-configuration-api
- collection_type: postman
  name: Sybase ASE REST Backups Databases API
  slug: postman-sybase-databases-api
- collection_type: postman
  name: Sybase ASE REST Backups Devices API
  slug: postman-sybase-devices-api
- collection_type: postman
  name: Sybase ASE REST Backups Performance API
  slug: postman-sybase-performance-api
- collection_type: postman
  name: Sybase ASE REST Backups Servers API
  slug: postman-sybase-servers-api
- collection_type: postman
  name: Sybase ASE REST Backups Users API
  slug: postman-sybase-users-api
- collection_type: open
  name: Sybase ASE REST API
  slug: open-sybase-ase-rest-api
- collection_type: open
  name: Sybase ASE REST Backups API
  slug: open-sybase-backups-api
- collection_type: open
  name: Sybase ASE REST Backups Configuration API
  slug: open-sybase-configuration-api
- collection_type: open
  name: Sybase ASE REST Backups Databases API
  slug: open-sybase-databases-api
- collection_type: open
  name: Sybase ASE REST Backups Devices API
  slug: open-sybase-devices-api
- collection_type: open
  name: Sybase ASE REST Backups Performance API
  slug: open-sybase-performance-api
- collection_type: open
  name: Sybase ASE REST Backups Servers API
  slug: open-sybase-servers-api
- collection_type: open
  name: Sybase ASE REST Backups Users API
  slug: open-sybase-users-api
common:
- group: design
  href: https://artifacts.apis.io/sybase/rules/sybase-rules.yml
  title: ''
  type: Spectral
  url: rules/sybase-rules.yml
- group: design
  href: https://artifacts.apis.io/sybase/rules/sybase-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sybase-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sybase/json-ld/sybase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sybase-context.jsonld
- group: design
  href: https://artifacts.apis.io/sybase/vocabulary/sybase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sybase-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sybase/data-model/sybase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sybase-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sybase/security/sybase-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sybase-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sybase/errors/sybase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sybase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sybase/conformance/sybase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sybase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sybase/llms/sybase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sybase-llms.txt
- group: auth
  href: https://artifacts.apis.io/sybase/well-known/sybase-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sybase/well-known/sybase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-security.txt
- group: auth
  href: https://artifacts.apis.io/sybase/well-known/sybase-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/sybase/well-known/sybase-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/sybase/well-known/sybase-pages-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-pages-security.txt
- group: auth
  href: https://artifacts.apis.io/sybase/well-known/sybase-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sybase/well-known/sybase-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sybase/well-known/sybase-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/sybase/well-known/sybase-accounts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-accounts-security.txt
- group: agent
  href: https://artifacts.apis.io/sybase/well-known/sybase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sybase-well-known.yml
- group: other
  href: https://artifacts.apis.io/sybase/hosts/sybase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sybase-hosts.yml
- group: other
  href: https://artifacts.apis.io/sybase/vendors/sybase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sybase-vendors.yml
- group: build
  href: https://artifacts.apis.io/sybase/packages/sybase-packages.yml
  title: ''
  type: Packages
  url: packages/sybase-packages.yml
- group: operate
  href: https://artifacts.apis.io/sybase/rate-limits/sybase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sybase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sybase/finops/sybase-finops.yml
  title: ''
  type: FinOps
  url: finops/sybase-finops.yml
- group: commercial
  href: https://artifacts.apis.io/sybase/plans/sybase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sybase-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sybase/capabilities/sybase-capability-edges.yml
  title: Sybase Business Capability Map
  type: CapabilityMap
  url: capabilities/sybase-capability-edges.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sybase/overview
- group: agent
  href: https://artifacts.apis.io/sybase/agentic-access/sybase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sybase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sybase/security/sybase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sybase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sybase/security/sybase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sybase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sybase/authentication/sybase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sybase-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sybase-software
- group: operate
  title: ''
  type: Community
  url: https://pages.community.sap.com/topics/applications-on-ase
- group: other
  title: ''
  type: Downloads
  url: https://support.sap.com/swdc
- group: company
  title: ''
  type: Blog
  url: https://blogs.sap.com/tags/products-sybase/
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/data-cloud/sybase-ase.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/SAP_ASE
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/SAP_ASE/9623e59098a24dc6b9013ba5d709309e/13ec24bd751e1014bf789ad719f1de31.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.sap.com/docs/SAP_ASE/791c41982ee345a19c4ec4b774222c4f/5db753f3a9c24ddcabc2581a98b99585.html
- group: start
  title: ''
  type: Login
  url: https://accounts.sap.com
- group: start
  title: ''
  type: Signup
  url: https://www.sap.com/products/technology-platform/sybase-ase/trial.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sqlanywhere
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/sybase
- group: build
  title: ''
  type: SDKs
  url: https://help.sap.com/docs/SAP_ASE_SDK
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sap.com/products/data-cloud/sybase-ase.html
coverage:
  checked: '2026-11-25'
  detail: Sybase (SAP ASE, SQL Anywhere, Replication Server) is self-hosted database software documented on help.sap.com as HTML and PDF manuals with no published OpenAPI, AsyncAPI, WSDL or MCP contract for any of its surfaces.
  evidence:
  - status: 200
    url: https://help.sap.com/docs/SAP_ASE
  reason: no-machine-readable-spec
  state: unreadable
created: '2024'
description: A collection of APIs and resources for Sybase database systems.
examples:
- key_count: 4
  name: Sybase Get Performance Metrics Example
  slug: sybase-get-performance-metrics-example
- key_count: 4
  name: Sybase List Databases Example
  slug: sybase-list-databases-example
finops:
- has_sources: true
  method: derived
  name: Sybase Finops
  primary_unit: ''
  service_category: ''
  slug: sybase-finops
  template: true
json_schemas:
- name: BackupCreateRequest
  property_count: 4
  slug: sybase-backup-create-request
- name: Backup
  property_count: 8
  slug: sybase-backup
- name: BackupCreateRequest
  property_count: 4
  slug: sybase-backupcreaterequest
- name: CacheMetrics
  property_count: 5
  slug: sybase-cache-metrics
- name: CacheMetrics
  property_count: 5
  slug: sybase-cachemetrics
- name: ConfigParameter
  property_count: 7
  slug: sybase-configparameter
- name: Configuration
  property_count: 1
  slug: sybase-configuration
- name: ConfigurationUpdateRequest
  property_count: 1
  slug: sybase-configuration-update-request
- name: ConfigurationUpdateRequest
  property_count: 1
  slug: sybase-configurationupdaterequest
- name: DatabaseCreateRequest
  property_count: 5
  slug: sybase-database-create-request
- name: Sybase ASE Database
  property_count: 8
  slug: sybase-database
- name: DatabaseCreateRequest
  property_count: 5
  slug: sybase-databasecreaterequest
- name: Device
  property_count: 6
  slug: sybase-device
- name: Error
  property_count: 3
  slug: sybase-error
- name: LockMetrics
  property_count: 7
  slug: sybase-lock-metrics
- name: LockMetrics
  property_count: 7
  slug: sybase-lockmetrics
- name: LoginCreateRequest
  property_count: 4
  slug: sybase-login-create-request
- name: Login
  property_count: 6
  slug: sybase-login
- name: LoginCreateRequest
  property_count: 4
  slug: sybase-logincreaterequest
- name: PerformanceMetrics
  property_count: 10
  slug: sybase-performance-metrics
- name: PerformanceMetrics
  property_count: 10
  slug: sybase-performancemetrics
- name: Sybase ASE Server
  property_count: 9
  slug: sybase-server
- name: ServerStatus
  property_count: 9
  slug: sybase-server-status
- name: ServerStatus
  property_count: 9
  slug: sybase-serverstatus
json_structures:
- name: Sybase Server Structure
  property_count: 0
  slug: sybase-server-structure
- name: Sybase Structure
  property_count: 0
  slug: sybase-structure
jsonld:
- class_count: 18
  name: Sybase Context
  property_count: 6
  slug: sybase-context
layout: provider
modified: '2026-08-21'
name: Sybase
nav: Providers
network: true
overview: 'Sybase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Backups API, Configuration API, Databases API, and 9 more. Tagged areas include Database, Enterprise, SAP, and SQL.


  The Sybase catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sybase''s developer surface includes authentication, engineering blog, documentation, getting-started guide, changelog, signup flow, Stack Overflow tag, and 42 more developer resources.'
plans:
- name: Sybase Plans Pricing
  plan_count: 0
  slug: sybase-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Sybase Rate Limits
  slug: sybase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sybase — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sybase-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Sybase API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 6
  slug: sybase-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.69
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 33.7
    discoverability: 62.5
    operational_transparency: 33.3
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sybase/sybase-2026-06-20T194816.png
security:
- kind: authentication
  name: Sybase Authentication
  slug: sybase-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Sybase Domain Security
  slug: sybase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sybase Vulnerability Disclosure
  slug: sybase-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sybase
tags:
- Database
- Enterprise
- SAP
- SQL
website: https://www.sap.com/products/data-cloud/sybase-ase.html
---
