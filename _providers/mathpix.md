---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Mathpix Agentic Access
  operation_count: 19
  slug: mathpix-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 5
apis:
- baseURL: https://api.mathpix.com
  baseurl_source: spec
  description: Recognize handwritten math, text, and chemistry from raw stroke coordinates (x/y arrays) via v3/strokes. Pairs with the App Tokens API and strokes_session_id for client-side digital-ink capture in bro
  name: Mathpix Strokes API
  phrasing_intents:
  - id: processStrokes
    intent: Recognize handwriting from stroke coordinates
    question: How do I turn handwritten strokes into LaTeX or MathML?
  phrasing_ops: 1
  slug: mathpix-strokes-api
- baseURL: https://api.mathpix.com
  baseurl_source: spec
  description: Mint short-lived client-side app_token credentials (30 seconds to 12 hours; 5 minutes by default) so browsers, mobile clients, and digital-ink surfaces can call Mathpix without exposing the long-lived
  name: Mathpix App Tokens API
  phrasing_intents:
  - id: createAppToken
    intent: Mint a short-lived app token
    question: How do I issue a temporary app token for a browser or mobile app?
  phrasing_ops: 1
  slug: mathpix-app-tokens-api
- baseURL: https://api.mathpix.com
  baseurl_source: spec
  description: Process multiple images in one request.
  name: Mathpix Batches API
  phrasing_intents:
  - id: submitBatch
    intent: Submit a batch of images for OCR
    question: How do I send a batch of image URLs to Mathpix for OCR?
  - id: getBatchResults
    intent: Get OCR results for a batch
    question: How do I fetch the OCR results for a batch I submitted?
  phrasing_ops: 2
  slug: mathpix-batches-api
- baseURL: https://api.mathpix.com
  baseurl_source: spec
  description: Convert Mathpix Markdown into export formats.
  name: Mathpix Conversions API
  phrasing_intents:
  - id: convertMarkdown
    intent: Convert Mathpix Markdown to DOCX, LaTeX, HTML, PDF or PPTX
    question: How do I turn a Mathpix Markdown document into a Word or PDF file?
  - id: getConversionStatus
    intent: Check a conversion job's status
    question: Has my Markdown conversion finished yet?
  phrasing_ops: 2
  slug: mathpix-conversions-api
- baseURL: https://api.mathpix.com
  baseurl_source: spec
  description: Process a single image for STEM OCR.
  name: Mathpix Images API
  phrasing_intents:
  - id: processImage
    intent: Recognize text and math in an image
    question: How do I turn a handwritten equation in a photo into LaTeX?
  phrasing_ops: 1
  slug: mathpix-images-api
- baseURL: https://api.mathpix.com
  baseurl_source: spec
  description: Inspect OCR consumption.
  name: Mathpix Usage API
  phrasing_intents:
  - id: queryOcrUsage
    intent: Query OCR usage by type or app
    question: How much OCR usage has my app consumed this month?
  phrasing_ops: 1
  slug: mathpix-usage-api
- baseURL: https://api.mathpix.com
  baseurl_source: spec
  description: Submit, monitor, and retrieve document OCR jobs.
  name: Mathpix Documents API
  phrasing_intents:
  - id: processDocument
    intent: Submit a document for OCR
    question: How do I turn a PDF into editable text with Mathpix OCR?
  - id: getDocumentStatus
    intent: Check OCR job status
    question: Has my submitted document finished processing yet?
  - id: deleteDocument
    intent: Delete an OCR job and its outputs
    question: Can I permanently remove a document I submitted for OCR?
  - id: streamDocument
    intent: Stream OCR results as pages complete
    question: Can I get OCR results as each page finishes, not at the end?
  - id: downloadMmd
    intent: Download Mathpix Markdown
    question: Where do I get the Mathpix Markdown version of my OCR results?
  - id: downloadMd
    intent: Download standard Markdown
    question: Can I get a plain Markdown version of my OCR results?
  - id: downloadDocx
    intent: Download DOCX
    question: Can I download my OCR results as a Word document?
  - id: downloadTexZip
    intent: Download LaTeX archive
    question: Can I download my OCR results as a LaTeX archive?
  phrasing_ops: 11
  slug: mathpix-documents-api
