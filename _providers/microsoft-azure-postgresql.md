---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Azure Database for PostgreSQL Agentic Access
  operation_count: 74
  slug: microsoft-azure-postgresql-agentic-access
  summary_line: 74 operations · 36 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: Operations operations
  name: Azure Database for PostgreSQL Operations API
  slug: microsoft-azure-postgresql-operations-api
- baseURL: https://management.azure.com/
  baseurl_source: declared
  description: Servers operations
  name: Azure Database for PostgreSQL Servers API
  slug: microsoft-azure-postgresql-servers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AdministratorMicrosoftEntras API from Azure Database for PostgreSQL — 2 operation(s) for administratormicrosoftentras.
  name: Azure Database for PostgreSQL Administrator Microsoft Entras API
  slug: microsoft-azure-postgresql-administratormicrosoftentras-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The AdvancedThreatProtectionSettingsModels API from Azure Database for PostgreSQL — 2 operation(s) for advancedthreatprotectionsettingsmodels.
  name: Azure Database for PostgreSQL Advanced Threat Protection Settings Models API
  slug: microsoft-azure-postgresql-advancedthreatprotectionsettingsmodels-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupAutomaticAndOnDemands API from Azure Database for PostgreSQL — 2 operation(s) for backupautomaticandondemands.
  name: Azure Database for PostgreSQL Backup Automatic And On Demands API
  slug: microsoft-azure-postgresql-backupautomaticandondemands-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BackupsLongTermRetentionOperations API from Azure Database for PostgreSQL — 2 operation(s) for backupslongtermretentionoperations.
  name: Azure Database for PostgreSQL Backups Long Term Retention Operations API
  slug: microsoft-azure-postgresql-backupslongtermretentionoperations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Configurations API from Azure Database for PostgreSQL — 2 operation(s) for configurations.
  name: Azure Database for PostgreSQL Configurations API
  slug: microsoft-azure-postgresql-configurations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Databases API from Azure Database for PostgreSQL — 2 operation(s) for databases.
  name: Azure Database for PostgreSQL Databases API
  slug: microsoft-azure-postgresql-databases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MaintenanceEvents API from Azure Database for PostgreSQL — 4 operation(s) for maintenanceevents.
  name: Azure Database for PostgreSQL Maintenance Events API
  slug: microsoft-azure-postgresql-maintenanceevents-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MajorVersionUpgradePrecheck API from Azure Database for PostgreSQL — 2 operation(s) for majorversionupgradeprecheck.
  name: Azure Database for PostgreSQL Major Version Upgrade Precheck API
  slug: microsoft-azure-postgresql-majorversionupgradeprecheck-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Migrations API from Azure Database for PostgreSQL — 2 operation(s) for migrations.
  name: Azure Database for PostgreSQL Migrations API
  slug: microsoft-azure-postgresql-migrations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The PrivateLinkResources API from Azure Database for PostgreSQL — 2 operation(s) for privatelinkresources.
  name: Azure Database for PostgreSQL Private Link Resources API
  slug: microsoft-azure-postgresql-privatelinkresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Providers API from Azure Database for PostgreSQL — 1 operation(s) for providers.
  name: Azure Database for PostgreSQL Providers API
  slug: microsoft-azure-postgresql-providers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Database for PostgreSQL — 5 operation(s) for subscriptions.
  name: Azure Database for PostgreSQL Subscriptions API
  slug: microsoft-azure-postgresql-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The TuningOptionsOperationGroup API from Azure Database for PostgreSQL — 3 operation(s) for tuningoptionsoperationgroup.
  name: Azure Database for PostgreSQL Tuning Options Operation Group API
  slug: microsoft-azure-postgresql-tuningoptionsoperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The VirtualEndpoints API from Azure Database for PostgreSQL — 2 operation(s) for virtualendpoints.
  name: Azure Database for PostgreSQL Virtual Endpoints API
  slug: microsoft-azure-postgresql-virtualendpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Firewall Rules API from Azure Database for PostgreSQL — 2 operation(s) for firewall rules.
  name: Azure Database for PostgreSQL Firewall Rules API
  slug: microsoft-azure-postgresql-firewall-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Database for PostgreSQL — 2 operation(s) for private endpoint connections.
  name: Azure Database for PostgreSQL Private Endpoint Connections API
  slug: microsoft-azure-postgresql-private-endpoint-connections-api
