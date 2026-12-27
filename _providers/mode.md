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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Mode Agentic Access
  operation_count: 94
  slug: mode-agentic-access
  summary_line: 94 operations · 45 acting
api_count: 1
apis:
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Account API from Mode — 1 operation(s) for account.
  name: Mode Account API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user
    question: Who am I authenticated as on the Mode API?
  phrasing_ops: 1
  slug: mode-account-api
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Audit Logs API from Mode — 1 operation(s) for audit logs.
  name: Mode Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit log events
    question: Who changed a report or space in my workspace last week?
  phrasing_ops: 1
  slug: mode-audit-logs-api
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Data Sources API from Mode — 6 operation(s) for data sources.
  name: Mode Data Sources API
  phrasing_intents:
  - id: listDatasetsUsingDataSource
    intent: List datasets using a data source
    question: Which datasets in a workspace use a given data source?
  - id: createDataSourceSchemaUpdate
    intent: Queue a data source schema update
    question: How do I queue a schema change for a data source?
  - id: listDataSources
    intent: List data sources in a workspace
    question: What data sources does a workspace own?
  - id: getDataSource
    intent: Get a data source
    question: What are the details of one data source?
  - id: updateDataSource
    intent: Update a data source
    question: How do I change the settings of a data source?
  - id: purgeForDataSource
    intent: Purge all report results using a data source
    question: How do I clear every cached report result for a data source?
  - id: listReportsUsingDataSource
    intent: List reports using a data source
    question: Which reports in a workspace use a particular data source?
  phrasing_ops: 7
  slug: mode-data-sources-api
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Datasets API from Mode — 8 operation(s) for datasets.
  name: Mode Datasets API
  phrasing_intents:
  - id: getDatasetFields
    intent: List a dataset's fields
    question: What columns does a dataset currently have?
  - id: getDatasetFieldDescriptions
    intent: Get field descriptions for a dataset
    question: How do I read the human-readable descriptions for a dataset's columns?
  - id: createDatasetFieldDescriptions
    intent: Add a description to a dataset field
    question: How do I add a description to a column in a dataset?
  - id: updateDatasetFieldDescription
    intent: Update a dataset field description
    question: How do I correct a column description on a dataset?
  - id: deleteDatasetFieldDescription
    intent: Delete a dataset field description
    question: How do I remove a column description from a dataset?
  - id: updateDataset
    intent: Update a dataset
    question: How do I rename a dataset or change its attributes?
  - id: getDataset
    intent: Get a dataset
    question: What are the details of a dataset?
  - id: deleteDataset
    intent: Delete a dataset
    question: How do I delete a dataset?
  phrasing_ops: 13
  slug: mode-datasets-api
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Definitions API from Mode — 2 operation(s) for definitions.
  name: Mode Definitions API
  phrasing_intents:
  - id: listDefinitions
    intent: List saved definitions in a workspace
    question: Which saved definitions exist in my workspace?
  - id: createDefinition
    intent: Create a saved definition
    question: How do I save a new definition in Mode?
  - id: getDefinition
    intent: Get a saved definition
    question: What does a particular saved definition contain?
  - id: updateDefinition
    intent: Update a saved definition
    question: Can I change the details of an existing definition?
  - id: deleteDefinition
    intent: Delete a saved definition
    question: How do I remove a saved definition?
  phrasing_ops: 5
  slug: mode-definitions-api
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Groups API from Mode — 4 operation(s) for groups.
  name: Mode Groups API
  phrasing_intents:
  - id: listGroupMemberships
    intent: List who belongs to a group
    question: Who are the members of a user group?
  - id: createGroupMembership
    intent: Add a user to a group
    question: How do I add a person to a user group?
  - id: getGroupMembership
    intent: Get one group membership
    question: What are the details of a single group membership?
  - id: deleteGroupMembership
    intent: Remove a user from a group
    question: How do I take someone out of a user group?
  - id: listGroups
    intent: List user groups in a workspace
    question: Which user groups exist in my workspace?
  - id: createGroup
    intent: Create a user group
    question: How do I create a new user group?
  - id: getGroup
    intent: Get a user group
    question: What are the details of a user group?
  - id: deleteGroup
    intent: Delete a user group
    question: How do I delete a user group?
  phrasing_ops: 9
  slug: mode-groups-api
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Invites API from Mode — 1 operation(s) for invites.
  name: Mode Invites API
  phrasing_intents:
  - id: createOrganizationInvite
    intent: Invite a user to a workspace
    question: How do I invite a colleague to a Mode workspace?
  phrasing_ops: 1
  slug: mode-invites-api
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Memberships API from Mode — 2 operation(s) for memberships.
  name: Mode Memberships API
  phrasing_intents:
  - id: listMemberships
    intent: List memberships in a workspace
    question: Who are the members of a workspace?
  - id: getMembership
    intent: Get a workspace membership
    question: How do I look up one membership in a workspace?
  - id: deleteMembership
    intent: Remove a workspace membership
    question: How do I remove someone from a workspace?
  phrasing_ops: 3
  slug: mode-memberships-api
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Reports API from Mode — 27 operation(s) for reports.
  name: Mode Reports API
  phrasing_intents:
  - id: listChartsInQuery
    intent: List charts in a report query
    question: Which charts are in a particular query of my report?
  - id: getChart
    intent: Get one chart from a report query
    question: How do I fetch a single chart from a report query?
  - id: listQueriesInReport
    intent: List queries in a report
    question: What queries make up a report?
  - id: createQueryInReport
    intent: Create a query in a report
    question: How do I add a new query to an existing report?
  - id: getQueryInReport
    intent: Get a query from a report
    question: How do I fetch one query from a report?
  - id: updateQueryInReport
    intent: Update a query in a report
    question: How do I change the SQL of a query in a report?
  - id: deleteQueryInReport
    intent: Delete a query from a report
    question: How do I remove a query from a report?
  - id: listQueryRunsForReportRun
    intent: List query runs for a report run
    question: Which queries were run in a particular report run?
  phrasing_ops: 42
  slug: mode-reports-api
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Spaces API from Mode — 6 operation(s) for spaces.
  name: Mode Spaces API
  phrasing_intents:
  - id: listDatasetsInSpace
    intent: List the datasets in a space
    question: Which datasets live in a particular space?
  - id: listReportsInSpace
    intent: List the reports in a space
    question: What reports are in a given space?
  - id: createSpaceMemberships
    intent: Add a member to a space
    question: How do I invite someone to a space?
  - id: listSpaceMemberships
    intent: List the members of a space
    question: Who has access to a particular space?
  - id: getSpaceMembership
    intent: Get a space membership
    question: What role does a specific member hold in a space?
  - id: deleteSpaceMembership
    intent: Remove a member from a space
    question: How do I remove someone from a space?
  - id: listCollections
    intent: List the collections in a workspace
    question: Which collections are in my workspace?
  - id: createCollection
    intent: Create a collection
    question: How do I create a new collection in my workspace?
  phrasing_ops: 11
  slug: mode-spaces-api
