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
  - scopes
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
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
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
- acting_count: 11
  human_in_the_loop: 0
  name: Google Sheets Agentic Access
  operation_count: 17
  slug: google-sheets-agentic-access
  summary_line: 17 operations · 11 acting
api_count: 3
apis:
- description: Official Google-hosted remote Model Context Protocol server for Google Sheets (Developer Preview since 2026-07-13). Exposes six tools (get_values, get_spreadsheet, update_spreadsheet, update_values, u
  name: Google Sheets MCP Server
  slug: google-sheets-mcp-server
- description: The built-in Google Apps Script Spreadsheet Service allows creation, access, and modification of Google Sheets files directly from Apps Script with performance bundling and numerous classes for format
  name: Google Apps Script Spreadsheet Service
  slug: google-apps-script-spreadsheet-service
- baseURL: https://sheets.googleapis.com/v4
  baseurl_source: declared
  description: Operations on spreadsheet resources
  name: Google Sheets Spreadsheets API
  phrasing_intents:
  - id: sheets.spreadsheets.create
    intent: Create a spreadsheet
    question: How do I create a new spreadsheet with sheets and properties?
  - id: sheets.spreadsheets.get
    intent: Get a spreadsheet's properties
    question: What are the properties of a spreadsheet?
  - id: sheets.spreadsheets.getByDataFilter
    intent: Get a spreadsheet's data matching filters
    question: How do I read only the cells of a spreadsheet that match a filter?
  - id: sheets.spreadsheets.batchUpdate
    intent: Apply several updates to a spreadsheet
    question: How do I rename a sheet and add a new one in one request?
  - id: sheets.spreadsheets.developerMetadata.get
    intent: Get a developer metadata entry
    question: How do I read one developer metadata entry from a spreadsheet?
  - id: sheets.spreadsheets.developerMetadata.search
    intent: Search a spreadsheet's developer metadata
    question: How do I find developer metadata entries that match a filter?
  - id: sheets.spreadsheets.sheets.copyTo
    intent: Copy a sheet to another spreadsheet
    question: How do I copy a sheet from one spreadsheet to another?
  - id: sheets.spreadsheets.values.batchClear
    intent: Clear values in several ranges
    question: How do I clear values from multiple ranges in a spreadsheet at once?
  phrasing_ops: 17
  slug: google-sheets-spreadsheets-api
arazzos:
- description: Create a spreadsheet, append rows including a header, then bold the header row via batchUpdate.
  name: Google Sheets Append Rows and Format the Header
  slug: google-sheets-append-and-format-header-workflow
- description: Read several ranges as an archive, clear them all in one batch, then re-read to confirm they are empty.
  name: Google Sheets Archive and Clear Multiple Ranges
  slug: google-sheets-archive-and-clear-multiple-ranges-workflow
- description: Create a spreadsheet, write several ranges in one batch, then read them all back in one batch.
  name: Google Sheets Bulk Load Multiple Ranges
  slug: google-sheets-bulk-load-multiple-ranges-workflow
- description: Read a source spreadsheet, copy one of its sheets into a destination spreadsheet, then confirm the destination.
  name: Google Sheets Copy a Sheet Between Spreadsheets
  slug: google-sheets-copy-sheet-between-spreadsheets-workflow
- description: Create a new spreadsheet, append seed rows to it, then read them back.
  name: Google Sheets Create and Seed a Spreadsheet
  slug: google-sheets-create-and-seed-spreadsheet-workflow
- description: Create a spreadsheet, add a second named sheet to it, then write values into that sheet.
  name: Google Sheets Create With an Extra Sheet and Write
  slug: google-sheets-create-with-extra-sheet-and-write-workflow
- description: Create a spreadsheet, write values into a range, then read the range back to verify the write.
  name: Google Sheets Create, Write, and Verify
  slug: google-sheets-create-write-and-verify-workflow
- description: Inspect a range and branch — overwrite it in place when it already has data, otherwise append fresh rows.
  name: Google Sheets Overwrite or Append Rows
  slug: google-sheets-overwrite-or-append-rows-workflow
- description: Read the current values of a range, clear it, then write a fresh set of values into it.
  name: Google Sheets Refresh a Range
  slug: google-sheets-refresh-range-workflow
- description: Read a range and branch — write seed values only when the range has no existing data.
  name: Google Sheets Seed a Range Only If Empty
  slug: google-sheets-seed-if-empty-workflow
- description: Create a spreadsheet, attach a developer metadata tag via batchUpdate, then search for it by key.
  name: Google Sheets Tag and Find a Spreadsheet With Developer Metadata
  slug: google-sheets-tag-and-find-developer-metadata-workflow
- description: Resolve a spreadsheet via a data filter, update matching ranges by filter, then read them back by filter.
  name: Google Sheets Update and Read Values by Data Filter
  slug: google-sheets-update-and-read-by-data-filter-workflow
artifact_total: 314
collections:
- collection_type: postman
  name: Google Sheets API
  slug: postman-google-sheets
- collection_type: open
  name: Google Sheets developerMetadata API
  slug: open-google-sheets-developermetadata-api
- collection_type: open
  name: Google developerMetadata Sheets API
  slug: open-google-sheets-sheets-api
- collection_type: open
  name: Google Sheets developerMetadata Spreadsheets API
  slug: open-google-sheets-spreadsheets-api
- collection_type: open
  name: Google Sheets developerMetadata Values API
  slug: open-google-sheets-values-api
- collection_type: open
  name: Google Sheets API
  slug: open-google-sheets
common:
- group: operate
  href: https://artifacts.apis.io/google-sheets/rate-limits/google-sheets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-sheets-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/rules/google-sheets-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-sheets-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/rules/google-sheets-rules.yml
  title: ''
  type: Spectral
  url: rules/google-sheets-rules.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/rules/google-sheets-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-sheets-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/vocabulary/google-sheets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-sheets-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-sheets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/terms
- group: other
  href: https://artifacts.apis.io/google-sheets/hosts/google-sheets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-sheets-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-sheets/integrations/google-sheets-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-sheets-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  href: https://artifacts.apis.io/google-sheets/plans/google-sheets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-sheets-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/google-sheets/finops/google-sheets-finops.yml
  title: ''
  type: FinOps
  url: finops/google-sheets-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-sheets/agentic-access/google-sheets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-sheets-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-sheets/security/google-sheets-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-sheets-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-sheets/security/google-sheets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-sheets-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-sheets/authentication/google-sheets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-sheets-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-sheets/scopes/google-sheets-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-sheets-scopes.yml
- group: build
  href: https://artifacts.apis.io/google-sheets/packages/google-sheets-packages.yml
  title: ''
  type: Packages
  url: packages/google-sheets-packages.yml
- group: agent
  href: https://artifacts.apis.io/google-sheets/well-known/google-sheets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-sheets-well-known.yml
- group: agent
  href: https://artifacts.apis.io/google-sheets/llms/google-sheets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-sheets-llms.txt
- group: other
  href: https://artifacts.apis.io/google-sheets/overlays/google-sheets-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-sheets-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/google-sheets/conformance/google-sheets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-sheets-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/errors/google-sheets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-sheets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/lifecycle/google-sheets-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-sheets-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/conventions/google-sheets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-sheets-conventions.yml
- group: operate
  href: https://artifacts.apis.io/google-sheets/changelog/google-sheets-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-sheets-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/data-model/google-sheets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-sheets-data-model.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-sheets/overview
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-append-and-format-header-workflow.yml
  title: Google Sheets Append Rows and Format the Header
  type: Arazzo
  url: arazzo/google-sheets-append-and-format-header-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-archive-and-clear-multiple-ranges-workflow.yml
  title: Google Sheets Archive and Clear Multiple Ranges
  type: Arazzo
  url: arazzo/google-sheets-archive-and-clear-multiple-ranges-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-bulk-load-multiple-ranges-workflow.yml
  title: Google Sheets Bulk Load Multiple Ranges
  type: Arazzo
  url: arazzo/google-sheets-bulk-load-multiple-ranges-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-copy-sheet-between-spreadsheets-workflow.yml
  title: Google Sheets Copy a Sheet Between Spreadsheets
  type: Arazzo
  url: arazzo/google-sheets-copy-sheet-between-spreadsheets-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-create-and-seed-spreadsheet-workflow.yml
  title: Google Sheets Create and Seed a Spreadsheet
  type: Arazzo
  url: arazzo/google-sheets-create-and-seed-spreadsheet-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-create-with-extra-sheet-and-write-workflow.yml
  title: Google Sheets Create With an Extra Sheet and Write
  type: Arazzo
  url: arazzo/google-sheets-create-with-extra-sheet-and-write-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-create-write-and-verify-workflow.yml
  title: Google Sheets Create, Write, and Verify
  type: Arazzo
  url: arazzo/google-sheets-create-write-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-overwrite-or-append-rows-workflow.yml
  title: Google Sheets Overwrite or Append Rows
  type: Arazzo
  url: arazzo/google-sheets-overwrite-or-append-rows-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-refresh-range-workflow.yml
  title: Google Sheets Refresh a Range
  type: Arazzo
  url: arazzo/google-sheets-refresh-range-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-seed-if-empty-workflow.yml
  title: Google Sheets Seed a Range Only If Empty
  type: Arazzo
  url: arazzo/google-sheets-seed-if-empty-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-tag-and-find-developer-metadata-workflow.yml
  title: Google Sheets Tag and Find a Spreadsheet With Developer Metadata
  type: Arazzo
  url: arazzo/google-sheets-tag-and-find-developer-metadata-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-sheets/arazzo/google-sheets-update-and-read-by-data-filter-workflow.yml
  title: Google Sheets Update and Read Values by Data Filter
  type: Arazzo
  url: arazzo/google-sheets-update-and-read-by-data-filter-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/workspace/sheets/api
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/workspace/sheets/api/reference/rest
- group: company
  title: ''
  type: Blog
  url: https://workspace.google.com/blog/developers-practitioners
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/sheets/api/support
- group: operate
  title: ''
  type: StatusPage
  url: https://www.google.com/appsstatus/dashboard/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: Signup
  url: https://console.cloud.google.com/
- group: start
  title: ''
  type: Login
  url: https://console.cloud.google.com/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/google-sheets-api
- group: learn
  title: ''
  type: YouTube
  url: https://developers.google.com/workspace/sheets/api/videos
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/workspace/sheets/api/guides/concepts
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/sheets/api/guides/authorizing
- group: build
  title: ''
  type: SDKs
  url: https://developers.google.com/workspace/sheets/api/guides/libraries
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developers.google.com/workspace/sheets/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/workspace/sheets/api/limits
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.google.com/workspace/sheets/api/limits
- group: design
  href: https://artifacts.apis.io/google-sheets/rules/google-sheets-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/google-sheets-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/google-sheets/terms/google-sheets-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-sheets-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-sheets/eligibility/google-sheets-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-sheets-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-sheets/data-license/google-sheets-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-sheets-data-license.yml
created: '2024-01-01'
description: API for reading, writing, and formatting data in Google Sheets.
examples:
- key_count: 2
  name: Google Sheets Append Values Response Example
  slug: google-sheets-append-values-response-example
- key_count: 1
  name: Google Sheets Banded Range Example
  slug: google-sheets-banded-range-example
- key_count: 0
  name: Google Sheets Banding Properties Example
  slug: google-sheets-banding-properties-example
- key_count: 3
  name: Google Sheets Basic Filter Example
  slug: google-sheets-basic-filter-example
- key_count: 2
  name: Google Sheets Batch Clear Values By Data Filter Response Example
  slug: google-sheets-batch-clear-values-by-data-filter-response-example
- key_count: 2
  name: Google Sheets Batch Clear Values Response Example
  slug: google-sheets-batch-clear-values-response-example
- key_count: 2
  name: Google Sheets Batch Get Values By Data Filter Response Example
  slug: google-sheets-batch-get-values-by-data-filter-response-example
- key_count: 2
  name: Google Sheets Batch Get Values Response Example
  slug: google-sheets-batch-get-values-response-example
- key_count: 4
  name: Google Sheets Batch Update Spreadsheet Request Example
  slug: google-sheets-batch-update-spreadsheet-request-example
- key_count: 2
  name: Google Sheets Batch Update Spreadsheet Response Example
  slug: google-sheets-batch-update-spreadsheet-response-example
- key_count: 6
  name: Google Sheets Batch Update Values By Data Filter Response Example
  slug: google-sheets-batch-update-values-by-data-filter-response-example
- key_count: 2
  name: Google Sheets Batch Update Values Request Example
  slug: google-sheets-batch-update-values-request-example
- key_count: 6
  name: Google Sheets Batch Update Values Response Example
  slug: google-sheets-batch-update-values-response-example
- key_count: 3
  name: Google Sheets Big Query Data Source Spec Example
  slug: google-sheets-big-query-data-source-spec-example
- key_count: 2
  name: Google Sheets Boolean Condition Example
  slug: google-sheets-boolean-condition-example
- key_count: 2
  name: Google Sheets Border Example
  slug: google-sheets-border-example
- key_count: 0
  name: Google Sheets Borders Example
  slug: google-sheets-borders-example
- key_count: 4
  name: Google Sheets Cell Data Example
  slug: google-sheets-cell-data-example
- key_count: 5
  name: Google Sheets Cell Format Example
  slug: google-sheets-cell-format-example
- key_count: 2
  name: Google Sheets Clear Values Response Example
  slug: google-sheets-clear-values-response-example
- key_count: 4
  name: Google Sheets Color Example
  slug: google-sheets-color-example
- key_count: 1
  name: Google Sheets Color Style Example
  slug: google-sheets-color-style-example
- key_count: 2
  name: Google Sheets Condition Value Example
  slug: google-sheets-condition-value-example
- key_count: 3
  name: Google Sheets Conditional Format Rule Example
  slug: google-sheets-conditional-format-rule-example
- key_count: 4
  name: Google Sheets Data Execution Status Example
  slug: google-sheets-data-execution-status-example
- key_count: 1
  name: Google Sheets Data Filter Example
  slug: google-sheets-data-filter-example
- key_count: 1
  name: Google Sheets Data Filter Value Range Example
  slug: google-sheets-data-filter-value-range-example
- key_count: 1
  name: Google Sheets Data Source Column Example
  slug: google-sheets-data-source-column-example
- key_count: 1
  name: Google Sheets Data Source Column Reference Example
  slug: google-sheets-data-source-column-reference-example
- key_count: 3
  name: Google Sheets Data Source Example
  slug: google-sheets-data-source-example
- key_count: 1
  name: Google Sheets Data Source Formula Example
  slug: google-sheets-data-source-formula-example
- key_count: 2
  name: Google Sheets Data Source Parameter Example
  slug: google-sheets-data-source-parameter-example
- key_count: 6
  name: Google Sheets Data Source Refresh Schedule Example
  slug: google-sheets-data-source-refresh-schedule-example
- key_count: 2
  name: Google Sheets Data Source Sheet Properties Example
  slug: google-sheets-data-source-sheet-properties-example
- key_count: 1
  name: Google Sheets Data Source Spec Example
  slug: google-sheets-data-source-spec-example
- key_count: 6
  name: Google Sheets Data Source Table Example
  slug: google-sheets-data-source-table-example
- key_count: 3
  name: Google Sheets Data Validation Rule Example
  slug: google-sheets-data-validation-rule-example
- key_count: 0
  name: Google Sheets Date Time Render Option Example
  slug: google-sheets-date-time-render-option-example
- key_count: 4
  name: Google Sheets Developer Metadata Example
  slug: google-sheets-developer-metadata-example
- key_count: 3
  name: Google Sheets Developer Metadata Location Example
  slug: google-sheets-developer-metadata-location-example
- key_count: 6
  name: Google Sheets Developer Metadata Lookup Example
  slug: google-sheets-developer-metadata-lookup-example
- key_count: 0
  name: Google Sheets Dimension Example
  slug: google-sheets-dimension-example
- key_count: 4
  name: Google Sheets Dimension Properties Example
  slug: google-sheets-dimension-properties-example
- key_count: 3
  name: Google Sheets Dimension Range Example
  slug: google-sheets-dimension-range-example
- key_count: 2
  name: Google Sheets Embedded Chart Example
  slug: google-sheets-embedded-chart-example
- key_count: 3
  name: Google Sheets Embedded Object Position Example
  slug: google-sheets-embedded-object-position-example
- key_count: 1
  name: Google Sheets Error Response Example
  slug: google-sheets-error-response-example
- key_count: 2
  name: Google Sheets Error Value Example
  slug: google-sheets-error-value-example
- key_count: 4
  name: Google Sheets Extended Value Example
  slug: google-sheets-extended-value-example
- key_count: 1
  name: Google Sheets Filter Criteria Example
  slug: google-sheets-filter-criteria-example
- key_count: 1
  name: Google Sheets Filter Spec Example
  slug: google-sheets-filter-spec-example
- key_count: 6
  name: Google Sheets Filter View Example
  slug: google-sheets-filter-view-example
- key_count: 3
  name: Google Sheets Grid Coordinate Example
  slug: google-sheets-grid-coordinate-example
- key_count: 5
  name: Google Sheets Grid Data Example
  slug: google-sheets-grid-data-example
- key_count: 7
  name: Google Sheets Grid Properties Example
  slug: google-sheets-grid-properties-example
- key_count: 5
  name: Google Sheets Grid Range Example
  slug: google-sheets-grid-range-example
- key_count: 2
  name: Google Sheets Interpolation Point Example
  slug: google-sheets-interpolation-point-example
- key_count: 2
  name: Google Sheets Iterative Calculation Settings Example
  slug: google-sheets-iterative-calculation-settings-example
- key_count: 1
  name: Google Sheets Link Example
  slug: google-sheets-link-example
- key_count: 2
  name: Google Sheets Named Range Example
  slug: google-sheets-named-range-example
- key_count: 2
  name: Google Sheets Number Format Example
  slug: google-sheets-number-format-example
- key_count: 4
  name: Google Sheets Padding Example
  slug: google-sheets-padding-example
- key_count: 2
  name: Google Sheets Pivot Filter Criteria Example
  slug: google-sheets-pivot-filter-criteria-example
- key_count: 1
  name: Google Sheets Pivot Filter Spec Example
  slug: google-sheets-pivot-filter-spec-example
- key_count: 5
  name: Google Sheets Pivot Group Example
  slug: google-sheets-pivot-group-example
- key_count: 2
  name: Google Sheets Pivot Group Limit Example
  slug: google-sheets-pivot-group-limit-example
- key_count: 3
  name: Google Sheets Pivot Group Rule Example
  slug: google-sheets-pivot-group-rule-example
- key_count: 2
  name: Google Sheets Pivot Group Sort Value Bucket Example
  slug: google-sheets-pivot-group-sort-value-bucket-example
- key_count: 7
  name: Google Sheets Pivot Table Example
  slug: google-sheets-pivot-table-example
- key_count: 5
  name: Google Sheets Pivot Value Example
  slug: google-sheets-pivot-value-example
- key_count: 7
  name: Google Sheets Protected Range Example
  slug: google-sheets-protected-range-example
- key_count: 1
  name: Google Sheets Row Data Example
  slug: google-sheets-row-data-example
- key_count: 8
  name: Google Sheets Sheet Example
  slug: google-sheets-sheet-example
- key_count: 6
  name: Google Sheets Sheet Properties Example
  slug: google-sheets-sheet-properties-example
- key_count: 2
  name: Google Sheets Slicer Example
  slug: google-sheets-slicer-example
- key_count: 2
  name: Google Sheets Sort Spec Example
  slug: google-sheets-sort-spec-example
- key_count: 7
  name: Google Sheets Spreadsheet Example
  slug: google-sheets-spreadsheet-example
- key_count: 5
  name: Google Sheets Spreadsheet Properties Example
  slug: google-sheets-spreadsheet-properties-example
- key_count: 2
  name: Google Sheets Spreadsheet Theme Example
  slug: google-sheets-spreadsheet-theme-example
- key_count: 6
  name: Google Sheets Text Format Example
  slug: google-sheets-text-format-example
- key_count: 1
  name: Google Sheets Text Format Run Example
  slug: google-sheets-text-format-run-example
- key_count: 2
  name: Google Sheets Text Rotation Example
  slug: google-sheets-text-rotation-example
- key_count: 5
  name: Google Sheets Update Values Response Example
  slug: google-sheets-update-values-response-example
- key_count: 0
  name: Google Sheets Value Input Option Example
  slug: google-sheets-value-input-option-example
- key_count: 2
  name: Google Sheets Value Range Example
  slug: google-sheets-value-range-example
- key_count: 0
  name: Google Sheets Value Render Option Example
  slug: google-sheets-value-render-option-example
features:
- description: Create, read, update, and delete spreadsheets programmatically with full control over properties and metadata.
  name: Spreadsheet Management
- description: Read and write individual cell values, ranges, and batch operations across multiple ranges.
  name: Cell Value Operations
- description: Apply rich formatting to cells including fonts, colors, borders, alignment, and number formats.
  name: Formatting
- description: Add, remove, copy, and configure individual sheets within a spreadsheet.
  name: Sheet Management
- description: Attach custom metadata to spreadsheets, sheets, rows, and columns for application-specific data.
  name: Developer Metadata
- description: Set validation rules on cells to enforce data quality and consistency.
  name: Data Validation
- description: Apply conditional formatting rules based on cell values and formulas.
  name: Conditional Formatting
- description: Create and manage embedded charts within spreadsheets.
  name: Charts and Graphs
- description: Define and manage named ranges for easier formula references.
  name: Named Ranges
- description: Execute multiple read and write operations in a single API call for efficiency.
  name: Batch Operations
finops:
- has_sources: true
  method: derived
  name: Google Sheets Finops
  primary_unit: ''
  service_category: ''
  slug: google-sheets-finops
  template: true
image: https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png
integrations:
- description: Deep integration with Google Docs, Slides, Forms, and other Workspace applications.
  name: Google Workspace
- description: Extend Sheets functionality with custom functions, menus, and automation scripts.
  name: Google Apps Script
- description: Connect to BigQuery, Cloud Functions, and other GCP services for advanced data processing.
  name: Google Cloud Platform
- description: Connect Google Sheets to thousands of apps through Zapier automation workflows.
  name: Zapier
- description: Send notifications and updates to Slack channels based on spreadsheet changes.
  name: Slack
json_schemas:
- name: AppendValuesResponse
  property_count: 2
  slug: google-sheets-append-values-response
- name: BandedRange
  property_count: 1
  slug: google-sheets-banded-range
- name: BandingProperties
  property_count: 0
  slug: google-sheets-banding-properties
- name: BasicFilter
  property_count: 3
  slug: google-sheets-basic-filter
- name: BatchClearValuesByDataFilterResponse
  property_count: 2
  slug: google-sheets-batch-clear-values-by-data-filter-response
- name: BatchClearValuesResponse
  property_count: 2
  slug: google-sheets-batch-clear-values-response
- name: BatchGetValuesByDataFilterResponse
  property_count: 2
  slug: google-sheets-batch-get-values-by-data-filter-response
- name: BatchGetValuesResponse
  property_count: 2
  slug: google-sheets-batch-get-values-response
- name: BatchUpdateSpreadsheetRequest
  property_count: 4
  slug: google-sheets-batch-update-spreadsheet-request
- name: BatchUpdateSpreadsheetResponse
  property_count: 2
  slug: google-sheets-batch-update-spreadsheet-response
- name: BatchUpdateValuesByDataFilterResponse
  property_count: 6
  slug: google-sheets-batch-update-values-by-data-filter-response
- name: BatchUpdateValuesRequest
  property_count: 2
  slug: google-sheets-batch-update-values-request
- name: BatchUpdateValuesResponse
  property_count: 6
  slug: google-sheets-batch-update-values-response
- name: BigQueryDataSourceSpec
  property_count: 3
  slug: google-sheets-big-query-data-source-spec
- name: BooleanCondition
  property_count: 2
  slug: google-sheets-boolean-condition
- name: Border
  property_count: 2
  slug: google-sheets-border
- name: Borders
  property_count: 0
  slug: google-sheets-borders
- name: CellData
  property_count: 4
  slug: google-sheets-cell-data
- name: CellFormat
  property_count: 5
  slug: google-sheets-cell-format
- name: ClearValuesResponse
  property_count: 2
  slug: google-sheets-clear-values-response
- name: Color
  property_count: 4
  slug: google-sheets-color
- name: ColorStyle
  property_count: 1
  slug: google-sheets-color-style
- name: ConditionValue
  property_count: 2
  slug: google-sheets-condition-value
- name: ConditionalFormatRule
  property_count: 3
  slug: google-sheets-conditional-format-rule
- name: DataExecutionStatus
  property_count: 4
  slug: google-sheets-data-execution-status
- name: DataFilter
  property_count: 1
  slug: google-sheets-data-filter
- name: DataFilterValueRange
  property_count: 1
  slug: google-sheets-data-filter-value-range
- name: DataSourceColumnReference
  property_count: 1
  slug: google-sheets-data-source-column-reference
- name: DataSourceColumn
  property_count: 1
  slug: google-sheets-data-source-column
- name: DataSourceFormula
  property_count: 1
  slug: google-sheets-data-source-formula
- name: DataSourceParameter
  property_count: 2
  slug: google-sheets-data-source-parameter
- name: DataSourceRefreshSchedule
  property_count: 6
  slug: google-sheets-data-source-refresh-schedule
- name: DataSource
  property_count: 3
  slug: google-sheets-data-source
- name: DataSourceSheetProperties
  property_count: 2
  slug: google-sheets-data-source-sheet-properties
- name: DataSourceSpec
  property_count: 1
  slug: google-sheets-data-source-spec
- name: DataSourceTable
  property_count: 6
  slug: google-sheets-data-source-table
- name: DataValidationRule
  property_count: 3
  slug: google-sheets-data-validation-rule
- name: DateTimeRenderOption
  property_count: 0
  slug: google-sheets-date-time-render-option
- name: DeveloperMetadataLocation
  property_count: 3
  slug: google-sheets-developer-metadata-location
- name: DeveloperMetadataLookup
  property_count: 6
  slug: google-sheets-developer-metadata-lookup
- name: DeveloperMetadata
  property_count: 4
  slug: google-sheets-developer-metadata
- name: DimensionProperties
  property_count: 4
  slug: google-sheets-dimension-properties
- name: DimensionRange
  property_count: 3
  slug: google-sheets-dimension-range
- name: Dimension
  property_count: 0
  slug: google-sheets-dimension
- name: EmbeddedChart
  property_count: 2
  slug: google-sheets-embedded-chart
- name: EmbeddedObjectPosition
  property_count: 3
  slug: google-sheets-embedded-object-position
- name: ErrorResponse
  property_count: 1
  slug: google-sheets-error-response
- name: ErrorValue
  property_count: 2
  slug: google-sheets-error-value
- name: ExtendedValue
  property_count: 4
  slug: google-sheets-extended-value
- name: FilterCriteria
  property_count: 1
  slug: google-sheets-filter-criteria
- name: FilterSpec
  property_count: 1
  slug: google-sheets-filter-spec
- name: FilterView
  property_count: 6
  slug: google-sheets-filter-view
- name: GridCoordinate
  property_count: 3
  slug: google-sheets-grid-coordinate
- name: GridData
  property_count: 5
  slug: google-sheets-grid-data
- name: GridProperties
  property_count: 7
  slug: google-sheets-grid-properties
- name: GridRange
  property_count: 5
  slug: google-sheets-grid-range
- name: InterpolationPoint
  property_count: 2
  slug: google-sheets-interpolation-point
- name: IterativeCalculationSettings
  property_count: 2
  slug: google-sheets-iterative-calculation-settings
- name: Link
  property_count: 1
  slug: google-sheets-link
- name: NamedRange
  property_count: 2
  slug: google-sheets-named-range
- name: NumberFormat
  property_count: 2
  slug: google-sheets-number-format
- name: Padding
  property_count: 4
  slug: google-sheets-padding
- name: PivotFilterCriteria
  property_count: 2
  slug: google-sheets-pivot-filter-criteria
- name: PivotFilterSpec
  property_count: 1
  slug: google-sheets-pivot-filter-spec
- name: PivotGroupLimit
  property_count: 2
  slug: google-sheets-pivot-group-limit
- name: PivotGroupRule
  property_count: 3
  slug: google-sheets-pivot-group-rule
- name: PivotGroup
  property_count: 5
  slug: google-sheets-pivot-group
- name: PivotGroupSortValueBucket
  property_count: 2
  slug: google-sheets-pivot-group-sort-value-bucket
- name: PivotTable
  property_count: 7
  slug: google-sheets-pivot-table
- name: PivotValue
  property_count: 5
  slug: google-sheets-pivot-value
- name: ProtectedRange
  property_count: 7
  slug: google-sheets-protected-range
- name: RowData
  property_count: 1
  slug: google-sheets-row-data
- name: SheetProperties
  property_count: 6
  slug: google-sheets-sheet-properties
- name: Sheet
  property_count: 8
  slug: google-sheets-sheet
- name: Slicer
  property_count: 2
  slug: google-sheets-slicer
- name: SortSpec
  property_count: 2
  slug: google-sheets-sort-spec
- name: SpreadsheetProperties
  property_count: 5
  slug: google-sheets-spreadsheet-properties
- name: Spreadsheet
  property_count: 7
  slug: google-sheets-spreadsheet
- name: SpreadsheetTheme
  property_count: 2
  slug: google-sheets-spreadsheet-theme
- name: TextFormatRun
  property_count: 1
  slug: google-sheets-text-format-run
- name: TextFormat
  property_count: 6
  slug: google-sheets-text-format
- name: TextRotation
  property_count: 2
  slug: google-sheets-text-rotation
- name: UpdateValuesResponse
  property_count: 5
  slug: google-sheets-update-values-response
- name: ValueInputOption
  property_count: 0
  slug: google-sheets-value-input-option
- name: ValueRange
  property_count: 2
  slug: google-sheets-value-range
- name: ValueRenderOption
  property_count: 0
  slug: google-sheets-value-render-option
json_structures:
- name: Google Sheets Append Values Response Structure
  property_count: 2
  slug: google-sheets-append-values-response-structure
- name: Google Sheets Banded Range Structure
  property_count: 1
  slug: google-sheets-banded-range-structure
- name: Google Sheets Banding Properties Structure
  property_count: 0
  slug: google-sheets-banding-properties-structure
- name: Google Sheets Basic Filter Structure
  property_count: 3
  slug: google-sheets-basic-filter-structure
- name: Google Sheets Batch Clear Values By Data Filter Response Structure
  property_count: 2
  slug: google-sheets-batch-clear-values-by-data-filter-response-structure
- name: Google Sheets Batch Clear Values Response Structure
  property_count: 2
  slug: google-sheets-batch-clear-values-response-structure
- name: Google Sheets Batch Get Values By Data Filter Response Structure
  property_count: 2
  slug: google-sheets-batch-get-values-by-data-filter-response-structure
- name: Google Sheets Batch Get Values Response Structure
  property_count: 2
  slug: google-sheets-batch-get-values-response-structure
- name: Google Sheets Batch Update Spreadsheet Request Structure
  property_count: 4
  slug: google-sheets-batch-update-spreadsheet-request-structure
- name: Google Sheets Batch Update Spreadsheet Response Structure
  property_count: 2
  slug: google-sheets-batch-update-spreadsheet-response-structure
- name: Google Sheets Batch Update Values By Data Filter Response Structure
  property_count: 6
  slug: google-sheets-batch-update-values-by-data-filter-response-structure
- name: Google Sheets Batch Update Values Request Structure
  property_count: 2
  slug: google-sheets-batch-update-values-request-structure
- name: Google Sheets Batch Update Values Response Structure
  property_count: 6
  slug: google-sheets-batch-update-values-response-structure
- name: Google Sheets Big Query Data Source Spec Structure
  property_count: 3
  slug: google-sheets-big-query-data-source-spec-structure
- name: Google Sheets Boolean Condition Structure
  property_count: 2
  slug: google-sheets-boolean-condition-structure
- name: Google Sheets Border Structure
  property_count: 2
  slug: google-sheets-border-structure
- name: Google Sheets Borders Structure
  property_count: 0
  slug: google-sheets-borders-structure
- name: Google Sheets Cell Data Structure
  property_count: 4
  slug: google-sheets-cell-data-structure
- name: Google Sheets Cell Format Structure
  property_count: 5
  slug: google-sheets-cell-format-structure
- name: Google Sheets Clear Values Response Structure
  property_count: 2
  slug: google-sheets-clear-values-response-structure
- name: Google Sheets Color Structure
  property_count: 4
  slug: google-sheets-color-structure
- name: Google Sheets Color Style Structure
  property_count: 1
  slug: google-sheets-color-style-structure
- name: Google Sheets Condition Value Structure
  property_count: 2
  slug: google-sheets-condition-value-structure
- name: Google Sheets Conditional Format Rule Structure
  property_count: 3
  slug: google-sheets-conditional-format-rule-structure
- name: Google Sheets Data Execution Status Structure
  property_count: 4
  slug: google-sheets-data-execution-status-structure
- name: Google Sheets Data Filter Structure
  property_count: 1
  slug: google-sheets-data-filter-structure
- name: Google Sheets Data Filter Value Range Structure
  property_count: 1
  slug: google-sheets-data-filter-value-range-structure
- name: Google Sheets Data Source Column Reference Structure
  property_count: 1
  slug: google-sheets-data-source-column-reference-structure
- name: Google Sheets Data Source Column Structure
  property_count: 1
  slug: google-sheets-data-source-column-structure
- name: Google Sheets Data Source Formula Structure
  property_count: 1
  slug: google-sheets-data-source-formula-structure
- name: Google Sheets Data Source Parameter Structure
  property_count: 2
  slug: google-sheets-data-source-parameter-structure
- name: Google Sheets Data Source Refresh Schedule Structure
  property_count: 6
  slug: google-sheets-data-source-refresh-schedule-structure
- name: Google Sheets Data Source Sheet Properties Structure
  property_count: 2
  slug: google-sheets-data-source-sheet-properties-structure
- name: Google Sheets Data Source Spec Structure
  property_count: 1
  slug: google-sheets-data-source-spec-structure
- name: Google Sheets Data Source Structure
  property_count: 3
  slug: google-sheets-data-source-structure
- name: Google Sheets Data Source Table Structure
  property_count: 6
  slug: google-sheets-data-source-table-structure
- name: Google Sheets Data Validation Rule Structure
  property_count: 3
  slug: google-sheets-data-validation-rule-structure
- name: Google Sheets Date Time Render Option Structure
  property_count: 0
  slug: google-sheets-date-time-render-option-structure
- name: Google Sheets Developer Metadata Location Structure
  property_count: 3
  slug: google-sheets-developer-metadata-location-structure
- name: Google Sheets Developer Metadata Lookup Structure
  property_count: 6
  slug: google-sheets-developer-metadata-lookup-structure
- name: Google Sheets Developer Metadata Structure
  property_count: 4
  slug: google-sheets-developer-metadata-structure
- name: Google Sheets Dimension Properties Structure
  property_count: 4
  slug: google-sheets-dimension-properties-structure
- name: Google Sheets Dimension Range Structure
  property_count: 3
  slug: google-sheets-dimension-range-structure
- name: Google Sheets Dimension Structure
  property_count: 0
  slug: google-sheets-dimension-structure
- name: Google Sheets Embedded Chart Structure
  property_count: 2
  slug: google-sheets-embedded-chart-structure
- name: Google Sheets Embedded Object Position Structure
  property_count: 3
  slug: google-sheets-embedded-object-position-structure
- name: Google Sheets Error Response Structure
  property_count: 1
  slug: google-sheets-error-response-structure
- name: Google Sheets Error Value Structure
  property_count: 2
  slug: google-sheets-error-value-structure
- name: Google Sheets Extended Value Structure
  property_count: 4
  slug: google-sheets-extended-value-structure
- name: Google Sheets Filter Criteria Structure
  property_count: 1
  slug: google-sheets-filter-criteria-structure
- name: Google Sheets Filter Spec Structure
  property_count: 1
  slug: google-sheets-filter-spec-structure
- name: Google Sheets Filter View Structure
  property_count: 6
  slug: google-sheets-filter-view-structure
- name: Google Sheets Grid Coordinate Structure
  property_count: 3
  slug: google-sheets-grid-coordinate-structure
- name: Google Sheets Grid Data Structure
  property_count: 5
  slug: google-sheets-grid-data-structure
- name: Google Sheets Grid Properties Structure
  property_count: 7
  slug: google-sheets-grid-properties-structure
- name: Google Sheets Grid Range Structure
  property_count: 5
  slug: google-sheets-grid-range-structure
- name: Google Sheets Interpolation Point Structure
  property_count: 2
  slug: google-sheets-interpolation-point-structure
- name: Google Sheets Iterative Calculation Settings Structure
  property_count: 2
  slug: google-sheets-iterative-calculation-settings-structure
- name: Google Sheets Link Structure
  property_count: 1
  slug: google-sheets-link-structure
- name: Google Sheets Named Range Structure
  property_count: 2
  slug: google-sheets-named-range-structure
- name: Google Sheets Number Format Structure
  property_count: 2
  slug: google-sheets-number-format-structure
- name: Google Sheets Padding Structure
  property_count: 4
  slug: google-sheets-padding-structure
- name: Google Sheets Pivot Filter Criteria Structure
  property_count: 2
  slug: google-sheets-pivot-filter-criteria-structure
- name: Google Sheets Pivot Filter Spec Structure
  property_count: 1
  slug: google-sheets-pivot-filter-spec-structure
- name: Google Sheets Pivot Group Limit Structure
  property_count: 2
  slug: google-sheets-pivot-group-limit-structure
- name: Google Sheets Pivot Group Rule Structure
  property_count: 3
  slug: google-sheets-pivot-group-rule-structure
- name: Google Sheets Pivot Group Sort Value Bucket Structure
  property_count: 2
  slug: google-sheets-pivot-group-sort-value-bucket-structure
- name: Google Sheets Pivot Group Structure
  property_count: 5
  slug: google-sheets-pivot-group-structure
- name: Google Sheets Pivot Table Structure
  property_count: 7
  slug: google-sheets-pivot-table-structure
- name: Google Sheets Pivot Value Structure
  property_count: 5
  slug: google-sheets-pivot-value-structure
- name: Google Sheets Protected Range Structure
  property_count: 7
  slug: google-sheets-protected-range-structure
- name: Google Sheets Row Data Structure
  property_count: 1
  slug: google-sheets-row-data-structure
- name: Google Sheets Sheet Properties Structure
  property_count: 6
  slug: google-sheets-sheet-properties-structure
- name: Google Sheets Sheet Structure
  property_count: 8
  slug: google-sheets-sheet-structure
- name: Google Sheets Slicer Structure
  property_count: 2
  slug: google-sheets-slicer-structure
- name: Google Sheets Sort Spec Structure
  property_count: 2
  slug: google-sheets-sort-spec-structure
- name: Google Sheets Spreadsheet Properties Structure
  property_count: 5
  slug: google-sheets-spreadsheet-properties-structure
- name: Google Sheets Spreadsheet Structure
  property_count: 7
  slug: google-sheets-spreadsheet-structure
- name: Google Sheets Spreadsheet Theme Structure
  property_count: 2
  slug: google-sheets-spreadsheet-theme-structure
- name: Google Sheets Text Format Run Structure
  property_count: 1
  slug: google-sheets-text-format-run-structure
- name: Google Sheets Text Format Structure
  property_count: 6
  slug: google-sheets-text-format-structure
- name: Google Sheets Text Rotation Structure
  property_count: 2
  slug: google-sheets-text-rotation-structure
- name: Google Sheets Update Values Response Structure
  property_count: 5
  slug: google-sheets-update-values-response-structure
- name: Google Sheets Value Input Option Structure
  property_count: 0
  slug: google-sheets-value-input-option-structure
- name: Google Sheets Value Range Structure
  property_count: 2
  slug: google-sheets-value-range-structure
- name: Google Sheets Value Render Option Structure
  property_count: 0
  slug: google-sheets-value-render-option-structure
jsonld:
- class_count: 0
  name: Google Sheets Context
  property_count: 0
  slug: google-sheets-context
layout: provider
mcp_servers:
- description: Remote MCP server at sheetsmcp.googleapis.com requiring OAuth; 6 tools listed.
  name: Google Sheets MCP server
  slug: google-sheets-mcp-server
modified: '2026-09-16'
name: Google Sheets
nav: Providers
network: true
overview: 'Google Sheets is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Spreadsheets API, and 2 more. Tagged areas include Google Workspace, Productivity, and Spreadsheets.


  The Google Sheets catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Google Sheets'' developer surface includes sandbox, authentication, changelog, developer portal, documentation, engineering blog, support, and 57 more developer resources.'
plans:
- name: Google Sheets Plans Pricing
  plan_count: 1
  slug: google-sheets-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Google Sheets Rate Limits
  slug: google-sheets-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Sheets — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-sheets-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Google Sheets API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: google-sheets-rules
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Google Sheets API Rules
  rule_count: 20
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 11
  slug: google-sheets-spectral-rules
scopes:
- name: Google Sheets Scopes
  scope_count: 5
  slug: google-sheets-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.42
  coverage:
    artifact_dirs: 46
    catalog_earned: 64.4
    catalog_earned_first_party: 20.0
    catalog_gap: 50.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 79.6
    developer_ergonomics: 72.7
    discoverability: 55.0
    operational_transparency: 78.6
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-sheets/google-sheets-2026-06-20T182233.png
security:
- kind: authentication
  name: Google Sheets Authentication
  slug: google-sheets-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Sheets Domain Security
  slug: google-sheets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Sheets Vulnerability Disclosure
  slug: google-sheets-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: google-sheets-create-and-format-spreadsheet
  slug: google-sheets-create-and-format-spreadsheet
  url: https://artifacts.apis.io/google-sheets/skills/google-sheets-create-and-format-spreadsheet.md
- name: google-sheets-read-write-values
  slug: google-sheets-read-write-values
  url: https://artifacts.apis.io/google-sheets/skills/google-sheets-read-write-values.md
slug: google-sheets
tags:
- Google Workspace
- Productivity
- Spreadsheets
use_cases:
- description: Collect data from various sources and generate automated reports in Google Sheets.
  name: Data Collection and Reporting
- description: Use Google Sheets as a lightweight database for web applications and prototypes.
  name: Database Backend
- description: Automate data entry, processing, and distribution workflows using the API.
  name: Workflow Automation
- description: Synchronize data between Google Sheets and other business applications.
  name: Data Integration
- description: Build interactive dashboards and visualizations from spreadsheet data.
  name: Dashboard Creation
website: https://www.google.com/
---