artifact_total: 81
collections:
- collection_type: open
  name: Azure Database for PostgreSQL REST Operations API
  slug: open-microsoft-azure-postgresql-operations-api
- collection_type: open
  name: Azure Database for PostgreSQL REST Operations Servers API
  slug: open-microsoft-azure-postgresql-servers-api
- collection_type: open
  name: Azure Database for PostgreSQL REST API
  slug: open-microsoft-azure-postgresql
common:
- group: design
  href: https://artifacts.apis.io/microsoft-azure-postgresql/rules/microsoft-azure-postgresql-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-postgresql-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-postgresql/json-ld/microsoft-azure-postgresql-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-postgresql-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-postgresql/vocabulary/microsoft-azure-postgresql-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-postgresql-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-postgresql/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-postgresql/data-model/microsoft-azure-postgresql-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-postgresql-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-postgresql/cli/microsoft-azure-postgresql-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-postgresql-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-postgresql/conventions/microsoft-azure-postgresql-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-postgresql-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-postgresql/conventions/microsoft-azure-postgresql-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-postgresql-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/postgresql/configure-maintain/concepts-version-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://azure.status.microsoft/en-us/status
- group: design
  href: https://artifacts.apis.io/microsoft-azure-postgresql/lifecycle/microsoft-azure-postgresql-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-postgresql-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-postgresql/errors/microsoft-azure-postgresql-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-postgresql-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-postgresql/conformance/microsoft-azure-postgresql-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-postgresql-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-postgresql/llms/microsoft-azure-postgresql-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-postgresql-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-postgresql/mcp/microsoft-azure-postgresql-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-postgresql-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-postgresql/mcp/microsoft-azure-postgresql-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-postgresql-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-postgresql/well-known/microsoft-azure-postgresql-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-postgresql-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-postgresql/well-known/microsoft-azure-postgresql-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-postgresql-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-postgresql/hosts/microsoft-azure-postgresql-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-postgresql-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-postgresql/integrations/microsoft-azure-postgresql-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-azure-postgresql-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-postgresql/vendors/microsoft-azure-postgresql-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-postgresql-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-postgresql/packages/microsoft-azure-postgresql-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-postgresql-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-postgresql/packages/microsoft-azure-postgresql-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-postgresql-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/postgresql/release-notes/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/postgresql/configure-maintain/quickstart-create-server
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-postgresql/plans/microsoft-azure-postgresql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-postgresql-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-postgresql/rate-limits/microsoft-azure-postgresql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-postgresql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-postgresql/finops/microsoft-azure-postgresql-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-postgresql-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-postgresql/capabilities/microsoft-azure-postgresql-capability-edges.yml
  title: Azure Database for PostgreSQL Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-postgresql-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-postgresql/agentic-access/microsoft-azure-postgresql-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-postgresql-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-postgresql/security/microsoft-azure-postgresql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-postgresql-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-postgresql/authentication/microsoft-azure-postgresql-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-postgresql-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-postgresql/scopes/microsoft-azure-postgresql-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-postgresql-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/postgresql/flexible-server/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/postgresql/
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/postgresql
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free/
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-postgresql/terms/microsoft-azure-postgresql-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-azure-postgresql-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-postgresql/deprecation/microsoft-azure-postgresql-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-azure-postgresql-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-postgresql/eligibility/microsoft-azure-postgresql-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-azure-postgresql-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-azure-postgresql/ai-preferences/microsoft-azure-postgresql-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-azure-postgresql-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-postgresql/data-license/microsoft-azure-postgresql-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-azure-postgresql-data-license.yml
created: '2026-03-13'
description: Azure Database for PostgreSQL is a fully managed relational database service based on the open-source PostgreSQL engine. It provides Flexible Server and Cosmos DB for PostgreSQL deployment options with built-in high availability, automated backups, scaling, and security.
finops:
- has_sources: true
  method: derived
  name: Azure Database for PostgreSQL Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-postgresql-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-azure-postgresql.png
