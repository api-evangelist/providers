---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: List and inspect team agent connections (third-party REST API bindings).
  name: Quadratic Agent Connections API
  phrasing_intents:
  - id: listAgentConnections
    intent: List ready agent connections
    question: Which agent connections have been set up and are ready to use?
  - id: getAgentConnection
    intent: Get an agent connection's plan and schema
    question: What plan and API schema does a specific agent connection have?
  phrasing_ops: 2
  slug: quadratic-agent-connections-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Identity for the calling token.
  name: Quadratic Auth API
  phrasing_intents:
  - id: getMe
    intent: Get the user behind my API token
    question: Which user account does my current API token belong to?
  phrasing_ops: 1
  slug: quadratic-auth-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Read and write cell values, code, formulas, formats, borders, and merges.
  name: Quadratic Cells API
  phrasing_intents:
  - id: getCells
    intent: Read values for a cell selection
    question: How do I read the values of a range of cells in a spreadsheet file?
  - id: setCellValues
    intent: Write a block of values into cells
    question: How do I paste a block of values into a spreadsheet starting at a given cell?
  - id: deleteCells
    intent: Clear the contents of cells
    question: How do I clear all the values out of a range of cells?
  - id: setBorders
    intent: Apply borders to a range of cells
    question: How do I draw top and bottom borders around a whole column at once?
  - id: getCodeCell
    intent: Get a code cell's source and computed value
    question: How do I fetch both the source code and computed output of a single code cell?
  - id: setCodeCell
    intent: Create or update a code cell
    question: How do I add a Python or JavaScript code cell to a spreadsheet?
  - id: rerunCode
    intent: Re-run code cells in a spreadsheet
    question: How do I re-execute all the code cells in a spreadsheet?
  - id: getDependencies
    intent: List formula or code dependencies
    question: Which cells feed into a given formula cell?
  phrasing_ops: 16
  slug: quadratic-cells-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Insert, delete, and resize columns and rows.
  name: Quadratic Columns and rows API
  phrasing_intents:
  - id: insertColumns
    intent: Insert columns into a sheet
    question: How do I insert new columns into a spreadsheet?
  - id: deleteColumns
    intent: Delete columns from a sheet
    question: How do I remove columns from a spreadsheet?
  - id: setDefaultColumnWidth
    intent: Set the default column width
    question: How do I set a default width for columns that haven't been resized?
  - id: resizeColumns
    intent: Resize specific columns to a width
    question: How do I resize certain columns to a specific pixel width?
  - id: insertRows
    intent: Insert rows into a sheet
    question: How do I insert new rows into a spreadsheet?
  - id: deleteRows
    intent: Delete rows from a sheet
    question: How do I remove rows from a spreadsheet?
  - id: setDefaultRowHeight
    intent: Set the default row height
    question: How do I set a default height for rows that haven't been resized?
  - id: resizeRows
    intent: Resize specific rows to a height
    question: How do I resize certain rows to a specific pixel height?
  phrasing_ops: 8
  slug: quadratic-columns-and-rows-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Manage conditional-format rules.
  name: Quadratic Conditional formats API
  phrasing_intents:
  - id: getConditionalFormats
    intent: List conditional-format rules on a sheet
    question: What conditional formatting rules are set on a sheet in my spreadsheet?
  - id: updateConditionalFormats
    intent: Create, update or delete conditional-format rules
    question: How do I add a highlight rule that turns cells red when a value is negative?
  phrasing_ops: 2
  slug: quadratic-conditional-formats-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Fetch schemas from registered DB connections.
  name: Quadratic Connections API
  phrasing_intents:
  - id: getConnectionSchemas
    intent: Fetch database schemas for connections
    question: How do I get the database schemas for my connections?
  phrasing_ops: 1
  slug: quadratic-connections-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Read-only exploration of file structure and contents.
  name: Quadratic Context, outline, search API
  phrasing_intents:
  - id: getContext
    intent: Summarize a spreadsheet's sheets and tables
    question: How do I get a quick summary of what's in a spreadsheet?
  - id: readData
    intent: Read a tabular slice of cell data
    question: How do I pull a large block of tabular data out of a spreadsheet?
  - id: getOutline
    intent: Get a structural outline of a spreadsheet
    question: What sheets, tables and named ranges does a spreadsheet have?
  - id: textSearch
    intent: Search cell values for text
    question: How do I find a value anywhere in a spreadsheet?
  phrasing_ops: 4
  slug: quadratic-context-outline-search-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: OpenAPI spec and Scalar viewer.
  name: Quadratic Documentation API
  phrasing_intents:
  - id: openapiSpec
    intent: Get the developer API spec
    question: Where is the OpenAPI spec for the Quadratic developer API?
  phrasing_ops: 1
  slug: quadratic-documentation-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Create, list, fetch, and import files.
  name: Quadratic Files API
  phrasing_intents:
  - id: listFiles
    intent: List files across all teams
    question: Which spreadsheets can I see across every team I belong to?
  - id: createFile
    intent: Create a blank file
    question: How do I create a new empty spreadsheet?
  - id: importNewFile
    intent: Create and import a file from bytes
    question: Can I upload a CSV and get a new spreadsheet in one step?
  - id: getFile
    intent: Get a file's metadata
    question: What metadata is stored for a file?
  - id: importIntoFile
    intent: Import bytes into an existing file
    question: How do I add a CSV to an existing spreadsheet?
  phrasing_ops: 5
  slug: quadratic-files-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Liveness probes.
  name: Quadratic Health API
  phrasing_intents:
  - id: health
    intent: Check the service health
    question: Is the Quadratic service up and responding?
  phrasing_ops: 1
  slug: quadratic-health-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Undo, redo, and atomic batches of actions.
  name: Quadratic History API
  phrasing_intents:
  - id: batch
    intent: Run a batch of actions on a file
    question: How do I run several edits on a spreadsheet in one request?
  - id: redo
    intent: Re-apply undone operations
    question: How do I bring back the last few operations I undid?
  - id: undo
    intent: Undo recent operations
    question: How do I undo the last few changes to a spreadsheet?
  phrasing_ops: 3
  slug: quadratic-history-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Add, rename, delete, reorder, and recolor sheets.
  name: Quadratic Sheets API
  phrasing_intents:
  - id: listSheets
    intent: List sheets in a spreadsheet file
    question: Which sheets are in my spreadsheet file?
  - id: addSheet
    intent: Add a new sheet to a spreadsheet
    question: How do I add a blank sheet to a spreadsheet?
  - id: colorSheets
    intent: Color sheet tabs
    question: Can I change the color of several sheet tabs at once?
  - id: duplicateSheet
    intent: Duplicate a spreadsheet sheet
    question: How do I copy an existing sheet into a new one?
  - id: moveSheet
    intent: Reorder a sheet within a file
    question: How do I move a sheet to the very end of its file?
  - id: deleteSheet
    intent: Delete a spreadsheet sheet
    question: How do I delete a sheet from a spreadsheet?
  - id: renameSheet
    intent: Rename a spreadsheet sheet
    question: How do I rename an existing sheet?
  - id: setFrozenPanes
    intent: Pin rows and columns on a sheet
    question: How do I freeze the first few rows of a sheet?
  phrasing_ops: 8
  slug: quadratic-sheets-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Create, configure, and manage data tables.
  name: Quadratic Tables API
  phrasing_intents:
  - id: addTable
    intent: Create a new table on a sheet
    question: How do I add a new data table to a spreadsheet sheet?
  - id: tableMeta
    intent: Update table metadata
    question: How do I hide a table's column headers or change its name?
  - id: tableColumnSettings
    intent: Rename or hide columns in a table
    question: How do I rename a column in a table?
  - id: convertToTable
    intent: Convert a cell range into a table
    question: How do I turn a plain range of cells into a structured table?
  phrasing_ops: 4
  slug: quadratic-tables-api
