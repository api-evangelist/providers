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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Kita Agentic Access
  operation_count: 52
  slug: kita-agentic-access
  summary_line: 52 operations · 20 acting
api_count: 2
apis:
- baseURL: https://underwriter.kita.ai/api/v1
  baseurl_source: contract
  description: Loan application records.
  name: Kita Applications API
  phrasing_intents:
  - id: intakeApplication
    intent: Create an application and upload documents in one call
    question: How do I submit a new loan application along with its documents in a single request?
  - id: createApplication
    intent: Create application metadata without documents
    question: Can I create an application record first and add documents later?
  - id: listApplications
    intent: List applications
    question: Which applications have been submitted to my organization?
  - id: getApplication
    intent: Get an application
    question: What are the details of a specific application?
  - id: updateApplication
    intent: Update an application
    question: Can I change the loan amount or purpose on an application?
  - id: deleteApplication
    intent: Delete an application
    question: Can I permanently delete an application and its documents?
  phrasing_ops: 6
  slug: kita-applications-api
- baseURL: https://portal.usekita.com
  baseurl_source: declared
  description: Process up to 100 documents from URLs in one request.
  name: Kita Batch API
  phrasing_intents:
  - id: createBatch
    intent: Submit scanned documents for processing
    question: How do I send scanned bank statements and IDs for extraction?
  - id: getBatch
    intent: Check a batch's status
    question: Has my document batch finished processing?
  - id: getBatchResults
    intent: Get results for every document in a batch
    question: Can I download the extracted data for every document in a batch?
  phrasing_ops: 3
  slug: kita-batch-api
- baseURL: https://underwriter.kita.ai/api/v1
  baseurl_source: contract
  description: Borrower message thread.
  name: Kita Conversation API
  phrasing_intents:
  - id: getConversation
    intent: Read the borrower conversation thread
    question: What did the borrower say in their conversation thread?
  phrasing_ops: 1
  slug: kita-conversation-api
- baseURL: https://underwriter.kita.ai/api/v1
  baseurl_source: contract
  description: Deterministic credit picture — spread, adjustments, policy decision.
  name: Kita Credit API
  phrasing_intents:
  - id: getCreditPicture
    intent: Get the credit picture for an application
    question: What spread and decision does the underwriter give for an application?
  phrasing_ops: 1
  slug: kita-credit-api
- baseURL: https://underwriter.kita.ai/api/v1
  baseurl_source: contract
  description: Borrower document upload and extraction.
  name: Kita Documents API
  phrasing_intents:
  - id: uploadDocuments
    intent: Upload borrower documents
    question: How do I upload pay stubs and bank statements for a borrower?
  - id: listDocuments
    intent: List documents on an application
    question: Which documents have been uploaded for a loan application?
  - id: getDocument
    intent: Get a document and its extraction
    question: What did the AI extract from a specific document?
  - id: deleteDocument
    intent: Delete a document from an application
    question: How do I remove a duplicate file from an application?
  phrasing_ops: 4
  slug: kita-documents-api
- baseURL: https://underwriter.kita.ai/api/v1
  baseurl_source: contract
  description: PDF and XLSX exports.
  name: Kita Exports API
  phrasing_intents:
  - id: exportMemo
    intent: Export the credit memo or financial spread
    question: Can I download the credit memo as a PDF?
  - id: exportExtractions
    intent: Export raw field extractions
    question: Can I download the raw field-extraction workbook?
  phrasing_ops: 2
  slug: kita-exports-api
- baseURL: https://portal.usekita.com
  baseurl_source: declared
  description: Group documents into containers.
  name: Kita Folders API
  phrasing_intents:
  - id: createFolder
    intent: Create a capture folder
    question: How do I create a folder to group documents?
  - id: listFolders
    intent: List capture folders
    question: Which capture folders do I have?
  - id: listFolderDocuments
    intent: List documents in a folder
    question: What documents are in a capture folder?
  phrasing_ops: 3
  slug: kita-folders-api
- baseURL: https://underwriter.kita.ai/api/v1
  baseurl_source: contract
  description: Cited credit memo synthesis and retrieval.
  name: Kita Memo API
  phrasing_intents:
  - id: synthesizeMemo
    intent: Draft or redraft the credit memo
    question: How do I generate a credit memo from a borrower's documents?
  - id: getMemo
    intent: Read the credit memo for an application
    question: What does the credit memo say about a borrower's income and employment?
  - id: getMemoStatus
    intent: Check an application's memo synthesis status
    question: Has the underwriter memo finished generating for my application?
  phrasing_ops: 3
  slug: kita-memo-api