json_schemas:
- name: AdministratorMicrosoftEntraAdd
  property_count: 1
  slug: microsoft-azure-postgresql-administrator-microsoft-entra-add
- name: AdministratorMicrosoftEntraList
  property_count: 2
  slug: microsoft-azure-postgresql-administrator-microsoft-entra-list
- name: AdministratorMicrosoftEntra
  property_count: 5
  slug: microsoft-azure-postgresql-administrator-microsoft-entra
- name: AdvancedThreatProtectionSettingsList
  property_count: 2
  slug: microsoft-azure-postgresql-advanced-threat-protection-settings-list
- name: AdvancedThreatProtectionSettingsModel
  property_count: 5
  slug: microsoft-azure-postgresql-advanced-threat-protection-settings-model
- name: BackupAutomaticAndOnDemandList
  property_count: 2
  slug: microsoft-azure-postgresql-backup-automatic-and-on-demand-list
- name: BackupAutomaticAndOnDemand
  property_count: 5
  slug: microsoft-azure-postgresql-backup-automatic-and-on-demand
- name: BackupsLongTermRetentionOperation
  property_count: 5
  slug: microsoft-azure-postgresql-backups-long-term-retention-operation
- name: CapabilityList
  property_count: 2
  slug: microsoft-azure-postgresql-capability-list
- name: CheckNameAvailabilityRequest
  property_count: 2
  slug: microsoft-azure-postgresql-check-name-availability-request
- name: ConfigurationForUpdate
  property_count: 1
  slug: microsoft-azure-postgresql-configuration-for-update
- name: ConfigurationList
  property_count: 2
  slug: microsoft-azure-postgresql-configuration-list
- name: Configuration
  property_count: 5
  slug: microsoft-azure-postgresql-configuration
- name: DatabaseList
  property_count: 2
  slug: microsoft-azure-postgresql-database-list
- name: Database
  property_count: 5
  slug: microsoft-azure-postgresql-database
- name: FirewallRuleList
  property_count: 2
  slug: microsoft-azure-postgresql-firewall-rule-list
- name: FirewallRule
  property_count: 5
  slug: microsoft-azure-postgresql-firewall-rule
- name: LtrServerBackupOperationList
  property_count: 2
  slug: microsoft-azure-postgresql-ltr-server-backup-operation-list
- name: MaintenanceEventActionResponse
  property_count: 7
  slug: microsoft-azure-postgresql-maintenance-event-action-response
- name: MaintenanceEventRescheduleRequest
  property_count: 1
  slug: microsoft-azure-postgresql-maintenance-event-reschedule-request
- name: MaintenanceEventResourceListResult
  property_count: 2
  slug: microsoft-azure-postgresql-maintenance-event-resource-list-result
- name: MaintenanceEventResource
  property_count: 5
  slug: microsoft-azure-postgresql-maintenance-event-resource
- name: MajorVersionUpgradePrecheckResourceListResult
  property_count: 2
  slug: microsoft-azure-postgresql-major-version-upgrade-precheck-resource-list-result
- name: MajorVersionUpgradePrecheckResource
  property_count: 5
  slug: microsoft-azure-postgresql-major-version-upgrade-precheck-resource
- name: MigrateNetworkStatus
  property_count: 4
  slug: microsoft-azure-postgresql-migrate-network-status
- name: MigrationList
  property_count: 2
  slug: microsoft-azure-postgresql-migration-list
- name: MigrationNameAvailability
  property_count: 5
  slug: microsoft-azure-postgresql-migration-name-availability
- name: MigrationResourceForPatch
  property_count: 2
  slug: microsoft-azure-postgresql-migration-resource-for-patch
- name: Migration
  property_count: 7
  slug: microsoft-azure-postgresql-migration
- name: NameAvailabilityModel
  property_count: 2
  slug: microsoft-azure-postgresql-name-availability-model
- name: ObjectRecommendationList
  property_count: 2
  slug: microsoft-azure-postgresql-object-recommendation-list
- name: OperationList
  property_count: 2
  slug: microsoft-azure-postgresql-operation-list
- name: PrivateDnsZoneSuffix
  property_count: 0
  slug: microsoft-azure-postgresql-private-dns-zone-suffix
