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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    pagination_ratio: false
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 2
  name: SingleStore Agentic Access
  operation_count: 29
  slug: singlestore-agentic-access
  summary_line: 29 operations · 14 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://{workspaceHost}
  baseurl_source: declared
  description: Upload, download, list, and delete files in the personal, shared, or models space within SingleStore Helios Spaces (stage storage).
  name: SingleStore Files API
  phrasing_intents:
  - id: getStageFile
    intent: Read a file or list stage directory contents
    question: How do I download a file from the stage filesystem?
  - id: uploadStageFile
    intent: Upload a file to the stage filesystem
    question: How do I upload a file to the stage filesystem?
  - id: renameStageFile
    intent: Rename or move a stage file
    question: How do I rename a file on the stage filesystem?
  - id: deleteStageFile
    intent: Delete a file or directory from the stage
    question: How do I delete a file from the stage filesystem?
  phrasing_ops: 4
  slug: singlestore-files-api
- baseURL: https://{workspaceHost}
  baseurl_source: declared
  description: Health check operations for verifying connectivity to the Data API endpoint without requiring authentication credentials.
  name: SingleStore Health API
  phrasing_intents:
  - id: ping
    intent: Check the Data API is reachable
    question: Is the Data API up and reachable before I send it authenticated requests?
  phrasing_ops: 1
  slug: singlestore-health-api
- baseURL: https://{workspaceHost}
  baseurl_source: declared
  description: Create, retrieve, list, and delete scheduled notebook jobs within SingleStore Helios. Jobs enable automated execution of notebooks on configurable schedules.
  name: SingleStore Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List scheduled notebook jobs
    question: Which scheduled notebook jobs exist in my organization?
  - id: createJob
    intent: Schedule a notebook job
    question: How do I run a notebook on a schedule in a workspace?
  - id: getJob
    intent: Get a scheduled notebook job
    question: What schedule and status does a particular job have?
  - id: deleteJob
    intent: Delete a scheduled notebook job
    question: How do I stop a scheduled job from running again?
  - id: listJobExecutions
    intent: List a job's execution history
    question: Did a scheduled job succeed in its last few runs?
  phrasing_ops: 5
  slug: singlestore-jobs-api
- baseURL: https://{workspaceHost}
  baseurl_source: declared
  description: Retrieve information about the current user's organization within SingleStore Helios.
  name: SingleStore Organizations API
  phrasing_intents:
  - id: getCurrentOrganization
    intent: Get the organization behind my API key
    question: Which organization does my current API key belong to?
  phrasing_ops: 1
  slug: singlestore-organizations-api
- baseURL: https://{workspaceHost}
  baseurl_source: declared
  description: Execute SQL statements against a SingleStore Helios workspace over HTTP. Supports DDL, DML, and SELECT statements returning results as JSON.
  name: SingleStore Queries API
  phrasing_intents:
  - id: execSQL
    intent: Run a DDL or DML statement
    question: How do I create a table or insert rows through the HTTP API?
  - id: queryRows
    intent: Query rows as JSON objects
    question: How do I fetch query results as JSON objects with column names?
  - id: queryTuples
    intent: Query rows as column and row arrays
    question: Can I get query results back as separate column and row arrays for large result sets?
  phrasing_ops: 3
  slug: singlestore-queries-api
- baseURL: https://{workspaceHost}
  baseurl_source: declared
  description: List available cloud provider regions that support workspace group creation, including shared tier regions.
  name: SingleStore Regions API
  phrasing_intents:
  - id: listRegions
    intent: List cloud regions for workspace groups
    question: Which cloud regions support creating workspace groups?
  - id: listSharedTierRegions
    intent: List regions for shared tier workspaces
    question: Which regions support shared tier (starter) workspaces?
  phrasing_ops: 2
  slug: singlestore-regions-api
- baseURL: https://{workspaceHost}
  baseurl_source: declared
  description: Manage organization-level secrets that can be referenced securely in notebooks and jobs without exposing plaintext credentials.
  name: SingleStore Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List secrets in the organization
    question: Which secrets are defined in my SingleStore organization?
  phrasing_ops: 1
  slug: singlestore-secrets-api