- baseURL: https://developer-api.quadratichq.com
  baseurl_source: declared
  description: Manage cell validation rules.
  name: Quadratic Validations API
  phrasing_intents:
  - id: listValidations
    intent: List data validation rules on a file
    question: Which data validation rules are set on a spreadsheet file?
  - id: removeValidation
    intent: Remove data validation rules from a selection
    question: How do I clear data validation rules from a range of cells?
  - id: addListValidation
    intent: Add a list-of-values validation
    question: How do I restrict a column to a fixed list of values?
  - id: addLogicalValidation
    intent: Add a true/false validation
    question: How do I make a cell accept only true or false?
  phrasing_ops: 4
  slug: quadratic-validations-api
artifact_total: 38
collections:
- collection_type: open
  name: Quadratic Developer Agent Connections API
  slug: open-quadratic-agent-connections-api
- collection_type: open
  name: Quadratic Developer Agent Connections Auth API
  slug: open-quadratic-auth-api
- collection_type: open
  name: Quadratic Developer Agent Connections Cells API
  slug: open-quadratic-cells-api
- collection_type: open
  name: Quadratic Developer Agent Connections Columns and rows API
  slug: open-quadratic-columns-and-rows-api
- collection_type: open
  name: Quadratic Developer Agent Connections Conditional formats API
  slug: open-quadratic-conditional-formats-api
- collection_type: open
  name: Quadratic Developer Agent Connections API
  slug: open-quadratic-connections-api
- collection_type: open
  name: Quadratic Developer Agent Connections Context, outline, search API
  slug: open-quadratic-context-outline-search-api
- collection_type: open
  name: Quadratic Developer Agent Connections Documentation API
  slug: open-quadratic-documentation-api