- baseURL: https://app.mode.com/api
  baseurl_source: declared
  description: The Verify API from Mode — 1 operation(s) for verify.
  name: Mode Verify API
  phrasing_intents:
  - id: verifyCurrentUser
    intent: Check that my API token is valid
    question: Is my API token still working?
  phrasing_ops: 1
  slug: mode-verify-api
artifact_total: 31
collections:
- collection_type: open
  name: Mode Account API
  slug: open-mode-account-api
- collection_type: open
  name: Mode Account Audit Logs API
  slug: open-mode-audit-logs-api
- collection_type: open
  name: Mode Account Data Sources API
  slug: open-mode-data-sources-api
- collection_type: open
  name: Mode Account Datasets API
  slug: open-mode-datasets-api
- collection_type: open
  name: Mode Account Definitions API
  slug: open-mode-definitions-api
- collection_type: open
  name: Mode Account Groups API
  slug: open-mode-groups-api
- collection_type: open
  name: Mode Account Invites API
  slug: open-mode-invites-api
- collection_type: open
  name: Mode Account Memberships API
  slug: open-mode-memberships-api
- collection_type: open
  name: Mode Account Reports API
  slug: open-mode-reports-api
- collection_type: open
  name: Mode Account Spaces API
  slug: open-mode-spaces-api
- collection_type: open
  name: Mode Account Verify API
  slug: open-mode-verify-api
common:
- group: commercial
  href: https://artifacts.apis.io/mode/plans/mode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mode-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mode/capabilities/mode-capability-edges.yml
  title: Mode Business Capability Map
  type: CapabilityMap
  url: capabilities/mode-capability-edges.yml