- baseURL: https://portal.usekita.com
  baseurl_source: declared
  description: Submit documents for extraction.
  name: Kita Processing API
  phrasing_intents:
  - id: processDocumentAsync
    intent: Submit a scanned document for extraction
    question: How do I send a scanned bank statement to Kita for transaction extraction?
  phrasing_ops: 1
  slug: kita-processing-api
- baseURL: https://portal.usekita.com
  baseurl_source: declared
  description: Retrieve extraction results, summaries and exports.
  name: Kita Results API
  phrasing_intents:
  - id: getDocumentResult
    intent: Get the full processed result for a document
    question: How do I get the full extracted result for a scanned bank statement?
  - id: getDocumentSummary
    intent: Get a bank statement's summary
    question: What was the average balance on a bank statement?
  - id: listDocuments
    intent: List processed documents
    question: Which documents has my organization processed?
  - id: exportDocument
    intent: Download the schema-driven Excel export
    question: Can I download a multi-sheet Excel workbook for an audited financial statement?
  - id: customExportDocument
    intent: Download the organization's configured Excel export
    question: Can I download the custom export schema my organization configured?
  - id: getDocumentJob
    intent: Get a document's processing cost
    question: How much did it cost to process a scanned document?
  phrasing_ops: 6
  slug: kita-results-api
- baseURL: https://portal.usekita.com
  baseurl_source: declared
  description: Custom extraction schemas.
  name: Kita Schemas API
  phrasing_intents:
  - id: listSchemas
    intent: List custom extraction schemas
    question: Which custom schemas have I defined for extracting data from documents?
  - id: createSchema
    intent: Create a custom extraction schema
    question: How do I define my own extraction shape for scanned documents?
  - id: getSchema
    intent: Get a custom extraction schema
    question: What fields does one of my custom schemas define?
  - id: updateSchema
    intent: Update a custom extraction schema
    question: Can I change an existing custom schema?
  - id: deleteSchema
    intent: Delete a custom extraction schema
    question: How do I delete a custom extraction schema?
  phrasing_ops: 5
  slug: kita-schemas-api
- baseURL: https://underwriter.kita.ai/api/v1
  baseurl_source: contract
  description: Plain-text document transcripts.
  name: Kita Transcripts API
  phrasing_intents:
  - id: getDocumentTranscript
    intent: Get the transcript of one document
    question: How do I get the AI transcript of a single uploaded document?
  - id: listApplicationTranscripts
    intent: Get transcripts for all documents
    question: Can I get transcripts for every document in an application at once?
  phrasing_ops: 2
  slug: kita-transcripts-api
- baseURL: https://portal.usekita.com
  baseurl_source: declared
  description: Cross-document verification checks.
  name: Kita Verification API
  phrasing_intents:
  - id: verifyDocuments
    intent: Run cross-document verification
    question: Can I confirm a payslip, bank statement and ID all belong to the same person?
  - id: verifySingleDocument
    intent: Get fraud signals for one document
    question: What fraud-detection block does one document return?
  phrasing_ops: 2
  slug: kita-verification-api
- baseURL: https://portal.usekita.com
  baseurl_source: declared
  description: Register and manage HMAC-signed outbound webhooks.
  name: Kita Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I start receiving Capture results as webhooks?
  - id: listWebhooks
    intent: List registered webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: getWebhook
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: Can I change the URL or events of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop receiving webhooks by deleting the endpoint?
  - id: testWebhook
    intent: Send a test delivery to a webhook
    question: Can I send a test payload to my webhook before going live?
  - id: rotateWebhookSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  - id: getWebhookSecret
    intent: Get a webhook's current signing secret
    question: Where do I find the current signing secret for a webhook?
  phrasing_ops: 13
  slug: kita-webhooks-api
artifact_total: 56
asyncapis:
- description: ''
  name: Kita Capture Webhooks
  slug: kita-capture-webhooks
collections:
- collection_type: postman
  name: Kita Capture Applications API
  slug: postman-kita-applications-api
- collection_type: postman
  name: Kita Capture Applications Batch API
  slug: postman-kita-batch-api