- collection_type: open
  name: Quadratic Developer Agent Connections Files API
  slug: open-quadratic-files-api
- collection_type: open
  name: Quadratic Developer Agent Connections Health API
  slug: open-quadratic-health-api
- collection_type: open
  name: Quadratic Developer Agent Connections History API
  slug: open-quadratic-history-api
- collection_type: open
  name: Quadratic Developer Agent Connections Sheets API
  slug: open-quadratic-sheets-api
- collection_type: open
  name: Quadratic Developer Agent Connections Tables API
  slug: open-quadratic-tables-api
- collection_type: open
  name: Quadratic Developer Agent Connections Validations API
  slug: open-quadratic-validations-api
common:
- group: commercial
  href: https://artifacts.apis.io/quadratic/plans/quadratic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quadratic-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/quadratic/overlays/quadratic-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/quadratic-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.quadratichq.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.quadratichq.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quadratichq.com
- group: docs
  title: ''
  type: APIReference
  url: https://www.quadratichq.com/spreadsheet-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.quadratichq.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.quadratichq.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quadratichq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quadratichq.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.quadratichq.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quadratichq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quadratichq.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quadratichq.com
- group: design
  href: https://artifacts.apis.io/quadratic/lifecycle/quadratic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quadratic-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/quadratic/mcp/quadratic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quadratic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quadratic/llms/quadratic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quadratic-llms.txt
- group: build
  href: https://artifacts.apis.io/quadratic/packages/quadratic-packages.yml
  title: ''
  type: Packages
  url: packages/quadratic-packages.yml
- group: build
  href: https://artifacts.apis.io/quadratic/packages/quadratic-packages.yml
  title: ''
  type: SDKs
  url: packages/quadratic-packages.yml
- group: design
  href: https://artifacts.apis.io/quadratic/conventions/quadratic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quadratic-conventions.yml
- group: design
  href: https://artifacts.apis.io/quadratic/data-model/quadratic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quadratic-data-model.yml
- group: design
  href: https://artifacts.apis.io/quadratic/conformance/quadratic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quadratic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/quadratic/authentication/quadratic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quadratic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quadratic/security/quadratic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quadratic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quadratic/security/quadratic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quadratic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quadratic/security/quadratic-trust-center.yml
  title: ''
  type: Compliance
  url: security/quadratic-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/quadratic/well-known/quadratic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quadratic-well-known.yml
- group: agent
  href: https://artifacts.apis.io/quadratic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/quadratichq/quadratic-mcp-plugin
created: '2026-07-17'
description: Quadratic is an AI-native infinite spreadsheet that combines Python, SQL, JavaScript, formulas, and AI agents on a single canvas, with live connections to databases like PostgreSQL, MySQL, BigQuery, and Snowflake. Its token-authenticated Developer (Spreadsheet) API and remote MCP server let agents and applications programmatically read and write cells, run code and SQL, build tables, and orchestrate spreadsheets.
finops:
- has_sources: true
  method: derived
  name: Quadratic Finops
  primary_unit: user/month, billed annually
  service_category: ''
  slug: quadratic-finops
  template: false
image: https://www.quadratichq.com/images/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP.
  name: Quadratic MCP Server
  slug: quadratic-mcp-server
modified: '2026-07-20'
name: Quadratic
nav: Providers
network: true
overview: 'Quadratic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agent Connections API, Auth API, Cells API, and 11 more. Tagged areas include Company, Artificial Intelligence, Spreadsheets, Analytics, and Data.


  The Quadratic catalog on APIs.io includes 1 Spectral governance ruleset.


  Quadratic''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 22 more developer resources.'
plans:
- name: Quadratic Plans Pricing
  plan_count: 4
  slug: quadratic-plans-pricing
- name: Quadratic Price Estimates
  plan_count: 0
  slug: quadratic-price-estimates
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Quadratic API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 9
  slug: quadratic-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.09
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 57.7
    developer_ergonomics: 66.9
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 56.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quadratic/quadratic-2026-08-17T081429.png
security:
- kind: authentication
  name: Quadratic Authentication
  slug: quadratic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Quadratic Domain Security
  slug: quadratic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Quadratic Trust Center
  slug: quadratic-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 2
skills:
- name: read-quadratic-spreadsheet
  slug: quadratic-read-spreadsheet
  url: https://artifacts.apis.io/quadratic/skills/quadratic-read-spreadsheet.md
- name: write-quadratic-cells-and-code
  slug: quadratic-write-and-compute
  url: https://artifacts.apis.io/quadratic/skills/quadratic-write-and-compute.md
slug: quadratic
tags:
- Company
- Artificial Intelligence
- Spreadsheets
- Analytics
- Data
- Developer Tools
- MCP
- Productivity
website: https://www.quadratichq.com
---
