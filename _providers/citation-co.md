---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 1
  name: Citation Agentic Access
  operation_count: 47
  slug: citation-co-agentic-access
  summary_line: 47 operations · 26 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Balance API from Citation — 1 operation(s) for balance.
  name: Citation Balance API
  phrasing_intents:
  - id: balance
    intent: Check my available API credits
    question: How many API credits do I have left?
  phrasing_ops: 1
  slug: citation-co-balance-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Checks API from Citation — 1 operation(s) for checks.
  name: Citation Checks API
  phrasing_intents:
  - id: checkJob
    intent: Queue a Check review of a document
    question: How do I queue a Check review of my document?
  phrasing_ops: 1
  slug: citation-co-checks-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Documents API from Citation — 17 operation(s) for documents.
  name: Citation Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List documents in my workspace
    question: Which documents can my API key see in its workspace?
  - id: createDocument
    intent: Create a new document
    question: How do I create a new blank document with a title?
  - id: readDocument
    intent: Read a document's text
    question: How do I read the text of a document from a given offset?
  - id: updateDocument
    intent: Update a document's text or title
    question: How do I change the title of an existing document?
  - id: trashDocument
    intent: Move a document to trash
    question: How do I delete a document without permanently removing it?
  - id: restoreDocument
    intent: Restore a trashed document
    question: How do I bring a document back from the trash?
  - id: history
    intent: List a document's version history
    question: Which versions have been saved for a document?
  - id: historyEntry
    intent: Read a saved document version
    question: How do I read the plain text of a saved document version?
  phrasing_ops: 25
  slug: citation-co-documents-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Events API from Citation — 1 operation(s) for events.
  name: Citation Events API
  phrasing_intents:
  - id: events
    intent: Read document, source and job events
    question: What document, source and job events happened in my workspace?
  phrasing_ops: 1
  slug: citation-co-events-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Exports API from Citation — 1 operation(s) for exports.
  name: Citation Exports API
  phrasing_intents:
  - id: exportJob
    intent: Export a document as DOCX, PDF, TXT, BibTeX or RIS
    question: How do I export a document as a PDF or BibTeX?
  phrasing_ops: 1
  slug: citation-co-exports-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Files API from Citation — 3 operation(s) for files.
  name: Citation Files API
  phrasing_intents:
  - id: deleteFile
    intent: Delete a private file
    question: How do I delete a private file and release its storage?
  - id: upload
    intent: Upload a DOCX, TXT or PDF file
    question: How do I upload a DOCX, TXT or PDF to the private API?
  - id: download
    intent: Download a ready private file
    question: How do I download a private file that's ready?
  phrasing_ops: 3
  slug: citation-co-files-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Imports API from Citation — 1 operation(s) for imports.
  name: Citation Imports API
  phrasing_intents:
  - id: importJob
    intent: Import an uploaded file for citation processing
    question: How do I queue an uploaded file for citation import?
  phrasing_ops: 1
  slug: citation-co-imports-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Jobs API from Citation — 5 operation(s) for jobs.
  name: Citation Jobs API
  phrasing_intents:
  - id: job
    intent: Check a job's status or result
    question: Has my Check job finished yet?
  - id: cancelJob
    intent: Cancel a running job
    question: How do I stop a job that is still running?
  - id: checkReview
    intent: Read Check review progress and findings
    question: What progress has my Check job made?
  - id: applyWriting
    intent: Apply writing suggestions to the document
    question: How do I accept the suggestions from a writing job?
  - id: decideFinding
    intent: Accept or dismiss a Check finding
    question: How do I mark a Check finding as accepted or dismissed?
  phrasing_ops: 5
  slug: citation-co-jobs-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Ledger API from Citation — 1 operation(s) for ledger.
  name: Citation Ledger API
  phrasing_intents:
  - id: ledger
    intent: Read API credit movements
    question: How do I see my account's API credit spending history?
  phrasing_ops: 1
  slug: citation-co-ledger-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Me API from Citation — 1 operation(s) for me.
  name: Citation Me API
  phrasing_intents:
  - id: connection
    intent: Verify my API key and read its account
    question: Is my API key still valid and what scopes does it have?
  phrasing_ops: 1
  slug: citation-co-me-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Pricing API from Citation — 1 operation(s) for pricing.
  name: Citation Pricing API
  phrasing_intents:
  - id: pricing
    intent: Read API credit prices and charges
    question: How many credits does each paid operation cost?
  phrasing_ops: 1
  slug: citation-co-pricing-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Sources API from Citation — 1 operation(s) for sources.
  name: Citation Sources API
  phrasing_intents:
  - id: resolveJob
    intent: Look up sources by DOI, ISBN or URL
    question: How do I resolve a DOI or ISBN to a source?
  phrasing_ops: 1
  slug: citation-co-sources-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Webhooks API from Citation — 3 operation(s) for webhooks.
  name: Citation Webhooks API
  phrasing_intents:
  - id: webhooks
    intent: List webhook subscriptions
    question: Which webhooks am I subscribed to?
  - id: createWebhook
    intent: Subscribe a URL to events
    question: How do I send webhook events to my own HTTPS endpoint?
  - id: deleteWebhook
    intent: Unsubscribe a webhook
    question: How do I stop a webhook from receiving events?
  - id: webhookDeliveries
    intent: Check a webhook's delivery history
    question: Did my webhook receive the events I sent?
  phrasing_ops: 4
  slug: citation-co-webhooks-api
