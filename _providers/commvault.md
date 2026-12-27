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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 2
  name: Commvault Agentic Access
  operation_count: 60
  slug: commvault-agentic-access
  summary_line: 60 operations · 25 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage backup agents installed on clients
  name: Commvault Agents API
  slug: commvault-agents-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage alerts and notification configurations
  name: Commvault Alerts API
  slug: commvault-alerts-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Login and token management operations
  name: Commvault Authentication API
  slug: commvault-authentication-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage clients (servers, workstations, virtual machines)
  name: Commvault Clients API
  slug: commvault-clients-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Dashboard summary and health monitoring
  name: Commvault Dashboard API
  slug: commvault-dashboard-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage database protection
  name: Commvault Databases API
  slug: commvault-databases-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage file server protection
  name: Commvault File Servers API
  slug: commvault-file-servers-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: View and manage backup, restore, and administrative jobs
  name: Commvault Jobs API
  slug: commvault-jobs-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage laptop backup operations
  name: Commvault Laptops API
  slug: commvault-laptops-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Trigger and monitor automated operations
  name: Commvault Operations API
  slug: commvault-operations-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage server plans for data protection
  name: Commvault Plans API
  slug: commvault-plans-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage data protection policies
  name: Commvault Policies API
  slug: commvault-policies-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Reporting and analytics
  name: Commvault Reports API
  slug: commvault-reports-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage schedule policies for automated operations
  name: Commvault Schedule Policies API
  slug: commvault-schedule-policies-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage job schedules and schedule policies
  name: Commvault Schedules API
  slug: commvault-schedules-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage and execute automation scripts
  name: Commvault Scripts API
  slug: commvault-scripts-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage server groups for organizing protected infrastructure
  name: Commvault Server Groups API
  slug: commvault-server-groups-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Service Level Agreement compliance monitoring
  name: Commvault SLA API
  slug: commvault-sla-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Storage pool and library management
  name: Commvault Storage API
  slug: commvault-storage-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage storage policies and copies
  name: Commvault Storage Policies API
  slug: commvault-storage-policies-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage subclients that define backup content
  name: Commvault Subclients API
  slug: commvault-subclients-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage Commvault users and user groups
  name: Commvault Users API
  slug: commvault-users-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Manage virtual machine backup and recovery
  name: Commvault Virtual Machines API
  slug: commvault-virtual-machines-api
- baseURL: https://webserver.commvault.com/webconsole/api
  baseurl_source: declared
  description: Create, manage, and execute automation workflows
  name: Commvault Workflows API
  slug: commvault-workflows-api
artifact_total: 86
collections:
- collection_type: postman
  name: Commvault Automation Agents API
  slug: postman-commvault-agents-api
- collection_type: postman
  name: Commvault Automation Agents Alerts API
  slug: postman-commvault-alerts-api
- collection_type: postman
  name: Commvault Automation Agents Authentication API
  slug: postman-commvault-authentication-api
- collection_type: postman
  name: Commvault Automation Agents Clients API
  slug: postman-commvault-clients-api
- collection_type: postman
  name: Commvault Automation Agents Dashboard API
  slug: postman-commvault-dashboard-api
- collection_type: postman
  name: Commvault Automation Agents Databases API
  slug: postman-commvault-databases-api
- collection_type: postman
  name: Commvault Automation Agents File Servers API
  slug: postman-commvault-file-servers-api
- collection_type: postman
  name: Commvault Automation Agents Jobs API
  slug: postman-commvault-jobs-api
- collection_type: postman
  name: Commvault Automation Agents Laptops API
  slug: postman-commvault-laptops-api
- collection_type: postman
  name: Commvault Automation Agents Operations API
  slug: postman-commvault-operations-api
- collection_type: postman
  name: Commvault Automation Agents Plans API
  slug: postman-commvault-plans-api
- collection_type: postman
  name: Commvault Automation Agents Policies API
  slug: postman-commvault-policies-api
- collection_type: postman
  name: Commvault Automation Agents Reports API
  slug: postman-commvault-reports-api
- collection_type: postman
  name: Commvault Automation Agents Schedule Policies API
  slug: postman-commvault-schedule-policies-api
- collection_type: postman
  name: Commvault Automation Agents Schedules API
  slug: postman-commvault-schedules-api
- collection_type: postman
  name: Commvault Automation Agents Scripts API
  slug: postman-commvault-scripts-api
- collection_type: postman
  name: Commvault Automation Agents Server Groups API
  slug: postman-commvault-server-groups-api
- collection_type: postman
  name: Commvault Automation Agents SLA API
  slug: postman-commvault-sla-api
- collection_type: postman
  name: Commvault Automation Agents Storage API
  slug: postman-commvault-storage-api
- collection_type: postman
  name: Commvault Automation Agents Storage Policies API
  slug: postman-commvault-storage-policies-api
- collection_type: postman
  name: Commvault Automation Agents Subclients API
  slug: postman-commvault-subclients-api
- collection_type: postman
  name: Commvault Automation Agents Users API
  slug: postman-commvault-users-api
- collection_type: postman
  name: Commvault Automation Agents Virtual Machines API
  slug: postman-commvault-virtual-machines-api
- collection_type: postman
  name: Commvault Automation Agents Workflows API
  slug: postman-commvault-workflows-api
- collection_type: open
  name: Commvault Automation Agents API
  slug: open-commvault-agents-api
- collection_type: open
  name: Commvault Automation Agents Alerts API
  slug: open-commvault-alerts-api
- collection_type: open
  name: Commvault Automation Agents Authentication API
  slug: open-commvault-authentication-api
- collection_type: open
  name: Commvault Automation API
  slug: open-commvault-automation
- collection_type: open
  name: Commvault Automation Agents Clients API
  slug: open-commvault-clients-api