artifact_total: 51
asyncapis:
- description: ''
  name: Mathpix Webhooks
  slug: mathpix-webhooks
collections:
- collection_type: postman
  name: Mathpix App Tokens API
  slug: postman-mathpix-app-tokens-api
- collection_type: postman
  name: Mathpix App Tokens Batches API
  slug: postman-mathpix-batches-api
- collection_type: postman
  name: Mathpix App Tokens Conversions API
  slug: postman-mathpix-conversions-api
- collection_type: postman
  name: Mathpix App Tokens Images API
  slug: postman-mathpix-images-api
- collection_type: postman
  name: Mathpix App Tokens Strokes API
  slug: postman-mathpix-strokes-api
- collection_type: postman
  name: Mathpix App Tokens Usage API
  slug: postman-mathpix-usage-api
- collection_type: open
  name: Mathpix App Tokens API
  slug: open-mathpix-app-tokens-api
- collection_type: open
  name: Mathpix Batch API
  slug: open-mathpix-batch-api
- collection_type: open
  name: Mathpix App Tokens Batches API
  slug: open-mathpix-batches-api
- collection_type: open
  name: Mathpix App Tokens Conversions API
  slug: open-mathpix-conversions-api
- collection_type: open
  name: Mathpix Convert API
  slug: open-mathpix-convert-api
- collection_type: open
  name: Mathpix Document OCR Documents API
  slug: open-mathpix-documents-api
- collection_type: open
  name: Mathpix Image OCR API
  slug: open-mathpix-image-ocr-api
- collection_type: open
  name: Mathpix App Tokens Images API
  slug: open-mathpix-images-api
- collection_type: open
  name: Mathpix OCR Usage API
  slug: open-mathpix-ocr-usage-api
- collection_type: open
  name: Mathpix App Tokens Strokes API
  slug: open-mathpix-strokes-api
- collection_type: open
  name: Mathpix App Tokens Usage API
  slug: open-mathpix-usage-api
common:
- group: build
  href: https://artifacts.apis.io/mathpix/cli/mathpix-cli.yml
  title: ''
  type: CLI
  url: cli/mathpix-cli.yml
- group: other
  href: https://artifacts.apis.io/mathpix/overlays/mathpix-app-tokens-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mathpix-app-tokens-api-phrasing-overlay.yaml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mathpix.com/terms
- group: design
  href: https://artifacts.apis.io/mathpix/rules/mathpix-rules.yml
  title: ''
  type: Spectral
  url: rules/mathpix-rules.yml
- group: design
  href: https://artifacts.apis.io/mathpix/rules/mathpix-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mathpix-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/mathpix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mathpix/asyncapi/mathpix-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mathpix-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mathpix/data-model/mathpix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mathpix-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mathpix/changelog/mathpix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mathpix-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mathpix.com/security
- group: design
  href: https://artifacts.apis.io/mathpix/errors/mathpix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mathpix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mathpix/conformance/mathpix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mathpix-conformance.yml
- group: other
  href: https://artifacts.apis.io/mathpix/hosts/mathpix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mathpix-hosts.yml
- group: other
  href: https://artifacts.apis.io/mathpix/vendors/mathpix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mathpix-vendors.yml
- group: build
  href: https://artifacts.apis.io/mathpix/packages/mathpix-packages.yml
  title: ''
  type: Packages
  url: packages/mathpix-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://mathpix.com/blog/webhooks
- group: auth
  title: ''
  type: Security
  url: https://mathpix.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://mathpix.com/docs/snip/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://mathpix.com/docs/mpx/getting-started
