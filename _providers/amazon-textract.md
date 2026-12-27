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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Amazon Textract Agentic Access
  operation_count: 31
  slug: amazon-textract-agentic-access
  summary_line: 31 operations · 21 acting
api_count: 8
apis:
- baseURL: https://textract.amazonaws.com
  baseurl_source: declared
  description: Operations for asynchronous document processing.
  name: Amazon Textract Async Operations API
  phrasing_intents:
  - id: DetectDocumentText
    intent: Detect text in a document
    question: How do I extract the text from a scanned document?
  - id: GetDocumentTextDetection
    intent: Get text detection results
    question: How do I fetch the text detected by a job?
  - id: StartDocumentTextDetection
    intent: Start text detection on a document
    question: How do I start detecting text in a document stored in S3?
  phrasing_ops: 3
  slug: amazon-textract-async-operations-api
- baseURL: https://textract.amazonaws.com
  baseurl_source: declared
  description: Operations for analyzing document structure and content.
  name: Amazon Textract Document Analysis API
  phrasing_intents:
  - id: GetDocumentAnalysis
    intent: Get results of a document analysis job
    question: How do I fetch the detected text and layout from a document analysis job?
  - id: StartDocumentAnalysis
    intent: Start asynchronous analysis of a stored document
    question: How do I analyze a document stored in S3 for tables and forms without waiting?
  - id: AnalyzeDocument
    intent: Analyze a document in one request
    question: Can I analyze a document in a single call and get its tables and forms?
  phrasing_ops: 3
  slug: amazon-textract-document-analysis-api
- baseURL: https://textract.amazonaws.com
  baseurl_source: declared
  description: Operations for analyzing expense documents.
  name: Amazon Textract Expense Analysis API
  phrasing_intents:
  - id: GetExpenseAnalysis
    intent: Get results of an invoice or receipt analysis job
    question: How do I get the results of an invoice analysis job once it finishes?
  - id: StartExpenseAnalysis
    intent: Start asynchronous invoice or receipt analysis
    question: How do I kick off analysis of an invoice or receipt stored in S3?
  - id: AnalyzeExpense
    intent: Analyze a receipt or invoice document synchronously
    question: Can I analyze a receipt in one call and get line items and summary fields back right away?
  phrasing_ops: 3
  slug: amazon-textract-expense-analysis-api
- baseURL: https://textract.amazonaws.com
  baseurl_source: declared
  description: Operations for analyzing identity documents.
  name: Amazon Textract ID Analysis API
  phrasing_intents:
  - id: AnalyzeID
    intent: Extract fields from an identity document
    question: How do I pull the name, birth date and ID number out of a driver's license or passport?
  phrasing_ops: 1
  slug: amazon-textract-id-analysis-api
- baseURL: https://textract.amazonaws.com
  baseurl_source: declared
  description: Operations for detecting text in documents.
  name: Amazon Textract Text Detection API
  phrasing_intents:
  - id: DetectDocumentText
    intent: Detect text in a scanned document
    question: How do I extract the text from a scanned PDF or image?
  phrasing_ops: 1
  slug: amazon-textract-text-detection-api
- baseURL: https://textract.amazonaws.com
  baseurl_source: declared
  description: The Textract Adapter API from Amazon Textract — 5 operation(s) for textract adapter.
  name: Amazon Textract Textract Adapter API
  phrasing_intents:
  - id: CreateAdapter
    intent: Create a Textract adapter
    question: How do I create a Textract adapter for querying documents?
  - id: DeleteAdapter
    intent: Delete a Textract adapter
    question: How do I delete a Textract adapter?
  - id: GetAdapter
    intent: Get a Textract adapter's configuration
    question: What feature types and auto-update setting does my adapter have?
  - id: ListAdapters
    intent: List Textract adapters
    question: Which Textract adapters were created after a certain date?
  - id: UpdateAdapter
    intent: Update a Textract adapter
    question: How do I rename an existing adapter?
  phrasing_ops: 5
  slug: amazon-textract-adapter-api
