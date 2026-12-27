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
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 148
  human_in_the_loop: 13
  name: Veeam Agentic Access
  operation_count: 295
  slug: veeam-agentic-access
  summary_line: 295 operations · 148 acting · 13 human-in-the-loop
api_count: 2
apis:
- description: The primary REST API for Veeam Backup & Replication, enabling programmatic management of backup jobs, restore operations, protected workloads, infrastructure components, and replication policies acros
  name: Veeam Backup & Replication REST API
  slug: veeam-backup-replication-rest-api
- description: REST API for Veeam Backup Enterprise Manager, providing centralized management of Veeam Backup & Replication servers, reporting, and enterprise-level operations exposed through a RESTful framework ove
  name: Veeam Backup Enterprise Manager REST API
  slug: veeam-backup-enterprise-manager-rest-api
- description: REST API for Veeam Backup for Microsoft 365, enabling management of backup jobs and restore operations for Exchange Online, SharePoint Online, OneDrive for Business, and Microsoft Teams. Uses HAL hype
  name: Veeam Backup for Microsoft 365 REST API
  slug: veeam-backup-for-microsoft-365-rest-api
- description: REST API for Veeam ONE, enabling monitoring, reporting, capacity planning, and intelligent diagnostics for Veeam-protected environments including VMware, Hyper-V, and Veeam Backup & Replication infras
  name: Veeam ONE REST API
  slug: veeam-one-rest-api
- description: 'REST API for Veeam Backup for AWS, enabling management of backup and recovery operations for AWS EC2 instances, RDS databases, EFS, and VPC configurations. Covers backup policies, restore points, and '
  name: Veeam Backup for AWS REST API
  slug: veeam-backup-for-aws-rest-api
- description: REST API for Veeam Backup for Microsoft Azure, providing programmatic access to backup and restore operations for Azure VMs, Azure SQL databases, and Azure File Shares. Supports management of backup p
  name: Veeam Backup for Microsoft Azure REST API
  slug: veeam-backup-for-microsoft-azure-rest-api
- description: REST API for Veeam Backup for Google Cloud, enabling management of backup and restore operations for Google Compute Engine VMs and Google Cloud SQL instances. Provides access to backup policies, resto
  name: Veeam Backup for Google Cloud REST API
  slug: veeam-backup-for-google-cloud-rest-api