- group: auth
  href: https://artifacts.apis.io/mathpix/security/mathpix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mathpix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mathpix/security/mathpix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mathpix-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/mathpix/capabilities/mathpix-capability-edges.yml
  title: Mathpix Business Capability Map
  type: CapabilityMap
  url: capabilities/mathpix-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.mathpix.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mathpix/overview
- group: agent
  href: https://artifacts.apis.io/mathpix/agentic-access/mathpix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mathpix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mathpix/security/mathpix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mathpix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mathpix/authentication/mathpix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mathpix-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mathpix
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/MathpixApp
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Mathpix
- group: start
  title: Mathpix Developer Documentation
  type: Portal
  url: https://docs.mathpix.com
- group: docs
  title: API Reference
  type: Documentation
  url: https://docs.mathpix.com/reference/introduction
- group: docs
  title: Authentication Guide
  type: Documentation
  url: https://docs.mathpix.com/guides/authentication
- group: commercial
  title: Pricing
  type: Pricing
  url: https://mathpix.com/pricing
- group: start
  title: Sign Up
  type: Signup
  url: https://accounts.mathpix.com/signup
- group: start
  title: Console Login
  type: Login
  url: https://accounts.mathpix.com/login
- group: start
  title: Mathpix Console
  type: Console
  url: https://console.mathpix.com
- group: company
  title: Mathpix Blog
  type: Blog
  url: https://mathpix.com/blog
- group: operate
  title: Support Email
  type: Support
  url: mailto:support@mathpix.com
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://mathpix.com/privacy
- group: build
  title: Python SDK (mpxpy)
  type: SDKs
  url: https://github.com/Mathpix/mpxpy
- group: build
  title: iOS Client
  type: SDKs
  url: https://github.com/Mathpix/ios-client
- group: build
  title: Mathpix CLI (mpx)
  type: CLI
  url: https://github.com/Mathpix/mpx-cli
- group: build
  title: API Examples
  type: Examples
  url: https://github.com/Mathpix/api-examples
- group: build
  title: mathpix-markdown-it (Markdown + LaTeX renderer)
  type: Tools
  url: https://github.com/Mathpix/mathpix-markdown-it
- group: build
  title: VS Code Extension for Mathpix Markdown
  type: Tools
  url: https://github.com/Mathpix/vscode-mathpix-markdown
- group: build
  title: PDF Accessibility Toolkit (WCAG 2.1 AA)
  type: Tools
  url: https://github.com/Mathpix/PDF_Accessibility
- group: other
  title: Snip (collaborative MMD editor)
  type: Application
  url: https://snip.mathpix.com
- group: other
  title: Snipping Tool (desktop)
  type: Application
  url: https://snip.mathpix.com/download
- group: other
  title: Chrome Extension
  type: Application
  url: https://chromewebstore.google.com/detail/mathpix-snipping-tool/
- group: commercial
  href: https://artifacts.apis.io/mathpix/plans/mathpix-plans-pricing.yml
  title: API Commons Plans
  type: Plans
  url: plans/mathpix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mathpix/rate-limits/mathpix-rate-limits.yml
  title: API Commons Rate Limits
  type: RateLimits
  url: rate-limits/mathpix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mathpix/finops/mathpix-finops.yml
  title: FinOps / FOCUS Alignment
  type: FinOps
  url: finops/mathpix-finops.yml
- group: design
  href: https://artifacts.apis.io/mathpix/vocabulary/mathpix-vocabulary.yml
  title: Mathpix Vocabulary
  type: Vocabulary
  url: vocabulary/mathpix-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mathpix/rules/mathpix-rules.yml
  title: Mathpix Spectral Ruleset
  type: SpectralRules
  url: rules/mathpix-rules.yml
- group: design
  href: https://artifacts.apis.io/mathpix/json-ld/mathpix-context.jsonld
  title: Mathpix JSON-LD Context
  type: JSONLD
  url: json-ld/mathpix-context.jsonld
