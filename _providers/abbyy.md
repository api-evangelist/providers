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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 43.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API for ABBYY FlexiCapture Cloud for Invoices. Uploads files, runs invoice capture tasks, downloads results, and maintains business-unit and vendor master-data sets plus model training. HTTP Basi
  name: ABBYY FlexiCapture Cloud for Invoices API
  slug: abbyy-flexicapture-invoices
- description: Hosted, unauthenticated Model Context Protocol server over the public ABBYY documentation corpus. Exposes semantic search, a read-only virtual documentation filesystem, and a feedback tool, plus an MC
  name: ABBYY Documentation MCP Server
  slug: abbyy-docs-mcp
- baseURL: https://vantage-us.abbyy.com
  baseurl_source: declared
  description: The CatalogRecords API from ABBYY — 3 operation(s) for catalogrecords.
  name: ABBYY Catalog Records API
  phrasing_intents:
  - id: AddRecords
    intent: Add records to a data catalog
    question: How do I bulk add records to a data catalog?
  - id: GetRecords
    intent: List records in a data catalog
    question: How do I page through the records in a Vantage Processing data catalog?
  - id: GetRecord
    intent: Get one record from a data catalog
    question: How do I fetch a single record by its ID?
  - id: DeleteRecords
    intent: Delete records from a data catalog
    question: How do I remove records from a data catalog?
  phrasing_ops: 4
  slug: abbyy-catalogrecords-api
- baseURL: https://vantage-us.abbyy.com
  baseurl_source: declared
  description: The Catalogs API from ABBYY — 5 operation(s) for catalogs.
  name: ABBYY Catalogs API
  phrasing_intents:
  - id: GetCatalogs
    intent: List the data catalogs available to me
    question: Which data catalogs does my tenant have access to?
  - id: GetCatalog
    intent: Get a data catalog's structure
    question: What columns does a particular data catalog require?
  - id: ClearCatalog
    intent: Delete all records from a data catalog
    question: How do I wipe every record out of a data catalog but keep its columns?
  - id: StartCatalogReindex
    intent: Start reindexing a data catalog
    question: How do I make skills search the latest data in a catalog?
  - id: GetReindexOperation
    intent: Check a catalog reindex status
    question: Has the reindex of my catalog finished yet?
  phrasing_ops: 5
  slug: abbyy-catalogs-api
- baseURL: https://vantage-us.abbyy.com
  baseurl_source: declared
  description: The Invites API from ABBYY — 1 operation(s) for invites.
  name: ABBYY Invites API
  phrasing_intents:
  - id: CreateInvite
    intent: Invite a new tenant to Vantage Processing
    question: How do I invite a new tenant to Vantage Processing?
  phrasing_ops: 1
  slug: abbyy-invites-api
- baseURL: https://vantage-us.abbyy.com
  baseurl_source: declared
  description: The Report API from ABBYY — 5 operation(s) for report.
  name: ABBYY Report API
  phrasing_intents:
  - id: GetDocumentsAsCsv
    intent: Download the analytics report of corrected documents
    question: Which documents had their fields changed during manual review?
  - id: GetFieldsAsCsv
    intent: Download the analytics report of field corrections
    question: What field values were corrected during manual review for a process skill?
  - id: CreateTransactionStepsExportRequest
    intent: Start a transaction steps export
    question: How do I export transaction step data for a date range?
  - id: ListExportRequests
    intent: List transaction steps export requests
    question: Which transaction steps exports have I started?
  - id: GetExportStatus
    intent: Check a transaction steps export's status
    question: Has my transaction steps export finished yet?
  - id: GetExportResult
    intent: Download a transaction steps export file
    question: How do I download one file from a transaction steps export?
  phrasing_ops: 6
  slug: abbyy-report-api
- baseURL: https://vantage-us.abbyy.com
  baseurl_source: declared
  description: The Report v1 API from ABBYY — 3 operation(s) for report v1.
  name: ABBYY Report v1 API
  phrasing_intents:
  - id: GetDocumentsAsCsv
    intent: Download the document changes report (v1)
    question: How do I get a CSV report of documents processed by a Process skill?
  - id: GetFieldsAsCsv
    intent: Download the field changes report (v1)
    question: How do I get a CSV report of field corrections made in Manual Review?
  - id: GetTransactionStepsCsv
    intent: Download the transaction steps report (v1)
    question: How do I download transaction step data for one transaction?
  phrasing_ops: 3
  slug: abbyy-report-v1-api