- group: other
  title: ThoughtSpot
  type: ParentCompany
  url: https://apis.io/providers/thoughtspot/
- group: other
  href: https://artifacts.apis.io/mode/overlays/mode-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mode-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://mode.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mode.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://mode.com/developer/api-reference/introduction/
- group: docs
  title: ''
  type: APIReference
  url: https://mode.com/developer/api-reference/introduction/
- group: start
  title: ''
  type: GettingStarted
  url: https://mode.com/developer/api-reference/introduction/
- group: operate
  title: ''
  type: Support
  url: https://mode.com/help/
- group: company
  title: ''
  type: Blog
  url: https://mode.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mode
- group: operate
  title: ''
  type: StatusPage
  url: https://status.modeanalytics.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://mode.com/compare-plans/
- group: start
  title: ''
  type: Login
  url: https://app.mode.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mode.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mode.com/legal/privacy/
- group: auth
  href: https://artifacts.apis.io/mode/authentication/mode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mode-authentication.yml
- group: design
  href: https://artifacts.apis.io/mode/errors/mode-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mode-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mode/lifecycle/mode-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mode-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mode/conventions/mode-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mode-conventions.yml
- group: design
  href: https://artifacts.apis.io/mode/conformance/mode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mode-conformance.yml
- group: design
  href: https://artifacts.apis.io/mode/data-model/mode-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mode-data-model.yml
- group: agent
  href: https://artifacts.apis.io/mode/mcp/mode-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mode-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mode/agentic-access/mode-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mode-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/mode/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mode/llms/mode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mode-llms.txt
- group: auth
  href: https://artifacts.apis.io/mode/security/mode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mode-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mode/terms/mode-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mode-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mode/privacy/mode-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mode-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mode/eligibility/mode-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mode-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mode/data-license/mode-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mode-data-license.yml
created: '2026-07-17'
description: Mode is a collaborative business intelligence and analytics platform that unites data and business teams around a single analytical workflow. Built by analysts for analysts, Mode combines ad hoc SQL exploration, Python and R notebooks, interactive dashboards, self-serve reporting, and custom data applications on top of connected data warehouses. Mode was acquired by ThoughtSpot in 2023 and positions itself as the intelligence layer for the modern data stack. Mode exposes a REST API (documented at its Developer Hub) for programmatic management of workspaces, users, collections, data sources, reports, queries, charts, datasets, definitions, exports, report schedules, and subscriptions. The API uses HTTP Basic authentication with workspace or personal API tokens and returns HAL+JSON, and is available to workspaces on a paid Mode Business plan.
finops:
- has_sources: true
  method: derived
  name: Mode Finops
  primary_unit: ''
  service_category: ''
  slug: mode-finops
  template: true
image: https://avatars.githubusercontent.com/u/5306870?v=4
layout: provider
modified: '2026-07-20'
name: Mode
nav: Providers
network: true
overview: 'Mode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Audit Logs API, Data Sources API, and 8 more. Tagged areas include Company, Enterprise, Business Intelligence, Analytics, and Data.


  The Mode catalog on APIs.io includes 1 Spectral governance ruleset.


  Mode''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 25 more developer resources.'
plans:
- name: Mode Plans Pricing
  plan_count: 3
  slug: mode-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Mode API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 8
  slug: mode-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.37
  coverage:
    artifact_dirs: 33
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 54.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mode/mode-2026-08-07T183917.png
security:
- kind: authentication
  name: Mode Authentication
  slug: mode-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mode Domain Security
  slug: mode-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: Explore Mode data sources and run datasets
  slug: mode-manage-data-sources-and-datasets
  url: https://artifacts.apis.io/mode/skills/mode-manage-data-sources-and-datasets.md
- name: Run a Mode report and download its results
  slug: mode-run-report-and-download-results
  url: https://artifacts.apis.io/mode/skills/mode-run-report-and-download-results.md
- name: Schedule a Mode report and manage subscriptions
  slug: mode-schedule-and-subscribe-report
  url: https://artifacts.apis.io/mode/skills/mode-schedule-and-subscribe-report.md
slug: mode
tags:
- Company
- Enterprise
- Business Intelligence
- Analytics
- Data
- Reporting
- Dashboards
- SQL
- Data Stack
website: https://mode.com
---