- group: other
  href: https://artifacts.apis.io/mathpix/privacy/mathpix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mathpix-privacy-policy.yml
created: '2026-05-25'
description: Mathpix offers advanced OCR and document conversion services tailored for scientific, technical, and educational content. Its APIs transform images, handwritten notes, digital ink strokes, and PDF files into LaTeX, Markdown, and other structured formats. Features include batch processing, short‑lived app tokens for client‑side security, usage reporting, and support for a wide range of languages and symbols across mathematics, chemistry, and engineering domains.
examples:
- key_count: 7
  name: Mathpix Batch Example
  slug: mathpix-batch-example
- key_count: 7
  name: Mathpix Convert Markdown Example
  slug: mathpix-convert-markdown-example
- key_count: 8
  name: Mathpix Process Document Example
  slug: mathpix-process-document-example
- key_count: 6
  name: Mathpix Process Image Example
  slug: mathpix-process-image-example
- key_count: 6
  name: Mathpix Strokes Example
  slug: mathpix-strokes-example
finops:
- has_sources: true
  method: derived
  name: Mathpix Finops
  primary_unit: image
  service_category: ''
  slug: mathpix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mathpix.png
json_schemas:
- name: AppTokenRequest
  property_count: 2
  slug: mathpix-app-token-request
- name: AppTokenResponse
  property_count: 3
  slug: mathpix-app-token-response
- name: Mathpix Document OCR Job
  property_count: 0
  slug: mathpix-document-result
- name: Mathpix Image OCR Result
  property_count: 17
  slug: mathpix-image-result
- name: StrokesRequest
  property_count: 4
  slug: mathpix-strokes-request
- name: StrokesResponse
  property_count: 14
  slug: mathpix-strokes-response
jsonld:
- class_count: 0
  name: Mathpix Context
  property_count: 8
  slug: mathpix-context
layout: provider
modified: '2026-09-15'
name: Mathpix
nav: Providers
network: true
overview: 'Mathpix publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Strokes API, App Tokens API, Batches API, and 4 more. Tagged areas include OCR, STEM, Math, Chemistry, and Document Conversion.


  The Mathpix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Mathpix''s developer surface includes CLI, changelog, getting-started guide, authentication, GitHub presence, developer portal, documentation, and 50 more developer resources.'
plans:
- name: Mathpix Plans Pricing
  plan_count: 5
  slug: mathpix-plans-pricing
- name: Mathpix Price Estimates
  plan_count: 0
  slug: mathpix-price-estimates
random_paper: 3
rate_limits:
- limit_count: 7
  name: Mathpix Rate Limits
  slug: mathpix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mathpix — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mathpix-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Mathpix API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: mathpix-rules
score:
  band: strong
  composite: 65.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.2
  coverage:
    artifact_dirs: 41
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 70.7
    developer_ergonomics: 75.0
    discoverability: 62.5
    operational_transparency: 42.9
  previous_composite: 65.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mathpix/mathpix-2026-06-20T185033.png
security:
- kind: authentication
  name: Mathpix Authentication
  slug: mathpix-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Mathpix Domain Security
  slug: mathpix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mathpix Vulnerability Disclosure
  slug: mathpix-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Mathpix Trust Center
  slug: mathpix-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: mathpix-conversions
  slug: mathpix-conversions
  url: https://artifacts.apis.io/mathpix/skills/mathpix-conversions.md
- name: mathpix-process-and-download
  slug: mathpix-process-and-download
  url: https://artifacts.apis.io/mathpix/skills/mathpix-process-and-download.md
- name: mathpix-submit-batch-and-get-results
  slug: mathpix-submit-batch-and-get-results
  url: https://artifacts.apis.io/mathpix/skills/mathpix-submit-batch-and-get-results.md
slug: mathpix
tags:
- OCR
- STEM
- Math
- Chemistry
- Document Conversion
- PDF
- LaTeX
- Handwriting
- Artificial Intelligence
- Machine Learning
website: https://www.mathpix.com/
---