- baseURL: https://textract.amazonaws.com
  baseurl_source: declared
  description: The Textract Adapter Version API from Amazon Textract — 4 operation(s) for textract adapter version.
  name: Amazon Textract Textract Adapter Version API
  phrasing_intents:
  - id: CreateAdapterVersion
    intent: Create a new version of a Textract adapter
    question: How do I train a new version of an adapter on a dataset?
  - id: DeleteAdapterVersion
    intent: Delete an adapter version
    question: How do I remove an old adapter version?
  - id: GetAdapterVersion
    intent: Get an adapter version's configuration
    question: What feature types and status does a specific adapter version have?
  - id: ListAdapterVersions
    intent: List an adapter's versions
    question: Which versions of an adapter exist?
  phrasing_ops: 4
  slug: amazon-textract-adapter-version-api
- baseURL: https://textract.amazonaws.com
  baseurl_source: declared
  description: The Textract Operations API from Amazon Textract — 8 operation(s) for textract operations.
  name: Amazon Textract Textract Operations API
  phrasing_intents:
  - id: AnalyzeDocument
    intent: Analyze a document for forms, tables and text
    question: How do I pull key-value pairs and table data out of a scanned document?
  - id: AnalyzeExpense
    intent: Analyze an expense receipt
    question: How do I extract line items and summary fields from a receipt?
  - id: AnalyzeID
    intent: Extract information from an identity document
    question: How do I read the name and ID number from a driver's license?
  - id: DetectDocumentText
    intent: Detect text in a scanned document
    question: How do I get the raw text lines and words from a scanned page?
  - id: GetLendingAnalysis
    intent: Get results of a lending document analysis job
    question: How do I fetch the results of a lending document analysis after it finishes?
  - id: StartLendingAnalysis
    intent: Start analyzing lending documents asynchronously
    question: How do I analyze a packet of lending documents in the background?
  - id: GetLendingAnalysisSummary
    intent: Get a summary of lending document analysis results
    question: How do I get a summary of a lending document analysis job grouped by document type?
  - id: ListTagsForResource
    intent: List tags on a Textract resource
    question: Which tags are applied to a Textract resource?
  phrasing_ops: 10
  slug: amazon-textract-operations-api
artifact_total: 73
collections:
- collection_type: postman
  name: Amazon Textract Async Operations API
  slug: postman-amazon-textract-async-operations-api
- collection_type: postman
  name: Amazon Textract Async Operations Document Analysis API
  slug: postman-amazon-textract-document-analysis-api
- collection_type: postman
  name: Amazon Textract Async Operations Expense Analysis API
  slug: postman-amazon-textract-expense-analysis-api
- collection_type: postman
  name: Amazon Textract Async Operations ID Analysis API
  slug: postman-amazon-textract-id-analysis-api
- collection_type: postman
  name: Amazon Textract Async Operations Text Detection API
  slug: postman-amazon-textract-text-detection-api
- collection_type: open
  name: Amazon Textract Async Operations API
  slug: open-amazon-textract-async-operations-api
- collection_type: open
  name: Amazon Textract Async Operations Document Analysis API
  slug: open-amazon-textract-document-analysis-api
- collection_type: open
  name: Amazon Textract Async Operations Expense Analysis API
  slug: open-amazon-textract-expense-analysis-api
- collection_type: open
  name: Amazon Textract Async Operations ID Analysis API
  slug: open-amazon-textract-id-analysis-api
- collection_type: open
  name: Amazon Textract Async Operations Text Detection API
  slug: open-amazon-textract-text-detection-api
- collection_type: open
  name: Amazon Textract
  slug: open-amazon-textract
