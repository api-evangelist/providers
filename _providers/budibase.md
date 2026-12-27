---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: Budibase Agentic Access
  operation_count: 67
  slug: budibase-agentic-access
  summary_line: 67 operations · 43 acting
api_count: 1
apis:
- baseURL: https://budibase.app/api/public/v1
  baseurl_source: declared
  description: Manage Budibase applications.
  name: Budibase Applications API
  phrasing_intents:
  - id: searchApplications
    intent: Search applications by name
    question: How do I find an application by its name?
  - id: createApplication
    intent: Create an application
    question: How do I create a new app in Budibase?
  - id: getApplication
    intent: Get an application (legacy)
    question: How do I look up an app by its ID using the older app endpoint?
  - id: updateApplication
    intent: Rename an application (legacy)
    question: How do I rename an app using the older app update call?
  - id: deleteApplication
    intent: Delete an application (legacy)
    question: How do I delete an app using the older app endpoint?
  - id: publishApplication
    intent: Publish an application (legacy)
    question: How do I publish an app using the older app endpoint?
  - id: unpublishApplication
    intent: Unpublish an application (legacy)
    question: How do I unpublish an app using the older app endpoint?
  - id: exportApplication
    intent: Export an application
    question: How do I download a copy of my app for backup or transfer?
  phrasing_ops: 17
  slug: budibase-applications-api
- baseURL: https://budibase.app/api/public/v1
  baseurl_source: declared
  description: Execute and search queries.
  name: Budibase Queries API
  phrasing_intents:
  - id: searchQueries
    intent: Search app queries by name
    question: How do I find a query by name in my Budibase app?
  - id: executeQuery
    intent: Run a query by ID
    question: How do I run a saved query by its ID?
  - id: queryExecute
    intent: Execute a query by its ID
    question: How do I execute a query using its ID?
  - id: querySearch
    intent: Search queries by name in an app
    question: How do I search queries by name within a specific app?
  phrasing_ops: 4
  slug: budibase-queries-api
- baseURL: https://budibase.app/api/public/v1
  baseurl_source: declared
  description: Manage rows inside a table.
  name: Budibase Rows API
  phrasing_intents:
  - id: searchRows
    intent: Search rows in a table (legacy)
    question: How do I find rows in a table with the older search endpoint?
  - id: createRow
    intent: Create a row in a table (legacy)
    question: How do I add a row to a table with the older create endpoint?
  - id: getRow
    intent: Retrieve a row by ID (legacy)
    question: How do I fetch a single row from a table with the older endpoint?
  - id: updateRow
    intent: Update a row (legacy)
    question: How do I update a row in a table with the older update endpoint?
  - id: deleteRow
    intent: Delete a row (legacy)
    question: How do I delete a row from a table with the older delete endpoint?
  - id: rowCreate
    intent: Create a row in a table
    question: How do I add a row to a table in my app?
  - id: rowUpdate
    intent: Update a row in a table
    question: How do I edit a row in a table?
  - id: rowDestroy
    intent: Delete a row in a table
    question: How do I delete a row from a table?
  phrasing_ops: 11
  slug: budibase-rows-api
- baseURL: https://budibase.app/api/public/v1
  baseurl_source: declared
  description: Manage data tables inside an application.
  name: Budibase Tables API
  phrasing_intents:
  - id: searchTables
    intent: Search tables by name
    question: How do I search my Budibase tables by name?
  - id: createTable
    intent: Create a new table with a schema
    question: How do I create a new table with its own schema?
  - id: getTable
    intent: Get a table by ID
    question: How do I fetch one table's definition by its ID?
  - id: updateTable
    intent: Update a table's schema
    question: How do I change the schema of an existing table?
  - id: deleteTable
    intent: Delete a table using its id
    question: How do I permanently delete a table using its id?
  - id: tableUpdate
    intent: Update a table by ID
    question: How do I change a table's schema by its ID?
  - id: tableDestroy
    intent: Delete an internal or external table in an app
    question: How do I delete an internal or external table from a specific app?
  - id: tableGetById
    intent: Look up a table by ID
    question: How do I look up a table by its ID?
  phrasing_ops: 9
  slug: budibase-tables-api