- baseURL: https://{workspaceHost}
  baseurl_source: declared
  description: Create, list, retrieve, update, suspend, resume, and delete workspaces within a workspace group. Workspaces are the compute resources that connect to a SingleStore database.
  name: SingleStore Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces
    question: Which workspaces do I have access to?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I spin up a new workspace for a data load?
  - id: getWorkspace
    intent: Get a workspace
    question: What state is my workspace in, and what endpoint does it use?
  - id: updateWorkspace
    intent: Update a workspace's settings
    question: Can I change a workspace's size or cache multiplier?
  - id: terminateWorkspace
    intent: Terminate a workspace
    question: How do I permanently delete a workspace I no longer need?
  - id: suspendWorkspace
    intent: Suspend a workspace
    question: How do I pause a workspace without deleting it?
  - id: resumeWorkspace
    intent: Resume a suspended workspace
    question: How do I bring a suspended workspace back online?
  phrasing_ops: 7
  slug: singlestore-workspaces-api
- baseURL: https://{workspaceHost}
  baseurl_source: declared
  description: Create, list, retrieve, update, and delete workspace groups within a SingleStore Helios organization. Workspace groups are logical containers that group workspaces by region and network configuration.
  name: SingleStore Workspace Groups API
  phrasing_intents:
  - id: listWorkspaceGroups
    intent: List workspace groups
    question: Which workspace groups exist in my organization?
  - id: createWorkspaceGroup
    intent: Create a workspace group
    question: How do I create a new workspace group in a cloud region?
  - id: getWorkspaceGroup
    intent: Get a workspace group
    question: What state and region is a workspace group in?
  - id: updateWorkspaceGroup
    intent: Update a workspace group
    question: Can I change the firewall IP ranges on an existing workspace group?
  - id: terminateWorkspaceGroup
    intent: Terminate a workspace group
    question: How do I permanently delete a workspace group and its workspaces?
  phrasing_ops: 5
  slug: singlestore-workspace-groups-api
artifact_total: 62
collections:
- collection_type: postman
  name: SingleStore Data Files API
  slug: postman-singlestore-files-api
- collection_type: postman
  name: SingleStore Data Files Health API
  slug: postman-singlestore-health-api
- collection_type: postman
  name: SingleStore Data Files Jobs API
  slug: postman-singlestore-jobs-api
- collection_type: postman
  name: SingleStore Data Files Organizations API
  slug: postman-singlestore-organizations-api
- collection_type: postman
  name: SingleStore Data Files Queries API
  slug: postman-singlestore-queries-api
- collection_type: postman
  name: SingleStore Data Files Regions API
  slug: postman-singlestore-regions-api
- collection_type: postman
  name: SingleStore Data Files Secrets API
  slug: postman-singlestore-secrets-api
- collection_type: postman
  name: SingleStore Data Files WorkspaceGroups API
  slug: postman-singlestore-workspacegroups-api
- collection_type: postman
  name: SingleStore Data Files Workspaces API
  slug: postman-singlestore-workspaces-api
- collection_type: open
  name: SingleStore Data API
  slug: open-singlestore-data-api
- collection_type: open
  name: SingleStore Data Files API
  slug: open-singlestore-files-api
- collection_type: open
  name: SingleStore Data Files Health API
  slug: open-singlestore-health-api
- collection_type: open
  name: SingleStore Data Files Jobs API
  slug: open-singlestore-jobs-api
- collection_type: open
  name: SingleStore Management API
  slug: open-singlestore-management-api
- collection_type: open
  name: SingleStore Data Files Organizations API
  slug: open-singlestore-organizations-api
- collection_type: open
  name: SingleStore Data Files Queries API
  slug: open-singlestore-queries-api
- collection_type: open
  name: SingleStore Data Files Regions API
  slug: open-singlestore-regions-api
- collection_type: open
  name: SingleStore Data Files Secrets API
  slug: open-singlestore-secrets-api
- collection_type: open
  name: SingleStore Data Files WorkspaceGroups API
  slug: open-singlestore-workspacegroups-api
- collection_type: open
  name: SingleStore Data Files Workspaces API
  slug: open-singlestore-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/singlestore/plans/singlestore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/singlestore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/singlestore/rate-limits/singlestore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/singlestore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/singlestore/finops/singlestore-finops.yml
  title: ''
  type: FinOps
  url: finops/singlestore-finops.yml
- group: other
  href: https://artifacts.apis.io/singlestore/capabilities/singlestore-capability-edges.yml
  title: SingleStore Business Capability Map
  type: CapabilityMap
  url: capabilities/singlestore-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/singlestore/overview
- group: agent
  href: https://artifacts.apis.io/singlestore/agentic-access/singlestore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/singlestore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/singlestore/security/singlestore-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/singlestore-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/singlestore/security/singlestore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singlestore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/singlestore/authentication/singlestore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/singlestore-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/singlestore
- group: company
  title: ''
  type: Website
  url: https://www.singlestore.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.singlestore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.singlestore.com/cloud/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.singlestore.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.singlestore.com/blog/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/singlestore-labs