- name: PrivateEndpointConnectionList
  property_count: 2
  slug: microsoft-azure-postgresql-private-endpoint-connection-list
- name: PrivateEndpointConnection
  property_count: 5
  slug: microsoft-azure-postgresql-private-endpoint-connection
- name: PrivateLinkResourceList
  property_count: 2
  slug: microsoft-azure-postgresql-private-link-resource-list
- name: PrivateLinkResource
  property_count: 5
  slug: microsoft-azure-postgresql-private-link-resource
- name: QuotaUsageList
  property_count: 2
  slug: microsoft-azure-postgresql-quota-usage-list
- name: ServerForPatch
  property_count: 4
  slug: microsoft-azure-postgresql-server-for-patch
- name: Server
  property_count: 9
  slug: microsoft-azure-postgresql-server
- name: StartMajorVersionUpgradePrecheckResponse
  property_count: 3
  slug: microsoft-azure-postgresql-start-major-version-upgrade-precheck-response
- name: TuningOptionsList
  property_count: 2
  slug: microsoft-azure-postgresql-tuning-options-list
- name: TuningOptions
  property_count: 5
  slug: microsoft-azure-postgresql-tuning-options
- name: VirtualEndpointResourceForPatch
  property_count: 1
  slug: microsoft-azure-postgresql-virtual-endpoint-resource-for-patch
- name: VirtualEndpoint
  property_count: 5
  slug: microsoft-azure-postgresql-virtual-endpoint
- name: VirtualEndpointsList
  property_count: 2
  slug: microsoft-azure-postgresql-virtual-endpoints-list
- name: VirtualNetworkSubnetUsageModel
  property_count: 3
  slug: microsoft-azure-postgresql-virtual-network-subnet-usage-model
- name: VirtualNetworkSubnetUsageParameter
  property_count: 1
  slug: microsoft-azure-postgresql-virtual-network-subnet-usage-parameter
jsonld:
- class_count: 120
  name: Microsoft Azure Postgresql Context
  property_count: 197
  slug: microsoft-azure-postgresql-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 6 tools listed.
  name: Azure MCP Server (PostgreSQL tools)
  slug: azure-mcp-server-postgresql-tools
modified: '2026-05-19'
name: Azure Database for PostgreSQL
nav: Providers
network: true
overview: 'Azure Database for PostgreSQL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Operations API, Servers API, Administrator Microsoft Entras API, and 15 more. Tagged areas include Database, Managed Database, Open Source, PostgreSQL, and Relational.


  The Azure Database for PostgreSQL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Database for PostgreSQL''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, pricing, documentation, and 43 more developer resources.'
plans:
- name: Azure Database for PostgreSQL Plans Pricing
  plan_count: 0
  slug: microsoft-azure-postgresql-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 6
  name: Azure Database for PostgreSQL Rate Limits
  slug: microsoft-azure-postgresql-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Azure Database for PostgreSQL API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 9
  slug: microsoft-azure-postgresql-rules
scopes:
- name: Azure Database for PostgreSQL Scopes
  scope_count: 1
  slug: microsoft-azure-postgresql-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.83
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 64.5
    discoverability: 81.7
    operational_transparency: 83.3
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-postgresql/microsoft-azure-postgresql-2026-06-20T185432.png
security:
- kind: authentication
  name: Azure Database for PostgreSQL Authentication
  slug: microsoft-azure-postgresql-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Database for PostgreSQL Domain Security
  slug: microsoft-azure-postgresql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: backup-and-restore-postgresql-server
  slug: microsoft-azure-postgresql-backup-and-restore
  url: https://artifacts.apis.io/microsoft-azure-postgresql/skills/microsoft-azure-postgresql-backup-and-restore.md
- name: provision-postgresql-server
  slug: microsoft-azure-postgresql-provision-server
  url: https://artifacts.apis.io/microsoft-azure-postgresql/skills/microsoft-azure-postgresql-provision-server.md
slug: microsoft-azure-postgresql
tags:
- Database
- Managed Database
- Open Source
- PostgreSQL
- Relational
website: https://azure.microsoft.com/en-us/products/postgresql
---