- baseURL: https://budibase.app/api/public/v1
  baseurl_source: declared
  description: Manage Budibase users.
  name: Budibase Users API
  phrasing_intents:
  - id: searchUsers
    intent: Search users by name
    question: How do I find a user by name in the user directory?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to the app?
  - id: getUser
    intent: Get a user by ID
    question: How do I look up a single user's details by ID?
  - id: updateUser
    intent: Update a user's email and roles
    question: How do I change an existing user's email address?
  - id: deleteUser
    intent: Delete a user by ID
    question: How do I remove a user from the app by their ID?
  - id: userUpdate
    intent: Update a user's name, status and roles
    question: How do I change a user's first and last name?
  - id: userDestroy
    intent: Delete a user
    question: How do I remove a user from my app?
  - id: userGetById
    intent: Get a user by user ID
    question: How do I fetch a user's record using the user ID path?
  phrasing_ops: 9
  slug: budibase-users-api
- baseURL: https://budibase.app/api/public/v1
  baseurl_source: declared
  description: The metrics API from Budibase — 1 operation(s) for metrics.
  name: Budibase Metrics API
  phrasing_intents:
  - id: metricsGet
    intent: Get Budibase tenant metrics
    question: How do I export Budibase tenant metrics for Prometheus?
  phrasing_ops: 1
  slug: budibase-metrics-api
- baseURL: https://budibase.app/api/public/v1
  baseurl_source: declared
  description: The roles API from Budibase — 2 operation(s) for roles.
  name: Budibase Roles API
  phrasing_intents:
  - id: roleAssign
    intent: Assign roles to users
    question: How do I give a per-app role to several users at once?
  - id: roleUnAssign
    intent: Remove roles from users
    question: How do I take a per-app role away from several users?
  phrasing_ops: 2
  slug: budibase-roles-api
- baseURL: https://budibase.app/api/public/v1
  baseurl_source: declared
  description: The views API from Budibase — 3 operation(s) for views.
  name: Budibase Views API
  phrasing_intents:
  - id: viewCreate
    intent: Create a view on a table
    question: How do I create a new view on an internal or external table?
  - id: viewUpdate
    intent: Update a view
    question: How do I change the query or sort on an existing view?
  - id: viewDestroy
    intent: Delete a view
    question: How do I delete a view I no longer need?
  - id: viewGetById
    intent: Get a view
    question: How do I look up a single view by its ID?
  - id: viewSearch
    intent: Search views by name
    question: How do I find views whose name starts with a word?
  phrasing_ops: 5
  slug: budibase-views-api
- baseURL: https://budibase.app/api/public/v1
  baseurl_source: declared
  description: The workspaces API from Budibase — 7 operation(s) for workspaces.
  name: Budibase Workspaces API
  phrasing_intents:
  - id: workspaceCreate
    intent: Create a workspace
    question: How do I create a new workspace for my app?
  - id: workspaceUpdate
    intent: Update a workspace's name or URL
    question: Can I rename an existing workspace?
  - id: workspaceDestroy
    intent: Delete a workspace
    question: How do I delete a workspace I no longer use?
  - id: workspaceGetById
    intent: Get a workspace
    question: What are the details of one workspace?
  - id: workspacePublish
    intent: Publish a workspace
    question: How do I publish a workspace so it's live?
  - id: workspaceUnpublish
    intent: Unpublish a workspace
    question: How do I unpublish a workspace so it's no longer live?
  - id: workspaceImport
    intent: Import an app export into a workspace
    question: How do I import an exported app into an existing workspace?
  - id: workspaceExport
    intent: Export a workspace
    question: How do I export my workspace as a file?
  phrasing_ops: 9
  slug: budibase-workspaces-api
artifact_total: 37
asyncapis:
- description: ''
  name: Budibase Webhooks
  slug: budibase-webhooks
collections:
- collection_type: open
  name: Budibase Public Applications API
  slug: open-budibase-applications-api
- collection_type: open
  name: Budibase Public Applications Queries API
  slug: open-budibase-queries-api
- collection_type: open
  name: Budibase Public Applications Rows API
  slug: open-budibase-rows-api
- collection_type: open
  name: Budibase Public Applications Tables API
  slug: open-budibase-tables-api
- collection_type: open
  name: Budibase Public Applications Users API
  slug: open-budibase-users-api