- baseURL: https://vantage-us.abbyy.com
  baseurl_source: declared
  description: The Skills API from ABBYY — 2 operation(s) for skills.
  name: ABBYY Skills API
  phrasing_intents:
  - id: GetAvailableSkills
    intent: List skills available to my account
    question: Which skills can I use on my account?
  - id: GetSkillInfo
    intent: Get the field structure of a skill
    question: What fields does a document skill extract?
  phrasing_ops: 2
  slug: abbyy-skills-api
- baseURL: https://vantage-us.abbyy.com
  baseurl_source: declared
  description: The Transactions API from ABBYY — 11 operation(s) for transactions.
  name: ABBYY Transactions API
  phrasing_intents:
  - id: CreateTransaction
    intent: Create a document processing transaction
    question: How do I start a new document processing transaction?
  - id: AddFilesToTransaction
    intent: Add files to an existing transaction
    question: How do I upload files to a transaction I already created?
  - id: StartTransaction
    intent: Start processing an existing transaction
    question: How do I kick off processing on a transaction I already created?
  - id: GenerateMobileInputLink
    intent: Generate a mobile input link for a transaction
    question: Can I get a link so someone can add files to my transaction from a mobile device?
  - id: LaunchTransaction
    intent: Create and start a transaction in one call
    question: Can I upload files and start processing in a single request?
  - id: GetTransactionInfo
    intent: Get a transaction's status and result link
    question: Has my transaction finished processing, and where are the results?
  - id: DeleteTransaction
    intent: Delete a transaction
    question: Can I delete a transaction I no longer need?
  - id: DownloadFile
    intent: Download a result file from a transaction
    question: Where do I download the processed result file from a transaction?
  phrasing_ops: 12
  slug: abbyy-transactions-api
- baseURL: https://api-us.flexicapture.com
  baseurl_source: declared
  description: The Transaction Documents API from ABBYY — 4 operation(s) for transaction documents.
  name: ABBYY Transaction Documents API
  phrasing_intents:
  - id: CreateTransactionDocument
    intent: Create a document in a transaction
    question: How do I add a new document to a transaction?
  - id: GetTransactionDocuments
    intent: List the documents in a transaction
    question: Which files were grouped into documents for a transaction?
  - id: GetTransactionDocument
    intent: Get one document in a transaction
    question: What files are in a specific transaction document?
  - id: DeleteTransactionDocument
    intent: Delete a document from a transaction
    question: How do I remove a document from a transaction before processing?
  - id: AddFilesToTransactionDocument
    intent: Add files to a transaction document
    question: How do I upload files to a transaction document?
  - id: DownloadTransactionDocumentSourceFile
    intent: Download a source file from a transaction document
    question: How do I download the original file uploaded to a transaction document?
  phrasing_ops: 6
  slug: abbyy-transaction-documents-api
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/abbyy/finops/abbyy-finops.yml
  title: ''
  type: FinOps
  url: finops/abbyy-finops.yml
- group: other
  href: https://artifacts.apis.io/abbyy/overlays/abbyy-vantage-processing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abbyy-vantage-processing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/abbyy/overlays/abbyy-vantage-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/abbyy-vantage-reporting-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.abbyy.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.abbyy.com/ai-document-processing/api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.abbyy.com/vantage/developer/api-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.abbyy.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.abbyy.com/vantage/getting-started/overview
- group: company
  title: ''
  type: Blog
  url: https://www.abbyy.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/abbyy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abbyy
- group: build
  title: ''
  type: Integrations
  url: https://www.abbyy.com/marketplace/
- group: build
  title: ''
  type: Postman
  url: https://www.abbyy.com/marketplace/assets/host/abbyy/connector/postman---abbyy-vantage-api-collection/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abbyy.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abbyy.com/legal/subscription-terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.abbyy.com/
- group: agent
  href: https://artifacts.apis.io/abbyy/llms/abbyy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abbyy-llms.txt
- group: other
  href: https://artifacts.apis.io/abbyy/a2a/abbyy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/abbyy-a2a.yml
- group: agent
  href: https://artifacts.apis.io/abbyy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/abbyy/mcp/abbyy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/abbyy-mcp.yml
- group: build
  href: https://artifacts.apis.io/abbyy/mcp/abbyy-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/abbyy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/abbyy/well-known/abbyy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abbyy-well-known.yml
