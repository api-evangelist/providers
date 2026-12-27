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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Power Query Agentic Access
  operation_count: 13
  slug: power-query-agentic-access
  summary_line: 13 operations · 10 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: API and language reference for the M formula language used in Power Query for data transformation expressions and custom functions.
  name: Power Query M Formula Language
  slug: m-language
- description: API for building and managing custom data connectors for Power Query using the M language and Connector SDK.
  name: Power Query Connectors API
  slug: connectors-api
- description: API for managing and executing Power Query dataflows in Power Platform and Power BI for self-service ETL workflows.
  name: Power Query Dataflows API
  slug: dataflows-api
- description: Development toolkit for building custom Power Query connectors using Visual Studio Code, including project scaffolding, testing, and packaging of .mez connector files.
  name: Power Query SDK
  slug: sdk
- baseURL: https://api.fabric.microsoft.com/v1
  baseurl_source: declared
  description: The Items API from Power Query — 5 operation(s) for items.
  name: Power Query Items API
  phrasing_intents:
  - id: Items_ListDataflows
    intent: List the dataflows in a workspace
    question: How do I see every dataflow that lives in one of my Fabric workspaces?
  - id: Items_CreateDataflow
    intent: Create a new dataflow in a workspace
    question: How do I create a new Dataflow in a Fabric workspace through the API?
  - id: Items_GetDataflow
    intent: Get the properties of a dataflow
    question: How can I look up the name and description of a single dataflow by its ID?
  - id: Items_UpdateDataflow
    intent: Rename or redescribe a dataflow
    question: How do I rename an existing dataflow or change its description?
  - id: Items_DeleteDataflow
    intent: Delete a dataflow
    question: How do I remove a dataflow I no longer need from a workspace?
  - id: Items_GetDataflowDefinition
    intent: Export a dataflow's definition
    question: How can I export the full definition of a dataflow, including its mashup queries?
  - id: Items_UpdateDataflowDefinition
    intent: Replace a dataflow's definition
    question: How do I overwrite the queries and mashup definition of an existing dataflow?
  - id: Items_DiscoverDataflowParameters
    intent: List the parameters defined in a dataflow
    question: What parameters has a dataflow author defined that I can pass values for?
  phrasing_ops: 8
  slug: power-query-items-api
- baseURL: https://api.fabric.microsoft.com/v1
  baseurl_source: declared
  description: The Background Jobs API from Power Query — 4 operation(s) for background jobs.
  name: Power Query Background Jobs API
  phrasing_intents:
  - id: BackgroundJobs_ScheduleExecute
    intent: Schedule recurring refreshes of a dataflow
    question: How do I set up a recurring schedule that runs my dataflow automatically?
  - id: BackgroundJobs_ScheduleApplyChanges
    intent: Schedule recurring apply-changes jobs
    question: Can I schedule a dataflow's apply changes job to run on a recurring basis?
  - id: BackgroundJobs_RunOnDemandExecute
    intent: Run a dataflow refresh right now
    question: How do I trigger a dataflow to run immediately instead of waiting for its schedule?
  - id: BackgroundJobs_RunOnDemandApplyChanges
    intent: Apply pending dataflow changes on demand
    question: Can I run a dataflow's apply changes job once, right away, without a schedule?
  phrasing_ops: 4
  slug: power-query-background-jobs-api
- baseURL: https://api.fabric.microsoft.com/v1
  baseurl_source: declared
  description: The Query Execution API from Power Query — 1 operation(s) for query execution.
  name: Power Query Query Execution API
  phrasing_intents:
  - id: QueryExecution_ExecuteQuery
    intent: Run a query against a dataflow and get results
    question: How do I run one of a dataflow's queries and stream the result back to my app?
  phrasing_ops: 1
  slug: power-query-query-execution-api
artifact_total: 39
common:
- group: agent
  href: https://artifacts.apis.io/power-query/agentic-access/power-query-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/power-query-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/power-query/rules/power-query-rules.yml
  title: ''
  type: Spectral
  url: rules/power-query-rules.yml
- group: design
  href: https://artifacts.apis.io/power-query/json-ld/power-query-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/power-query-context.jsonld
- group: other
  href: https://artifacts.apis.io/power-query/hosts/power-query-hosts.yml
  title: ''
  type: Hosts
  url: hosts/power-query-hosts.yml
- group: other
  href: https://artifacts.apis.io/power-query/vendors/power-query-vendors.yml
  title: ''
  type: Vendors
  url: vendors/power-query-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://powerquery.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/power-query/security/power-query-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/power-query-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Microsoft/DataConnectors/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Microsoft/DataConnectors/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/microsoft/DataConnectors/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/microsoft/DataConnectors/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Microsoft/DataConnectors/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/power-query/security/power-query-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/power-query-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://app.powerbi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/power-query/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.microsoft.com/en-us/power-platform/products/power-bi/getting-started-with-power-bi