- collection_type: open
  name: Budibase Public API
  slug: open-budibase
common:
- group: commercial
  href: https://artifacts.apis.io/budibase/finops/budibase-finops.yml
  title: ''
  type: FinOps
  url: finops/budibase-finops.yml
- group: other
  href: https://artifacts.apis.io/budibase/capabilities/budibase-capability-edges.yml
  title: Budibase Business Capability Map
  type: CapabilityMap
  url: capabilities/budibase-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/budibase/budibase/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/budibase/budibase/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Budibase/budibase/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Budibase/budibase/blob/master/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Budibase/budibase/blob/master/.github/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/budibase/agentic-access/budibase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/budibase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/budibase/security/budibase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/budibase-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/budibase/security/budibase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/budibase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/budibase/authentication/budibase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/budibase-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/budibase
- group: company
  title: ''
  type: Website
  url: https://budibase.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.budibase.com
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/budibase/budibase
- group: company
  title: ''
  type: Blog
  url: https://budibase.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://budibase.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://budibase.com/changelog
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/budibase-733030666647765003
- group: start
  title: ''
  type: Signup
  url: https://account.budibase.app/register
- group: start
  title: ''
  type: Login
  url: https://account.budibase.app/auth/login
- group: operate
  title: ''
  type: Support
  url: https://budibase.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://budibase.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://budibase.com/privacy
- group: build
  title: ''
  type: Integrations
  url: https://budibase.com/product/connections
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.budibase.com/llms.txt
- group: build
  href: https://artifacts.apis.io/budibase/packages/budibase-packages.yml
  title: ''
  type: Packages
  url: packages/budibase-packages.yml
- group: build
  href: https://artifacts.apis.io/budibase/packages/budibase-packages.yml
  title: ''
  type: SDKs
  url: packages/budibase-packages.yml
- group: build
  href: https://artifacts.apis.io/budibase/cli/budibase-cli.yml
  title: ''
  type: CLI
  url: cli/budibase-cli.yml
- group: design
  href: https://artifacts.apis.io/budibase/components/budibase-components.yml
  title: ''
  type: Components
  url: components/budibase-components.yml
- group: design
  href: https://artifacts.apis.io/budibase/conventions/budibase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/budibase-conventions.yml
- group: design
  href: https://artifacts.apis.io/budibase/errors/budibase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/budibase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/budibase/data-model/budibase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/budibase-data-model.yml
- group: operate
  href: https://artifacts.apis.io/budibase/rate-limits/budibase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/budibase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/budibase/plans/budibase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/budibase-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/budibase/lifecycle/budibase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/budibase-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.budibase.com
- group: operate
  href: https://artifacts.apis.io/budibase/changelog/budibase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/budibase-changelog.yml
- group: design
  href: https://artifacts.apis.io/budibase/conformance/budibase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/budibase-conformance.yml
- group: auth
  href: https://artifacts.apis.io/budibase/conformance/budibase-conformance.yml
  title: ''
  type: Compliance
  url: conformance/budibase-conformance.yml
- group: auth
  href: https://artifacts.apis.io/budibase/security/budibase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/budibase-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Budibase/budibase/security/advisories/new
- group: design
  href: https://artifacts.apis.io/budibase/asyncapi/budibase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/budibase-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/budibase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/budibase/mcp/budibase-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/budibase-mcp.yml
- group: other
  href: https://artifacts.apis.io/budibase/overlays/budibase-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/budibase-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/budibase/llms/budibase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/budibase-llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://docs.budibase.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.budibase.com/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.budibase.com/docs/public-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Budibase
- group: commercial
  href: https://artifacts.apis.io/budibase/terms/budibase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/budibase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/budibase/privacy/budibase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/budibase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/budibase/compliance/budibase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/budibase-compliance.yml
- group: other
  href: https://artifacts.apis.io/budibase/eligibility/budibase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/budibase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/budibase/ai-preferences/budibase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/budibase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/budibase/data-license/budibase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/budibase-data-license.yml