common:
- group: design
  href: https://artifacts.apis.io/amazon-textract/rules/amazon-textract-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-textract-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-textract/rules/amazon-textract-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-textract-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-textract/rules/amazon-textract-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-textract-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-textract/json-ld/amazon-textract-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-textract-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-textract/vocabulary/amazon-textract-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-textract-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-textract/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-textract/data-model/amazon-textract-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-textract-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-textract/changelog/amazon-textract-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-textract-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-textract/conventions/amazon-textract-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-textract-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-textract/conventions/amazon-textract-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-textract-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-textract/errors/amazon-textract-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-textract-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-textract/conformance/amazon-textract-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-textract-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-textract/llms/amazon-textract-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-textract-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-textract/well-known/amazon-textract-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-textract-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-textract/well-known/amazon-textract-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-textract-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-textract/hosts/amazon-textract-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-textract-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-textract/vendors/amazon-textract-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-textract-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-textract/packages/amazon-textract-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-textract-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-textract/packages/amazon-textract-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-textract-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: auth
  href: https://artifacts.apis.io/amazon-textract/authentication/amazon-textract-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-textract-authentication.yml
- group: other
  href: https://artifacts.apis.io/amazon-textract/capabilities/amazon-textract-capability-edges.yml
  title: Amazon Textract Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-textract-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-textract/plans/amazon-textract-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-textract-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-textract/rate-limits/amazon-textract-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-textract-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-textract/finops/amazon-textract-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-textract-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-textract/overview
- group: agent
  href: https://artifacts.apis.io/amazon-textract/agentic-access/amazon-textract-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-textract-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-textract/security/amazon-textract-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-textract-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-textract/security/amazon-textract-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-textract-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-textract/security/amazon-textract-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-textract-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/textract/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/textract/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/textract/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-textract/terms/amazon-textract-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-textract-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-textract/compliance/amazon-textract-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-textract-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-textract/ai-preferences/amazon-textract-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-textract-ai-preferences.yml
created: '2024-01-15'
description: Amazon Textract is a machine learning service that automatically extracts text, handwriting, and structured data from scanned documents. It goes beyond simple optical character recognition (OCR) to identify and extract data from forms and tables, enabling automated document processing workflows without manual review or custom code.
examples:
- key_count: 2
  name: Amazon Textract Example
  slug: amazon-textract-example
features:
- description: Automate operational tasks with Amazon Textract.
  name: Automation
- description: Programmatic access to Amazon Textract resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Textract Finops
  primary_unit: page (first 1m pages/month)
  service_category: ''
  slug: amazon-textract-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: AnalyzeDocumentRequest
  property_count: 5
  slug: amazon-textract-analyze-document-request
- name: AnalyzeDocumentResponse
  property_count: 4
  slug: amazon-textract-analyze-document-response
- name: AnalyzeExpenseResponse
  property_count: 2
  slug: amazon-textract-analyze-expense-response
- name: AnalyzeIDRequest
  property_count: 1
  slug: amazon-textract-analyze-idrequest
- name: AnalyzeIDResponse
  property_count: 3
  slug: amazon-textract-analyze-idresponse
- name: CreateAdapterRequest
  property_count: 6
  slug: amazon-textract-create-adapter-request
- name: CreateAdapterVersionRequest
  property_count: 6
  slug: amazon-textract-create-adapter-version-request
- name: DeleteAdapterVersionRequest
  property_count: 2
  slug: amazon-textract-delete-adapter-version-request
- name: DetectDocumentTextRequest
  property_count: 1
  slug: amazon-textract-detect-document-text-request
- name: DetectDocumentTextResponse
  property_count: 3
  slug: amazon-textract-detect-document-text-response
- name: DocumentAnalysis
  property_count: 3
  slug: amazon-textract-document-analysis
- name: DocumentAnalysis
  property_count: 3
  slug: amazon-textract-documentanalysis
- name: GetAdapterResponse
  property_count: 7
  slug: amazon-textract-get-adapter-response
- name: GetAdapterVersionRequest
  property_count: 2
  slug: amazon-textract-get-adapter-version-request
- name: GetAdapterVersionResponse
  property_count: 11
  slug: amazon-textract-get-adapter-version-response
- name: GetDocumentAnalysisRequest
  property_count: 3
  slug: amazon-textract-get-document-analysis-request
- name: GetDocumentAnalysisResponse
  property_count: 7
  slug: amazon-textract-get-document-analysis-response
- name: GetDocumentTextDetectionResponse
  property_count: 7
  slug: amazon-textract-get-document-text-detection-response
- name: GetExpenseAnalysisRequest
  property_count: 3
  slug: amazon-textract-get-expense-analysis-request