- collection_type: postman
  name: Kita Capture Applications Conversation API
  slug: postman-kita-conversation-api
- collection_type: postman
  name: Kita Capture Applications Credit API
  slug: postman-kita-credit-api
- collection_type: postman
  name: Kita Capture Applications Documents API
  slug: postman-kita-documents-api
- collection_type: postman
  name: Kita Capture Applications Exports API
  slug: postman-kita-exports-api
- collection_type: postman
  name: Kita Capture Applications Folders API
  slug: postman-kita-folders-api
- collection_type: postman
  name: Kita Capture Applications Memo API
  slug: postman-kita-memo-api
- collection_type: postman
  name: Kita Capture Applications Processing API
  slug: postman-kita-processing-api
- collection_type: postman
  name: Kita Capture Applications Results API
  slug: postman-kita-results-api
- collection_type: postman
  name: Kita Capture Applications Schemas API
  slug: postman-kita-schemas-api
- collection_type: postman
  name: Kita Capture Applications Transcripts API
  slug: postman-kita-transcripts-api
- collection_type: postman
  name: Kita Capture Applications Verification API
  slug: postman-kita-verification-api
- collection_type: postman
  name: Kita Capture Applications Webhooks API
  slug: postman-kita-webhooks-api
- collection_type: open
  name: Kita Capture Applications API
  slug: open-kita-applications-api
- collection_type: open
  name: Kita Capture Applications Batch API
  slug: open-kita-batch-api
- collection_type: open
  name: Kita Capture Applications Conversation API
  slug: open-kita-conversation-api
- collection_type: open
  name: Kita Capture Applications Credit API
  slug: open-kita-credit-api
- collection_type: open
  name: Kita Capture Applications Documents API
  slug: open-kita-documents-api
- collection_type: open
  name: Kita Capture Applications Exports API
  slug: open-kita-exports-api
- collection_type: open
  name: Kita Capture Applications Folders API
  slug: open-kita-folders-api
- collection_type: open
  name: Kita Capture Applications Memo API
  slug: open-kita-memo-api
- collection_type: open
  name: Kita Capture Applications Processing API
  slug: open-kita-processing-api
- collection_type: open
  name: Kita Capture Applications Results API
  slug: open-kita-results-api
- collection_type: open
  name: Kita Capture Applications Schemas API
  slug: open-kita-schemas-api
- collection_type: open
  name: Kita Capture Applications Transcripts API
  slug: open-kita-transcripts-api
- collection_type: open
  name: Kita Capture Applications Verification API
  slug: open-kita-verification-api
- collection_type: open
  name: Kita Capture Applications Webhooks API
  slug: open-kita-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/kita/capabilities/kita-capability-edges.yml
  title: Kita Business Capability Map
  type: CapabilityMap
  url: capabilities/kita-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kita/overlays/kita-capture-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kita-capture-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kita/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kita.ai/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://www.kita.ai/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.kita.ai/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kita.ai/documentation
- group: company
  title: ''
  type: Website
  url: https://www.kita.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.kita.ai/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@kita.ai
- group: start
  title: ''
  type: SignUp
  url: https://portal.usekita.com/
- group: start
  title: ''
  type: Login
  url: https://portal.usekita.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kita.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kita.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kita.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kita-Technologies
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Kita-Technologies/kita-api-examples
- group: auth
  title: ''
  type: Security
  url: https://www.kita.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.kita.ai/security
- group: start
  href: https://artifacts.apis.io/kita/sandbox/kita-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kita-sandbox.yml
- group: start
  title: ''
  type: Console
  url: https://demo.kita.ai/
- group: build
  href: https://artifacts.apis.io/kita/packages/kita-packages.yml
  title: ''
  type: Packages
  url: packages/kita-packages.yml
- group: build
  href: https://artifacts.apis.io/kita/packages/kita-packages.yml
  title: ''
  type: SDKs
  url: packages/kita-packages.yml
- group: agent
  href: https://artifacts.apis.io/kita/mcp/kita-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kita-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kita/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kita/llms/kita-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kita-llms.txt
- group: agent
  href: https://artifacts.apis.io/kita/well-known/kita-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kita-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kita/authentication/kita-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kita-authentication.yml
- group: design
  href: https://artifacts.apis.io/kita/conventions/kita-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kita-conventions.yml