created: '2026-03-27'
description: Budibase is an open source low-code platform for building AI agents, internal tools, and workflow automations. It enables teams to connect databases, spreadsheets, and business systems, then build applications and automations on top without extensive coding. Used by over 300,000 teams ranging from SMEs to government organizations, Budibase accelerates the delivery of internal business applications and process automation.
features:
- features:
  - PostgreSQL
  - MySQL
  - MongoDB
  - REST APIs
  - Google Sheets
  - Airtable
  - S3
  - Redis
  - CouchDB
  - Oracle
  - Microsoft SQL Server
  name: Data Sources
  url: https://budibase.com/product/connections
- features:
  - Drag-and-Drop UI Builder
  - Pre-Built Components
  - Custom JavaScript
  - Responsive Layouts
  - Multi-Page Apps
  - Screen Templates
  - Role-Based Permissions
  name: App Building
  url: https://budibase.com/product/apps
- features:
  - Visual API Explorer
  - REST Endpoint Creation
  - Query Builder
  - Response Mapping
  - Authentication Configuration
  name: API Builder
  url: https://budibase.com/product/apis
- features:
  - Docker Deployment
  - Kubernetes Support
  - DigitalOcean App Platform
  - AWS Deployment
  - On-Premises Support
  - Air-Gapped Deployments
  name: Self-Hosting
  url: https://docs.budibase.com/docs/hosting-methods
finops:
- has_sources: true
  method: derived
  name: Budibase Finops
  primary_unit: subscription
  service_category: ''
  slug: budibase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/budibase.png
layout: provider
modified: '2026-09-04'
name: Budibase
nav: Providers
network: true
overview: 'Budibase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Applications API, Queries API, Rows API, and 6 more. Tagged areas include AI Agents, Automation, Internal Tools, Low-Code, and Open Source.


  The Budibase catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Budibase''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, signup flow, support, and 50 more developer resources.'
plans:
- name: Budibase Plans Pricing
  plan_count: 6
  slug: budibase-plans-pricing
- name: Budibase Price Estimates
  plan_count: 0
  slug: budibase-price-estimates
random_paper: 31
rate_limits:
- limit_count: 1
  name: Budibase Rate Limits
  slug: budibase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Budibase API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 5
  slug: budibase-rules
score:
  band: exemplar
  composite: 67.1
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
    base: 64.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.11
  coverage:
    artifact_dirs: 44
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 66.7
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/budibase/budibase-2026-06-20T173737.png
security:
- kind: authentication
  name: Budibase Authentication
  slug: budibase-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Budibase Domain Security
  slug: budibase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Budibase Vulnerability Disclosure
  slug: budibase-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Budibase Trust Center
  slug: budibase-trust-center
  summary_line: ISO 27001, GDPR, SOC 1 / SOC 2
skill_count: 3
skills:
- name: budibase-manage-users-and-roles
  slug: budibase-manage-users-and-roles
  url: https://artifacts.apis.io/budibase/skills/budibase-manage-users-and-roles.md
- name: budibase-provision-workspace-app
  slug: budibase-provision-workspace-app
  url: https://artifacts.apis.io/budibase/skills/budibase-provision-workspace-app.md
- name: budibase-read-and-write-rows
  slug: budibase-read-and-write-rows
  url: https://artifacts.apis.io/budibase/skills/budibase-read-and-write-rows.md
slug: budibase
tags:
- AI Agents
- Automation
- Internal Tools
- Low-Code
- Open Source
- Workflow Automation
use_cases:
- features:
  - Database-Connected Apps
  - CRUD Interfaces
  - Role-Based Access Control
  - Multi-Step Forms
  - Admin Panels
  - Approval Workflows
  name: Internal App Building
  url: https://budibase.com/product/apps
- features:
  - Employee Request Handling
  - Question Answering Across Channels
  - Support Ticket Triage
  - Automated Routing
  - Process Automation
  name: AI Agents
  url: https://budibase.com/product/agents
- features:
  - Approval Workflows
  - Notification Routing
  - Scheduled Automations
  - Trigger-Based Actions
  - Webhook Integrations
  - Multi-Step Pipelines
  name: Workflow Automation
  url: https://budibase.com/product/automations
- features:
  - Database Connections
  - Spreadsheet Import
  - REST API Integration
  - Data Tables
  - Schema Management
  - Data Transformations
  name: Data Management
  url: https://budibase.com/product/data
website: https://budibase.com
---