- name: GetExpenseAnalysisResponse
  property_count: 7
  slug: amazon-textract-get-expense-analysis-response
- name: GetLendingAnalysisResponse
  property_count: 7
  slug: amazon-textract-get-lending-analysis-response
- name: GetLendingAnalysisSummaryResponse
  property_count: 6
  slug: amazon-textract-get-lending-analysis-summary-response
- name: ListAdapterVersionsRequest
  property_count: 5
  slug: amazon-textract-list-adapter-versions-request
- name: ListAdapterVersionsResponse
  property_count: 2
  slug: amazon-textract-list-adapter-versions-response
- name: ListAdaptersRequest
  property_count: 4
  slug: amazon-textract-list-adapters-request
- name: ListAdaptersResponse
  property_count: 2
  slug: amazon-textract-list-adapters-response
- name: StartDocumentAnalysisRequest
  property_count: 9
  slug: amazon-textract-start-document-analysis-request
- name: StartDocumentAnalysisResponse
  property_count: 1
  slug: amazon-textract-start-document-analysis-response
- name: StartDocumentTextDetectionRequest
  property_count: 6
  slug: amazon-textract-start-document-text-detection-request
- name: StartExpenseAnalysisRequest
  property_count: 6
  slug: amazon-textract-start-expense-analysis-request
- name: StartExpenseAnalysisResponse
  property_count: 1
  slug: amazon-textract-start-expense-analysis-response
- name: StartLendingAnalysisRequest
  property_count: 6
  slug: amazon-textract-start-lending-analysis-request
- name: UpdateAdapterRequest
  property_count: 4
  slug: amazon-textract-update-adapter-request
- name: UpdateAdapterResponse
  property_count: 6
  slug: amazon-textract-update-adapter-response
json_structures:
- name: Amazon Textract Document Analysis Structure
  property_count: 0
  slug: amazon-textract-document-analysis-structure
- name: Amazon Textract Documentanalysis Structure
  property_count: 0
  slug: amazon-textract-documentanalysis-structure
jsonld:
- class_count: 0
  name: Amazon Textract Context
  property_count: 8
  slug: amazon-textract-context
layout: provider
modified: '2026-05-19'
name: Amazon Textract
nav: Providers
network: true
overview: 'Amazon Textract is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Async Operations API, Document Analysis API, Expense Analysis API, and 5 more. Tagged areas include Amazon Web Services, Document Processing, Machine Learning, and OCR.


  The Amazon Textract catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Textract''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, support, developer console, and 42 more developer resources.'
plans:
- name: Amazon Textract Plans Pricing
  plan_count: 13
  slug: amazon-textract-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 17
  name: Amazon Textract Rate Limits
  slug: amazon-textract-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Textract — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-textract-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Textract API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-textract-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Amazon Textract API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: amazon-textract-spectral-rules
score:
  band: exemplar
  composite: 73.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.68
  coverage:
    artifact_dirs: 44
    catalog_earned: 85.0
    catalog_earned_first_party: 24.0
    catalog_gap: 30.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 77.0
    developer_ergonomics: 63.4
    discoverability: 82.1
    operational_transparency: 71.4
  previous_composite: 73.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-textract/amazon-textract-2026-06-20T171833.png
security:
- kind: authentication
  name: Amazon Textract Authentication
  slug: amazon-textract-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Textract Domain Security
  slug: amazon-textract-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Textract Vulnerability Disclosure
  slug: amazon-textract-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Textract Trust Center
  slug: amazon-textract-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: amazon-textract-analyze-document-async
  slug: amazon-textract-analyze-document-async
  url: https://artifacts.apis.io/amazon-textract/skills/amazon-textract-analyze-document-async.md
- name: amazon-textract-analyze-expense
  slug: amazon-textract-analyze-expense
  url: https://artifacts.apis.io/amazon-textract/skills/amazon-textract-analyze-expense.md
slug: amazon-textract
tags:
- Amazon Web Services
- Document Processing
- Machine Learning
- OCR
use_cases:
- description: Use Amazon Textract to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/textract/
---