- group: build
  href: https://artifacts.apis.io/abbyy/packages/abbyy-packages.yml
  title: ''
  type: Packages
  url: packages/abbyy-packages.yml
- group: build
  href: https://artifacts.apis.io/abbyy/packages/abbyy-packages.yml
  title: ''
  type: SDKs
  url: packages/abbyy-packages.yml
- group: auth
  href: https://artifacts.apis.io/abbyy/authentication/abbyy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abbyy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/abbyy/scopes/abbyy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/abbyy-scopes.yml
- group: design
  href: https://artifacts.apis.io/abbyy/conventions/abbyy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/abbyy-conventions.yml
- group: design
  href: https://artifacts.apis.io/abbyy/conformance/abbyy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abbyy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/abbyy/security/abbyy-trust-center.yml
  title: ''
  type: Compliance
  url: security/abbyy-trust-center.yml
- group: design
  href: https://artifacts.apis.io/abbyy/errors/abbyy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/abbyy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/abbyy/lifecycle/abbyy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abbyy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/abbyy/lifecycle/abbyy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/abbyy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/abbyy/changelog/abbyy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/abbyy-changelog.yml
- group: design
  href: https://artifacts.apis.io/abbyy/data-model/abbyy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abbyy-data-model.yml
- group: design
  href: https://artifacts.apis.io/abbyy/components/abbyy-components.yml
  title: ''
  type: Components
  url: components/abbyy-components.yml
- group: commercial
  href: https://artifacts.apis.io/abbyy/plans/abbyy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abbyy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abbyy/rate-limits/abbyy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abbyy-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/abbyy/security/abbyy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/abbyy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/abbyy/security/abbyy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abbyy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/abbyy/terms/abbyy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abbyy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abbyy/privacy/abbyy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abbyy-privacy-policy.yml
created: '2026-03-27'
description: ABBYY is an intelligent document processing (IDP) and process intelligence company whose platform classifies documents, extracts structured data with confidence scores, and orchestrates human-in-the-loop review. ABBYY Vantage exposes two public REST APIs — a Processing API for transactions, documents, skills and data catalogs, and a Reporting API for business and analytics warehouse exports — both authenticated with OAuth 2.0 and served from regional US, EU and AU hosts. ABBYY also ships FlexiCapture Cloud for Invoices as a separate Basic-auth REST API, mobile capture SDKs, RPA connectors for UiPath, Power Automate, Pega, Blue Prism and Automation Anywhere, a hosted documentation MCP server, and a published A2A agent card.
finops:
- has_sources: true
  method: derived
  name: ABBYY Finops
  primary_unit: ''
  service_category: ''
  slug: abbyy-finops
  template: true
image: /assets/icons/abbyy.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.abbyy.com over streamable HTTP; 3 tools listed.
  name: ABBYY Documentation MCP Server
  slug: abbyy-documentation-mcp-server
modified: '2026-08-29'
name: ABBYY
nav: Providers
network: true
overview: 'ABBYY publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Catalog Records API, Catalogs API, Invites API, and 7 more. Tagged areas include AI Automation, Document Processing, OCR, Intelligent Document Processing, and Data Extraction.


  The ABBYY catalog on APIs.io includes 1 Spectral governance ruleset.


  ABBYY''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, changelog, and 35 more developer resources.'
plans:
- name: ABBYY Plans Pricing
  plan_count: 0
  slug: abbyy-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: ABBYY Rate Limits
  slug: abbyy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: ABBYY API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 8
  slug: abbyy-rules
scopes:
- name: ABBYY Scopes
  scope_count: 3
  slug: abbyy-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.93
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 59.1
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 40.5
  previous_composite: 53.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/abbyy/abbyy-2026-07-25T181335.png
security:
- kind: authentication
  name: ABBYY Authentication
  slug: abbyy-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ABBYY Domain Security
  slug: abbyy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ABBYY Trust Center
  slug: abbyy-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: Abbyy
  slug: abbyy-vantage
  url: https://artifacts.apis.io/abbyy/skills/abbyy-vantage.md
slug: abbyy
tags:
- AI Automation
- Document Processing
- OCR
- Intelligent Document Processing
- Data Extraction
- Process Intelligence
- MCP
- Agent Skills
- RPA
- Enterprise Automation
- A2A
website: https://www.abbyy.com
---