- group: company
  title: ''
  type: Blog
  url: https://powerbi.microsoft.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: operate
  title: ''
  type: Support
  url: https://powerbi.microsoft.com/en-us/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://powerbi.microsoft.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://support.fabric.microsoft.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/servicesagreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: start
  title: ''
  type: Signup
  url: https://www.microsoft.com/en-us/power-platform/products/power-bi/landing/free-account
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/powerquery
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCFp1vaKzpfvoGai0vE5VJ0w
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-change-log
- group: start
  title: ''
  type: DeveloperPortal
  url: https://learn.microsoft.com/en-us/rest/api/fabric/dataflow/items
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/powerquery-m/power-query-m-function-reference
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.fabric.microsoft.com/
- group: docs
  href: https://artifacts.apis.io/power-query/openapi/_original/power-query-fabric-dataflow-swagger.json
  title: ''
  type: OpenAPI
  url: openapi/_original/power-query-fabric-dataflow-swagger.json
- group: build
  href: https://artifacts.apis.io/power-query/examples/fabric-dataflow/
  title: ''
  type: Examples
  url: examples/fabric-dataflow/
- group: other
  href: https://artifacts.apis.io/power-query/overlays/power-query-fabric-dataflow-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/power-query-fabric-dataflow-overlay.yaml
- group: build
  href: https://artifacts.apis.io/power-query/packages/power-query-packages.yml
  title: ''
  type: Packages
  url: packages/power-query-packages.yml
- group: build
  href: https://artifacts.apis.io/power-query/packages/power-query-packages.yml
  title: ''
  type: SDKs
  url: packages/power-query-packages.yml
- group: build
  href: https://artifacts.apis.io/power-query/cli/power-query-cli.yml
  title: ''
  type: CLI
  url: cli/power-query-cli.yml
- group: agent
  href: https://artifacts.apis.io/power-query/well-known/power-query-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/power-query-well-known.yml
- group: auth
  href: https://artifacts.apis.io/power-query/well-known/power-query-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/power-query-security.txt
- group: agent
  href: https://artifacts.apis.io/power-query/mcp/power-query-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/power-query-mcp.yml
- group: build
  href: https://artifacts.apis.io/power-query/mcp/power-query-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/power-query-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/power-query/llms/power-query-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/power-query-llms.txt
- group: agent
  href: https://artifacts.apis.io/power-query/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/power-query/authentication/power-query-authentication.yml
  title: ''
  type: Authentication
  url: authentication/power-query-authentication.yml
- group: auth
  href: https://artifacts.apis.io/power-query/scopes/power-query-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/power-query-scopes.yml
- group: design
  href: https://artifacts.apis.io/power-query/conventions/power-query-conventions.yml
  title: ''
  type: Conventions
  url: conventions/power-query-conventions.yml
- group: design
  href: https://artifacts.apis.io/power-query/errors/power-query-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/power-query-problem-types.yml
- group: design
  href: https://artifacts.apis.io/power-query/data-model/power-query-data-model.yml
  title: ''
  type: DataModel
  url: data-model/power-query-data-model.yml
- group: design
  href: https://artifacts.apis.io/power-query/lifecycle/power-query-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/power-query-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/power-query/lifecycle/power-query-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/power-query-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/power-query/conformance/power-query-conformance.yml
  title: ''
  type: Conformance
  url: conformance/power-query-conformance.yml
- group: auth
  href: https://artifacts.apis.io/power-query/conformance/power-query-conformance.yml
  title: ''
  type: Compliance
  url: conformance/power-query-conformance.yml
- group: auth
  href: https://artifacts.apis.io/power-query/security/power-query-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/power-query-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/power-query/security/power-query-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/power-query-trust-center.yml
- group: start
  href: https://artifacts.apis.io/power-query/sandbox/power-query-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/power-query-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/power-query/plans/power-query-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/power-query-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/power-query/rate-limits/power-query-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/power-query-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/power-query/finops/power-query-finops.yml
  title: ''
  type: FinOps
  url: finops/power-query-finops.yml
- group: design
  href: https://artifacts.apis.io/power-query/vocabulary/power-query-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/power-query-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/power-query/changelog/power-query-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/power-query-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/power-query/terms/power-query-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/power-query-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/power-query/privacy/power-query-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/power-query-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/power-query/eligibility/power-query-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/power-query-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/power-query/ai-preferences/power-query-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/power-query-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/power-query/data-license/power-query-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/power-query-data-license.yml
created: '2024-01-01'
description: 'Power Query is Microsoft''s data connectivity and transformation engine, driven by the M formula language. It ships inside Excel, Power BI Desktop, Analysis Services, Azure Data Factory and Microsoft Fabric, and reaches 300+ data sources through built-in and custom connectors built with the MIT-licensed Power Query SDK. Its programmatic surface is the Microsoft Fabric Dataflow REST API on api.fabric.microsoft.com: thirteen Swagger-documented operations that create, read, update and delete dataflows, publish and retrieve their Power Query definitions, discover their parameters, schedule execute and applyChanges jobs, and execute an M query against a dataflow on demand. Authentication is Microsoft Entra ID OAuth 2.0 with delegated Dataflow.* and Item.* scopes layered on top of Fabric workspace roles.'
features:
- description: Powerful M formula language for complex data transformations including filtering, pivoting, merging, and custom functions.
  name: Data Transformation Engine