- group: start
  title: ''
  type: Signup
  url: https://www.singlestore.com/cloud-trial/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.singlestore.com/cloud-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.singlestore.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://support.singlestore.com
- group: build
  title: ''
  type: Integrations
  url: https://www.singlestore.com/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.singlestore.com/llms.txt
- group: other
  href: https://artifacts.apis.io/singlestore/privacy/singlestore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/singlestore-privacy-policy.yml
created: '2025-01-01'
description: SingleStore is a cloud-native distributed SQL database designed for real-time analytics and mixed workloads. It offers a management API for provisioning and managing cloud workspaces, and a data API for executing SQL statements over HTTP without requiring native database drivers. SingleStore Helios is the fully managed cloud service providing serverless database capabilities with elastic scaling.
examples:
- key_count: 4
  name: SingleStore Execute Sql Example
  slug: singlestore-execute-sql-example
- key_count: 4
  name: SingleStore Query Rows Example
  slug: singlestore-query-rows-example
finops:
- has_sources: true
  method: derived
  name: SingleStore Finops
  primary_unit: hour
  service_category: ''
  slug: singlestore-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/singlestore.png
json_schemas:
- name: ExecRequest
  property_count: 3
  slug: singlestore-exec-request
- name: ExecResponse
  property_count: 1
  slug: singlestore-exec-response
- name: JobCreate
  property_count: 6
  slug: singlestore-job-create
- name: JobExecution
  property_count: 8
  slug: singlestore-job-execution
- name: Job
  property_count: 10
  slug: singlestore-job
- name: Organization
  property_count: 3
  slug: singlestore-organization
- name: QueryRequest
  property_count: 3
  slug: singlestore-query-request
- name: QueryRowsResponse
  property_count: 1
  slug: singlestore-query-rows-response
- name: SingleStore Data API Query
  property_count: 3
  slug: singlestore-query
- name: QueryTuplesResponse
  property_count: 1
  slug: singlestore-query-tuples-response
- name: Region
  property_count: 4
  slug: singlestore-region
- name: Secret
  property_count: 6
  slug: singlestore-secret
- name: WorkspaceCreate
  property_count: 6
  slug: singlestore-workspace-create
- name: WorkspaceDeleteResponse
  property_count: 1
  slug: singlestore-workspace-delete-response
- name: WorkspaceGroupCreate
  property_count: 6
  slug: singlestore-workspace-group-create
- name: WorkspaceGroupDeleteResponse
  property_count: 1
  slug: singlestore-workspace-group-delete-response
- name: WorkspaceGroup
  property_count: 8
  slug: singlestore-workspace-group
- name: WorkspaceGroupUpdate
  property_count: 4
  slug: singlestore-workspace-group-update
- name: SingleStore Workspace
  property_count: 10
  slug: singlestore-workspace
- name: WorkspaceUpdate
  property_count: 3
  slug: singlestore-workspace-update
json_structures:
- name: SingleStore Workspace Structure
  property_count: 0
  slug: singlestore-workspace-structure
jsonld:
- class_count: 0
  name: Singlestore Context
  property_count: 9
  slug: singlestore-context
layout: provider
modified: '2026-05-19'
name: SingleStore
nav: Providers
network: true
overview: 'SingleStore publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Files API, Health API, Jobs API, and 6 more. Tagged areas include Database, SQL, Analytics, Cloud, and Distributed SQL.


  The SingleStore catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SingleStore''s developer surface includes authentication, documentation, pricing, engineering blog, signup flow, support, and 17 more developer resources.'
plans:
- name: SingleStore Plans Pricing
  plan_count: 4
  slug: singlestore-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: SingleStore Rate Limits
  slug: singlestore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: SingleStore — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: singlestore-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: SingleStore API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: singlestore-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.75
  coverage:
    artifact_dirs: 37
    catalog_earned: 63.3
    catalog_earned_first_party: 12.0
    catalog_gap: 51.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 28.0
    contract_quality: 66.0
    developer_ergonomics: 38.4
    discoverability: 83.9
    operational_transparency: 21.4
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/singlestore/singlestore-2026-06-20T193949.png
security:
- kind: authentication
  name: SingleStore Authentication
  slug: singlestore-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: SingleStore Domain Security
  slug: singlestore-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SingleStore Vulnerability Disclosure
  slug: singlestore-vulnerability-disclosure
  summary_line: no policy recorded
slug: singlestore
tags:
- Database
- SQL
- Analytics
- Cloud
- Distributed SQL
website: https://www.singlestore.com/
---