- group: design
  href: https://artifacts.apis.io/kita/conventions/kita-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kita-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kita/rate-limits/kita-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kita-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kita/plans/kita-plans.yml
  title: ''
  type: Plans
  url: plans/kita-plans.yml
- group: design
  href: https://artifacts.apis.io/kita/errors/kita-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kita-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kita/lifecycle/kita-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kita-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kita/conformance/kita-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kita-conformance.yml
- group: design
  href: https://artifacts.apis.io/kita/data-model/kita-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kita-data-model.yml
- group: build
  href: https://artifacts.apis.io/kita/examples/kita-examples.yml
  title: ''
  type: Examples
  url: examples/kita-examples.yml
- group: design
  href: https://artifacts.apis.io/kita/asyncapi/kita-capture-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kita-capture-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/kita/security/kita-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kita-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kita/security/kita-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kita-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kita/security/kita-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kita-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/kita/agentic-access/kita-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kita-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kita/terms/kita-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kita-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kita/privacy/kita-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kita-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kita/compliance/kita-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kita-compliance.yml
- group: other
  href: https://artifacts.apis.io/kita/eligibility/kita-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kita-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kita/ai-preferences/kita-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kita-ai-preferences.yml
created: '2026-07-17'
description: Kita is an AI-native loan origination and underwriting company (Y Combinator W26, San Francisco) building document intelligence and credit decisioning for lenders in emerging and undertapped markets. Kita ships two developer-facing APIs. Kita Capture is a document-intelligence API that turns scanned or photographed bank statements, payslips, government IDs, credit reports, tax filings and 30+ other document types into structured, validated, fraud-checked JSON, with cross-document verification, batch processing, custom extraction schemas and HMAC-signed webhooks. Kita Underwriter is a credit-file API that creates loan applications, ingests borrower documents, computes a deterministic credit picture (adjusted EBITDA, DSCR, margins, debt-to-worth, sensitivity and a policy-engine decision produced by a versioned calculation engine rather than an LLM) and synthesizes a cited credit memo. The platform is region-pinned across Singapore and Mexico deployments and is used by microfinance
  institutions, SME lenders, CDFIs and community banks across Southeast Asia, Latin America and the United States.
finops:
- has_sources: true
  method: derived
  name: Kita Finops
  primary_unit: ''
  service_category: ''
  slug: kita-finops
  template: true
image: https://www.kita.ai/kita_logo_green.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 7 tools listed.
  name: Kita MCP Server
  slug: kita-docs
modified: '2026-07-19'
name: Kita
nav: Providers
network: true
overview: 'Kita publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Applications API, Batch API, Conversation API, and 11 more. Tagged areas include Company, Fintech, Lending, Underwriting, and Credit Scoring.


  The Kita catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kita''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, pricing, and 40 more developer resources.'
plans:
- name: Kita Plans
  plan_count: 5
  slug: kita-plans
random_paper: 25
rate_limits:
- limit_count: 0
  name: Kita Rate Limits
  slug: kita-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Kita API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 3
  slug: kita-rules
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 16.6
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.35
  coverage:
    artifact_dirs: 41
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 65.4
    developer_ergonomics: 72.7
    discoverability: 71.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kita/kita-2026-07-25T223855.png
security:
- kind: authentication
  name: Kita Authentication
  slug: kita-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Kita Domain Security
  slug: kita-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kita Vulnerability Disclosure
  slug: kita-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Kita Trust Center
  slug: kita-trust-center
  summary_line: SOC 2 Type II, ISO 27001
skill_count: 3
skills:
- name: Extract structured data from a document with Kita Capture
  slug: kita-extract-document-data
  url: https://artifacts.apis.io/kita/skills/kita-extract-document-data.md
- name: Underwrite a loan file with Kita
  slug: kita-underwrite-a-loan-file
  url: https://artifacts.apis.io/kita/skills/kita-underwrite-a-loan-file.md
- name: Cross-verify an applicant's documents with Kita
  slug: kita-verify-applicant-documents
  url: https://artifacts.apis.io/kita/skills/kita-verify-applicant-documents.md
slug: kita
tags:
- Company
- Fintech
- Lending
- Underwriting
- Credit Scoring
- Document Intelligence
- Document Extraction
- Fraud Prevention
- Artificial Intelligence
- Computer Vision
- Emerging Markets
- Loan Origination
website: https://www.kita.ai/
---