- collection_type: open
  name: Commvault Command Center API
  slug: open-commvault-command-center
- collection_type: open
  name: Commvault Automation Agents Dashboard API
  slug: open-commvault-dashboard-api
- collection_type: open
  name: Commvault Automation Agents Databases API
  slug: open-commvault-databases-api
- collection_type: open
  name: Commvault Automation Agents File Servers API
  slug: open-commvault-file-servers-api
- collection_type: open
  name: Commvault Automation Agents Jobs API
  slug: open-commvault-jobs-api
- collection_type: open
  name: Commvault Automation Agents Laptops API
  slug: open-commvault-laptops-api
- collection_type: open
  name: Commvault Automation Agents Operations API
  slug: open-commvault-operations-api
- collection_type: open
  name: Commvault Automation Agents Plans API
  slug: open-commvault-plans-api
- collection_type: open
  name: Commvault Automation Agents Policies API
  slug: open-commvault-policies-api
- collection_type: open
  name: Commvault Automation Agents Reports API
  slug: open-commvault-reports-api
- collection_type: open
  name: Commvault REST API
  slug: open-commvault-rest
- collection_type: open
  name: Commvault Automation Agents Schedule Policies API
  slug: open-commvault-schedule-policies-api
- collection_type: open
  name: Commvault Automation Agents Schedules API
  slug: open-commvault-schedules-api
- collection_type: open
  name: Commvault Automation Agents Scripts API
  slug: open-commvault-scripts-api
- collection_type: open
  name: Commvault Automation Agents Server Groups API
  slug: open-commvault-server-groups-api
- collection_type: open
  name: Commvault Automation Agents SLA API
  slug: open-commvault-sla-api
- collection_type: open
  name: Commvault Automation Agents Storage API
  slug: open-commvault-storage-api
- collection_type: open
  name: Commvault Automation Agents Storage Policies API
  slug: open-commvault-storage-policies-api
- collection_type: open
  name: Commvault Automation Agents Subclients API
  slug: open-commvault-subclients-api
- collection_type: open
  name: Commvault Automation Agents Users API
  slug: open-commvault-users-api
- collection_type: open
  name: Commvault Automation Agents Virtual Machines API
  slug: open-commvault-virtual-machines-api
- collection_type: open
  name: Commvault Automation Agents Workflows API
  slug: open-commvault-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/commvault/plans/commvault-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commvault-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/commvault/rate-limits/commvault-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commvault-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commvault/finops/commvault-finops.yml
  title: ''
  type: FinOps
  url: finops/commvault-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.commvault.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/commvault/overview
- group: agent
  href: https://artifacts.apis.io/commvault/agentic-access/commvault-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commvault-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/commvault/security/commvault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commvault-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/commvault/authentication/commvault-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commvault-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Commvault
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commvault
- group: start
  title: ''
  type: Portal
  url: https://cloud.commvault.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.commvault.com/
- group: operate
  title: ''
  type: Support
  url: https://www.commvault.com/support
- group: start
  title: ''
  type: Login
  url: https://login.commvault.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.commvault.com/
- group: company
  title: ''
  type: Blog
  url: https://www.commvault.com/blogs
- group: operate
  title: ''
  type: Contact
  url: https://www.commvault.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commvault.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.commvault.com/terms-of-use
- group: design
  href: https://artifacts.apis.io/commvault/json-ld/commvault-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commvault-context.jsonld
- group: docs
  href: https://artifacts.apis.io/commvault/json-schema/commvault-backup-job-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/commvault-backup-job-schema.json
- group: docs
  href: https://artifacts.apis.io/commvault/json-schema/commvault-client-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/commvault-client-schema.json
- group: other
  href: https://artifacts.apis.io/commvault/privacy/commvault-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commvault-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/commvault/commvault-k8s-devops-mcp
created: '2025-01-20'
description: Commvault is a cloud-native cyber resilience platform that delivers unified data security, identity resilience, and cyber recovery. The Commvault REST API, Command Center API, and Automation API provide programmatic access to backup, restore, replication, threat scan, reporting, and orchestration capabilities across enterprise workloads spanning on-premises, virtual machines, and cloud applications.
finops:
- has_sources: true
  method: generated
  name: Commvault Finops
  primary_unit: ''
  service_category: Data Protection
  slug: commvault-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/commvault.png
json_schemas:
- name: Commvault Backup Job
  property_count: 16
  slug: commvault-backup-job
- name: Commvault Client
  property_count: 13
  slug: commvault-client
jsonld:
- class_count: 0
  name: Commvault Context
  property_count: 10
  slug: commvault-context
layout: provider
modified: '2026-05-19'
name: Commvault
nav: Providers
network: true
overview: 'Commvault publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Agents API, Alerts API, Authentication API, and 21 more. Tagged areas include Backup, Cloud Storage, Cyber Recovery, Data Management, and Data Protection.


  The Commvault catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Commvault''s developer surface includes authentication, developer portal, documentation, support, engineering blog, and 19 more developer resources.'
plans:
- name: Commvault Plans Pricing
  plan_count: 12
  slug: commvault-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Commvault Rate Limits
  slug: commvault-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Commvault — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: commvault-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Commvault API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: commvault-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.62
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.5
    catalog_earned_first_party: 0.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 63.4
    developer_ergonomics: 43.5
    discoverability: 78.6
    operational_transparency: 16.7
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 24
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/commvault/commvault-2026-06-20T174828.png
security:
- kind: authentication
  name: Commvault Authentication
  slug: commvault-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Commvault Domain Security
  slug: commvault-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commvault
tags:
- Backup
- Cloud Storage
- Cyber Recovery
- Data Management
- Data Protection
- Disaster Recovery
- Enterprise Software
website: https://www.commvault.com/
---