- baseURL: https://citation.co/api/v1
  baseurl_source: declared
  description: The Write API from Citation — 1 operation(s) for write.
  name: Citation Write API
  phrasing_intents:
  - id: writeJob
    intent: Write a proposal for a document section
    question: How do I get a proposal for a section of a document?
  phrasing_ops: 1
  slug: citation-co-write-api
artifact_total: 45
common:
- group: other
  href: https://artifacts.apis.io/citation-co/capabilities/citation-co-capability-edges.yml
  title: Citation Business Capability Map
  type: CapabilityMap
  url: capabilities/citation-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/citation-co/agentic-access/citation-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citation-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/citation-co/rules/citation-co-rules.yml
  title: ''
  type: Spectral
  url: rules/citation-co-rules.yml
- group: design
  href: https://artifacts.apis.io/citation-co/json-ld/citation-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citation-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/citation-co/vocabulary/citation-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citation-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/citation-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/citation-co/data-model/citation-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citation-co-data-model.yml
- group: build
  href: https://artifacts.apis.io/citation-co/cli/citation-co-cli.yml
  title: ''
  type: CLI
  url: cli/citation-co-cli.yml
- group: design
  href: https://artifacts.apis.io/citation-co/conventions/citation-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/citation-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/citation-co/conventions/citation-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/citation-co-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://citation.co/security
- group: auth
  href: https://artifacts.apis.io/citation-co/authentication/citation-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citation-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/citation-co/scopes/citation-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/citation-co-scopes.yml
- group: design
  href: https://artifacts.apis.io/citation-co/errors/citation-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citation-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/citation-co/conformance/citation-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citation-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citation-co/llms/citation-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citation-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/citation-co/mcp/citation-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/citation-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/citation-co/well-known/citation-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citation-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/citation-co/hosts/citation-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citation-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/citation-co/vendors/citation-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/citation-co-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://citation.co/security
- group: auth
  href: https://artifacts.apis.io/citation-co/security/citation-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/citation-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/citation-co/security/citation-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/citation-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/citation-co/security/citation-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citation-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citation.co/
- group: docs
  title: ''
  type: Documentation
  url: https://citation.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://citation.co/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://citation.co/docs/start-guide
- group: operate
  title: ''
  type: Support
  url: https://citation.co/contact
- group: company
  title: ''
  type: Blog
  url: https://citation.co/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/citationco
- group: commercial
  title: ''
  type: Pricing
  url: https://citation.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://citation.co/signup