- description: Build custom data connectors using the Power Query SDK for connecting to any data source.
  name: Custom Connector Development
- description: Dataflows provide self-service ETL capabilities for business users without IT dependency.
  name: Self-Service ETL
- description: Pre-built connectors for databases, cloud services, files, and web APIs.
  name: 300+ Built-In Connectors
- description: Efficient data loading with incremental refresh policies for large datasets.
  name: Incremental Refresh
- description: Execute Power Query transformations programmatically in Microsoft Fabric pipelines.
  name: Microsoft Fabric Integration
finops:
- has_sources: true
  method: derived
  name: Power Query Finops
  primary_unit: user
  service_category: ''
  slug: power-query-finops
  template: false
image: /assets/icons/power-query.png
integrations:
- description: Native integration with Power BI for data preparation and visualization workflows.
  name: Power BI
- description: Built-in Power Query editor in Excel for spreadsheet-based data transformation.
  name: Microsoft Excel
- description: Mapping data flows using Power Query transformations in Azure Data Factory.
  name: Azure Data Factory
- description: Programmatic execution of Power Query in Fabric notebooks and pipelines.
  name: Microsoft Fabric
- description: Direct connectivity and query folding optimization for SQL Server databases.
  name: SQL Server
jsonld:
- class_count: 35
  name: Power Query Context
  property_count: 12
  slug: power-query-context
layout: provider
mcp_servers:
- description: Microsoft does not publish a Power Query-specific or Fabric-specific MCP server. It does operate one official, anonymous, remote MCP server — the Microsoft Learn MCP Server — which indexes the whole o
  name: Microsoft Learn MCP Server
  slug: microsoft-learn-mcp-server
modified: '2026-09-16'
name: Power Query
nav: Providers
network: true
overview: 'Power Query publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Items API, Background Jobs API, Query Execution API, and 4 more. Tagged areas include Business Intelligence, Data Integration, Data Transformation, ETL, and Microsoft.


  The Power Query catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Power Query''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, support, pricing, signup flow, and 57 more developer resources.'
plans:
- name: Power Query Plans Pricing
  plan_count: 4
  slug: power-query-plans-pricing
- name: Power Query Price Estimates
  plan_count: 0
  slug: power-query-price-estimates
random_paper: 8
rate_limits:
- limit_count: 3
  name: Power Query Rate Limits
  slug: power-query-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Power Query API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 3
  slug: power-query-rules
scopes:
- name: Power Query Scopes
  scope_count: 10
  slug: power-query-scopes
  summary_line: 10 scopes · authorization_code
score:
  band: exemplar
  composite: 74.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.98
      facet: regulatory
      mean: 13.2
      score: 39.7
      weight: 0.15
    - against: base
      contribution: 0.4
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.71
  coverage:
    artifact_dirs: 43
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 57.1
    developer_ergonomics: 80.8
    discoverability: 80.0
    operational_transparency: 83.3
  open_source:
    applies: true
    score: 75.0
  previous_composite: 74.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 39.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/power-query/power-query-2026-06-20T192025.png
security:
- kind: authentication
  name: Power Query Authentication
  slug: power-query-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Power Query Domain Security
  slug: power-query-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Power Query Vulnerability Disclosure
  slug: power-query-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Power Query Trust Center
  slug: power-query-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27701, ISO/IEC 42001, ISO 22301, ISO 9001, SOC 1, SOC 2, SOC 3, CSA STAR (attestation, certification, self-assessment), FedRAMP, FIPS 140-2, DoD IL2 / IL5, NIST 800-171, HIPAA / HITECH, HITRUST, PCI DSS, PCI 3DS, GxP / FDA CFR Title 21 Part 11, GDPR, DORA (EU), C5 (Germany), IRAP (Australia), ISMAP (Japan)
skill_count: 3
skills:
- name: power-query-execute-a-query
  slug: power-query-execute-a-query
  url: https://artifacts.apis.io/power-query/skills/power-query-execute-a-query.md
- name: power-query-publish-a-definition
  slug: power-query-publish-a-definition
  url: https://artifacts.apis.io/power-query/skills/power-query-publish-a-definition.md
- name: power-query-run-a-dataflow
  slug: power-query-run-a-dataflow
  url: https://artifacts.apis.io/power-query/skills/power-query-run-a-dataflow.md
slug: power-query
tags:
- Business Intelligence
- Data Integration
- Data Transformation
- ETL
- Microsoft
- Microsoft Fabric
- Power BI
- Dataflows
- M Language
- Data Connectors
- Self-Service ETL
use_cases:
- description: Clean, transform, and shape data from multiple sources for analytics and reporting.
  name: Data Preparation
- description: Build reusable connectors for proprietary or specialized data sources.
  name: Custom Data Connectors
- description: Create scheduled dataflows for automated data refresh and transformation workflows.
  name: Automated Data Pipelines
- description: Integrate data across Power BI, Excel, Azure Data Factory, and Microsoft Fabric.
  name: Cross-Platform Data Integration
- description: Implement data quality rules and transformations for consistent enterprise data.
  name: Data Quality Management
website: https://powerquery.microsoft.com/
---