- description: REST API for Veeam Recovery Orchestrator, enabling automated disaster recovery planning, orchestration testing, and failover execution. Supports management of recovery plans, compliance reports, and a
  name: Veeam Recovery Orchestrator REST API
  slug: veeam-recovery-orchestrator-rest-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Agents section defines paths and operations for managing recovery tokens used for bare metal recovery.
  name: Veeam Agents API
  slug: veeam-agents-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The AmazonConnections API from Veeam — 9 operation(s) for amazonconnections.
  name: Veeam AmazonConnections API
  slug: veeam-amazonconnections-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Automation section defines paths and operations for granular import and export of objects available in the REST API. It can be useful, for example, if you set up the backup infrastructure using JS
  name: Veeam Automation API
  slug: veeam-automation-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Backup Objects section defines paths and operations for managing backup objects — virtual infrastructure objects (VMs and VM containers) that are included in backups created by the backup server.
  name: Veeam Backup Objects API
  slug: veeam-backup-objects-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Backups section defines paths and operations for managing backups that are created on or imported to the backup server.
  name: Veeam Backups API
  slug: veeam-backups-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Buckets API from Veeam — 5 operation(s) for buckets.
  name: Veeam Buckets API
  slug: veeam-buckets-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Certificates API from Veeam — 3 operation(s) for certificates.
  name: Veeam Certificates API
  slug: veeam-certificates-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Cloud Browser section defines paths and operations for retrieving information about cloud resources (compute or storage). Cloud browser helps you map a cloud folder with an object storage reposito
  name: Veeam Cloud Browser API
  slug: veeam-cloud-browser-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Configuration Backup section defines paths and operations for managing backup of the configuration database that Veeam Backup & Replication uses.
  name: Veeam Configuration Backup API
  slug: veeam-configuration-backup-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Connection section defines a path and operation for retrieving a TLS certificate or SSH fingerprint used to establish a secure connection between the backup server and the specified server.
  name: Veeam Connection API
  slug: veeam-connection-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Credentials section defines paths and operations for managing credentials records that are added to the backup server.
  name: Veeam Credentials API
  slug: veeam-credentials-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Encryption section defines paths and operations for managing passwords that are used for data encryption.
  name: Veeam Encryption API
  slug: veeam-encryption-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The General Options section defines paths and operations for retrieving and editing general settings of Veeam Backup & Replication.<br> <div class="note"><strong>NOTE</strong><br>In the current versio
  name: Veeam General Options API
  slug: veeam-general-options-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Instances API from Veeam — 6 operation(s) for instances.
  name: Veeam Instances API
  slug: veeam-instances-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Inventory Browser section defines paths and operations for retrieving VMware vSphere servers and their virtual infrastructure objects (data centers, clusters, hosts, resource pools, VMs).<br> <div
  name: Veeam Inventory Browser API
  slug: veeam-inventory-browser-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: 'The Jobs section defines paths and operations for managing jobs that are coordinated by the backup server.<br> <div class="note"><strong>NOTE</strong><br>In the current version, the REST API supports '
  name: Veeam Jobs API
  slug: veeam-jobs-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The LicenseAgreement API from Veeam — 4 operation(s) for licenseagreement.
  name: Veeam LicenseAgreement API
  slug: veeam-licenseagreement-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Licensing API from Veeam — 5 operation(s) for licensing.
  name: Veeam Licensing API
  slug: veeam-licensing-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The authorization process involves obtaining an access token and a refresh token.<br>For details on the authorization process and security settings, see [Authorization and Security](https://helpcenter
  name: Veeam Login API
  slug: veeam-login-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Managed Servers section defines paths and operations for managing servers.<br> <div class="note"><strong>NOTE</strong><br>In the current version, the REST API supports the following server types&#
  name: Veeam Managed Servers API
  slug: veeam-managed-servers-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Object Restore Points section defines paths and operations for retrieving restore points created on the backup server and backed up disks from the restore points.
  name: Veeam Object Restore Points API
  slug: veeam-object-restore-points-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Overview API from Veeam — 1 operation(s) for overview.
  name: Veeam Overview API
  slug: veeam-overview-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Policies API from Veeam — 15 operation(s) for policies.
  name: Veeam Policies API
  slug: veeam-policies-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Problems API from Veeam — 17 operation(s) for problems.
  name: Veeam Problems API
  slug: veeam-problems-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Proxies section defines paths and operations for managing backup proxies.<br><div class="note"><strong>NOTE</strong><br>In the current version, the REST API supports VMware backup proxies only.</d
  name: Veeam Proxies API
  slug: veeam-proxies-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Regions API from Veeam — 4 operation(s) for regions.
  name: Veeam Regions API
  slug: veeam-regions-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Repositories API from Veeam — 18 operation(s) for repositories.
  name: Veeam Repositories API
  slug: veeam-repositories-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: 'The Restore section defines paths and operations for performing restore.<br> <div class="note"><strong>NOTE</strong><br>In the current version, the REST API supports the following recovery operations:'
  name: Veeam Restore API
  slug: veeam-restore-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The RetentionSettings API from Veeam — 2 operation(s) for retentionsettings.
  name: Veeam RetentionSettings API
  slug: veeam-retentionsettings-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Service section defines paths and operations for retrieving information about the backup server where the REST API service is running.
  name: Veeam Service API
  slug: veeam-service-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Services section defines a path and operation for retrieving information about associated backend services. You may need to connect to these services for integration with Veeam Backup & Replicatio
  name: Veeam Services API
  slug: veeam-services-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Sessions API from Veeam — 11 operation(s) for sessions.
  name: Veeam Sessions API
  slug: veeam-sessions-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The SMTPServerCredentialsRecords API from Veeam — 4 operation(s) for smtpservercredentialsrecords.
  name: Veeam SMTPServerCredentialsRecords API
  slug: veeam-smtpservercredentialsrecords-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Statistics API from Veeam — 1 operation(s) for statistics.
  name: Veeam Statistics API
  slug: veeam-statistics-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The System API from Veeam — 2 operation(s) for system.
  name: Veeam System API
  slug: veeam-system-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Tags API from Veeam — 2 operation(s) for tags.
  name: Veeam Tags API
  slug: veeam-tags-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Test API from Veeam — 1 operation(s) for test.
  name: Veeam Test API
  slug: veeam-test-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Timezone API from Veeam — 4 operation(s) for timezone.
  name: Veeam Timezone API
  slug: veeam-timezone-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Token API from Veeam — 2 operation(s) for token.
  name: Veeam Token API
  slug: veeam-token-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Traffic Rules section defines paths and operations for retrieving and editing information about network traffic rules that are configured on the backup server.
  name: Veeam Traffic Rules API
  slug: veeam-traffic-rules-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Users API from Veeam — 12 operation(s) for users.
  name: Veeam Users API
  slug: veeam-users-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Version API from Veeam — 2 operation(s) for version.
  name: Veeam Version API
  slug: veeam-version-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The VmRestorePoints API from Veeam — 8 operation(s) for vmrestorepoints.
  name: Veeam VmRestorePoints API
  slug: veeam-vmrestorepoints-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Workers API from Veeam — 3 operation(s) for workers.
  name: Veeam Workers API
  slug: veeam-workers-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Cost Estimation API from Veeam — 2 operation(s) for cost estimation.
  name: Veeam Cost Estimation API
  slug: veeam-cost-estimation-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The Email Notifications API from Veeam — 2 operation(s) for email notifications.
  name: Veeam Email Notifications API
  slug: veeam-email-notifications-api
- baseURL: https://localhost:9419
  baseurl_source: declared
  description: The IAM Roles API from Veeam — 6 operation(s) for iam roles.
  name: Veeam IAM Roles API
  slug: veeam-iam-roles-api
artifact_total: 121
collections:
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents API
  slug: open-veeam-agents-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents AmazonConnections API
  slug: open-veeam-amazonconnections-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Automation API
  slug: open-veeam-automation-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Backup Objects API
  slug: open-veeam-backup-objects-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Backups API
  slug: open-veeam-backups-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Buckets API
  slug: open-veeam-buckets-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Certificates API
  slug: open-veeam-certificates-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Cloud Browser API
  slug: open-veeam-cloud-browser-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Configuration Backup API
  slug: open-veeam-configuration-backup-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Connection API
  slug: open-veeam-connection-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents CostEstimation API
  slug: open-veeam-costestimation-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Credentials API
  slug: open-veeam-credentials-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents EmailNotifications API
  slug: open-veeam-emailnotifications-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Encryption API
  slug: open-veeam-encryption-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents General Options API
  slug: open-veeam-general-options-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents IAMRoles API
  slug: open-veeam-iamroles-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Instances API
  slug: open-veeam-instances-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Inventory Browser API
  slug: open-veeam-inventory-browser-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Jobs API
  slug: open-veeam-jobs-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents LicenseAgreement API
  slug: open-veeam-licenseagreement-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Licensing API
  slug: open-veeam-licensing-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Login API
  slug: open-veeam-login-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Managed Servers API
  slug: open-veeam-managed-servers-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Object Restore Points API
  slug: open-veeam-object-restore-points-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Overview API
  slug: open-veeam-overview-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Policies API
  slug: open-veeam-policies-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Problems API
  slug: open-veeam-problems-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Proxies API
  slug: open-veeam-proxies-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Regions API
  slug: open-veeam-regions-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Repositories API
  slug: open-veeam-repositories-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Restore API
  slug: open-veeam-restore-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents RetentionSettings API
  slug: open-veeam-retentionsettings-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Service API
  slug: open-veeam-service-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Services API
  slug: open-veeam-services-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Sessions API
  slug: open-veeam-sessions-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents SMTPServerCredentialsRecords API
  slug: open-veeam-smtpservercredentialsrecords-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Statistics API
  slug: open-veeam-statistics-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents System API
  slug: open-veeam-system-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Tags API
  slug: open-veeam-tags-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Test API
  slug: open-veeam-test-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Timezone API
  slug: open-veeam-timezone-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Token API
  slug: open-veeam-token-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Traffic Rules API
  slug: open-veeam-traffic-rules-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Users API
  slug: open-veeam-users-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Version API
  slug: open-veeam-version-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents VmRestorePoints API
  slug: open-veeam-vmrestorepoints-api
- collection_type: open
  name: Veeam Backup for AWS public API 1.0 Agents Workers API
  slug: open-veeam-workers-api
common:
- group: other
  href: https://artifacts.apis.io/veeam/capabilities/veeam-capability-edges.yml
  title: Veeam Business Capability Map
  type: CapabilityMap
  url: capabilities/veeam-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/veeam/agentic-access/veeam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veeam-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/veeam/security/veeam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veeam-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veeam/security/veeam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veeam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/veeam/authentication/veeam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veeam-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.veeam.com/
- group: docs
  title: ''
  type: Documentation
  url: https://helpcenter.veeam.com/category/development.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/VeeamHub
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/veeam-software
- group: company
  title: ''
  type: Blog
  url: https://www.veeam.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.veeam.com/store/
- group: operate
  title: ''
  type: StatusPage
  url: https://vdcstatus.veeam.com/
- group: other
  title: ''
  type: X
  url: https://x.com/veeam
- group: commercial
  href: https://artifacts.apis.io/veeam/plans/veeam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veeam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/veeam/rate-limits/veeam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veeam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veeam/finops/veeam-finops.yml
  title: ''
  type: FinOps
  url: finops/veeam-finops.yml
created: '2026-06-13'
description: Veeam is a backup and data management platform providing REST APIs for managing backup jobs, restore operations, protected workloads, and cloud backup policies across on-premises, virtual, and cloud environments. The Veeam platform covers Backup & Replication, Backup for Microsoft 365, Backup for AWS, Azure, and Google Cloud, Veeam ONE monitoring, Recovery Orchestrator, and Service Provider Console.
examples:
- key_count: 1
  name: Veeam Backup Replication Examples
  slug: veeam-backup-replication-examples
finops:
- has_sources: false
  method: generated
  name: Veeam Finops
  primary_unit: ''
  service_category: ''
  slug: veeam-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/veeam.png
json_schemas:
- name: BackupJobModel
  property_count: 5
  slug: backup-job-model
- name: BackupJobSpec
  property_count: 5
  slug: backup-job-spec
- name: BackupJobStorageModel
  property_count: 5
  slug: backup-job-storage-model
- name: CredentialsModel
  property_count: 0
  slug: credentials-model
- name: JobModel
  property_count: 0
  slug: job-model
- name: ProxyModel
  property_count: 0
  slug: proxy-model
- name: RepositoryModel
  property_count: 0
  slug: repository-model
- name: SessionModel
  property_count: 13
  slug: session-model
jsonld:
- class_count: 16
  name: Veeam Context
  property_count: 42
  slug: veeam-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.veeam.com over HTTP.
  name: Veeam MCP Server
  slug: veeam
modified: '2026-06-13'
name: Veeam
nav: Providers
network: true
overview: 'Veeam publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 55 APIs, including Agents API, AmazonConnections API, Automation API, and 52 more. Tagged areas include Backup, Data Management, Disaster Recovery, Cloud Backup, and Restore.


  The Veeam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Veeam''s developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Veeam Plans Pricing
  plan_count: 5
  slug: veeam-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Veeam Rate Limits
  slug: veeam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Veeam — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: veeam-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 31.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.81
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 57.9
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 28.6
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/veeam/veeam-2026-06-20T200904.png
security:
- kind: authentication
  name: Veeam Authentication
  slug: veeam-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Veeam Domain Security
  slug: veeam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Veeam Vulnerability Disclosure
  slug: veeam-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: veeam
tags:
- Backup
- Data Management
- Disaster Recovery
- Cloud Backup
- Restore
- Replication
- Data Protection
- Microsoft 365
- Amazon Web Services
- Microsoft Azure
- Google Cloud
- Ransomware Recovery
website: https://www.veeam.com/
---