- group: start
  title: ''
  type: Login
  url: https://citation.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citation.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citation.co/privacy
- group: commercial
  href: https://artifacts.apis.io/citation-co/terms/citation-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citation-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citation-co/privacy/citation-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citation-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citation-co/compliance/citation-co-compliance.yml
  title: ''
  type: Attestations
  url: compliance/citation-co-compliance.yml
- group: other
  href: https://artifacts.apis.io/citation-co/eligibility/citation-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citation-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citation-co/ai-preferences/citation-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citation-co-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://citation.co/openapi.json
  - status: 401
    url: https://citation.co/mcp
  - status: 200
    url: https://citation.co/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Citation provides a web-based citation generator and writing workspace that supports APA, MLA, Chicago and other citation styles. Users can create citations by entering URLs, DOIs, ISBNs or titles, manage sources, organize research files, and export bibliographies. The platform offers a free tier with usage limits and paid plans for higher allowances, and includes AI‑assisted suggestions and source verification.
image: https://citation.co/opengraph-image.jpg
json_schemas:
- name: AcceptedJob
  property_count: 3
  slug: citation-co-accepted-job
- name: Balance
  property_count: 3
  slug: citation-co-balance
- name: CheckReview
  property_count: 3
  slug: citation-co-check-review
- name: check
  property_count: 4
  slug: citation-co-check
- name: Connection
  property_count: 6
  slug: citation-co-connection
- name: context
  property_count: 2
  slug: citation-co-context
- name: Deleted
  property_count: 1
  slug: citation-co-deleted
- name: DeliveriesPage
  property_count: 3
  slug: citation-co-deliveries-page
- name: EventsPage
  property_count: 3
  slug: citation-co-events-page
- name: export
  property_count: 4
  slug: citation-co-export
- name: FileResult
  property_count: 4
  slug: citation-co-file-result
- name: import
  property_count: 4
  slug: citation-co-import
- name: Job
  property_count: 11
  slug: citation-co-job
- name: LedgerPage
  property_count: 3
  slug: citation-co-ledger-page
- name: Pricing
  property_count: 4
  slug: citation-co-pricing
- name: resolve
  property_count: 2
  slug: citation-co-resolve
- name: WebhookCreated
  property_count: 4
  slug: citation-co-webhook-created
- name: webhook
  property_count: 2
  slug: citation-co-webhook
- name: Webhooks
  property_count: 1
  slug: citation-co-webhooks
- name: write
  property_count: 15
  slug: citation-co-write
- name: WritingContext
  property_count: 2
  slug: citation-co-writing-context
jsonld:
- class_count: 56
  name: Citation Co Context
  property_count: 109
  slug: citation-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at citation.co.
  name: Citation MCP Server
  slug: citation-co-mcp-yml
modified: '2026-10-30'
name: Citation
nav: Providers
network: true
overview: 'Citation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Balance API, Checks API, Documents API, and 11 more. Tagged areas include Citations, Bibliography, Writing Tool, Academic, and Productivity.


  The Citation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Citation''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 34 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 0
  name: Citation Rate Limits
  slug: citation-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Citation API Rules
  rule_count: 17
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 0
  slug: citation-co-rules
scopes:
- name: Citation Scopes
  scope_count: 13
  slug: citation-co-scopes
  summary_line: 13 scopes
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.13
      facet: regulatory
      mean: 18.4
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.76
  coverage:
    artifact_dirs: 39
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 19.7
    contract_quality: 72.0
    developer_ergonomics: 62.1
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/citation-co/citation-co-2026-11-03T124221.png
security:
- kind: authentication
  name: Citation Authentication
  slug: citation-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Citation Domain Security
  slug: citation-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Citation Vulnerability Disclosure
  slug: citation-co-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Citation Trust Center
  slug: citation-co-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: citation-co
tags:
- Citations
- Bibliography
- Writing Tool
- Academic
- Productivity
website: https://citation.co/
---
