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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Veryfi Agentic Access
  operation_count: 26
  slug: veryfi-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 1
apis:
- description: The Veryfi Receipts & Invoices API uses AI-powered OCR to extract structured JSON data from receipts, invoices, bills, and other financial documents. It supports documents in PDF and image formats and
  name: Veryfi Receipts & Invoices API
  slug: receipts-invoices-api
- description: The Veryfi Bank Statements API extracts structured data from bank statements using AI-powered OCR, enabling automated reconciliation, fraud detection, and financial data capture workflows.
  name: Veryfi Bank Statements API
  slug: bank-statements-api
- description: The Veryfi W-2 API extracts structured data from W-2 wage and tax statements using AI-powered OCR, enabling automated processing of employee wage and tax documents for tax preparation and loan approva
  name: Veryfi W-2 API
  slug: w2-api
- description: The Veryfi W-9 API extracts structured data from W-9 Request for Taxpayer Identification forms including TIN, entity type, and address information for HR and vendor management workflows.
  name: Veryfi W-9 API
  slug: w9-api
- description: The Veryfi Checks API extracts bank routing numbers, account numbers, check numbers, payee names, amounts, and dates from check images using AI-powered OCR.
  name: Veryfi Checks API
  slug: checks-api
- description: The Veryfi ∀Docs (Any Documents) API extracts data from any custom document type using named blueprints. Supports contracts, custom forms, and any unstructured document where standard OCR APIs don't a
  name: Veryfi Any Documents API
  slug: any-docs-api
- description: The Veryfi Classification API determines the document type before processing, enabling intelligent routing to the appropriate extraction endpoint.
  name: Veryfi Classification API
  slug: classification-api
- baseURL: https://api.veryfi.com/api/v8
  baseurl_source: spec
  description: The Any Documents API from Veryfi — 2 operation(s) for any documents.
  name: Veryfi Any Documents API
  slug: veryfi-any-documents-api
- baseURL: https://api.veryfi.com/api/v8
  baseurl_source: spec
  description: The Bank Statements API from Veryfi — 2 operation(s) for bank statements.
  name: Veryfi Bank Statements API
  slug: veryfi-bank-statements-api
- baseURL: https://api.veryfi.com/api/v8
  baseurl_source: spec
  description: The Checks API from Veryfi — 2 operation(s) for checks.
  name: Veryfi Checks API
  slug: veryfi-checks-api
- baseURL: https://api.veryfi.com/api/v8
  baseurl_source: spec
  description: The Classification API from Veryfi — 1 operation(s) for classification.
  name: Veryfi Classification API
  slug: veryfi-classification-api
- baseURL: https://api.veryfi.com/api/v8
  baseurl_source: spec
  description: The Documents API from Veryfi — 2 operation(s) for documents.
  name: Veryfi Documents API
  slug: veryfi-documents-api
- baseURL: https://api.veryfi.com/api/v8
  baseurl_source: spec
  description: The W-2 Forms API from Veryfi — 2 operation(s) for w-2 forms.
  name: Veryfi W-2 Forms API
  slug: veryfi-w-2-forms-api
- baseURL: https://api.veryfi.com/api/v8
  baseurl_source: spec
  description: The W-9 Forms API from Veryfi — 2 operation(s) for w-9 forms.
  name: Veryfi W-9 Forms API
  slug: veryfi-w-9-forms-api
artifact_total: 55
collections:
- collection_type: postman
  name: Veryfi OCR Any Documents API
  slug: postman-veryfi-any-documents-api
- collection_type: postman
  name: Veryfi OCR Any Documents Bank Statements API
  slug: postman-veryfi-bank-statements-api
- collection_type: postman
  name: Veryfi OCR Any Documents Checks API
  slug: postman-veryfi-checks-api
- collection_type: postman
  name: Veryfi OCR Any Documents Classification API
  slug: postman-veryfi-classification-api
- collection_type: postman
  name: Veryfi OCR Any Documents API
  slug: postman-veryfi-documents-api
- collection_type: postman
  name: Veryfi OCR Any Documents W-2 Forms API
  slug: postman-veryfi-w-2-forms-api
- collection_type: postman
  name: Veryfi OCR Any Documents W-9 Forms API
  slug: postman-veryfi-w-9-forms-api
- collection_type: open
  name: Veryfi OCR Any Documents API
  slug: open-veryfi-any-documents-api
- collection_type: open
  name: Veryfi OCR Any Documents Bank Statements API
  slug: open-veryfi-bank-statements-api
- collection_type: open
  name: Veryfi OCR Any Documents Checks API
  slug: open-veryfi-checks-api
- collection_type: open
  name: Veryfi OCR Any Documents Classification API
  slug: open-veryfi-classification-api
- collection_type: open
  name: Veryfi OCR Any Documents API
  slug: open-veryfi-documents-api
- collection_type: open
  name: Veryfi OCR API
  slug: open-veryfi-ocr
- collection_type: open
  name: Veryfi OCR Any Documents W-2 Forms API
  slug: open-veryfi-w-2-forms-api
- collection_type: open
  name: Veryfi OCR Any Documents W-9 Forms API
  slug: open-veryfi-w-9-forms-api
common:
- group: other
  href: https://artifacts.apis.io/veryfi/capabilities/veryfi-capability-edges.yml
  title: Veryfi Business Capability Map
  type: CapabilityMap
  url: capabilities/veryfi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/veryfi/plans/veryfi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veryfi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/veryfi/rate-limits/veryfi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veryfi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veryfi/finops/veryfi-finops.yml
  title: ''
  type: FinOps
  url: finops/veryfi-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.veryfi.com/engineering/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/veryfi/overview
- group: agent
  href: https://artifacts.apis.io/veryfi/agentic-access/veryfi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veryfi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/veryfi/security/veryfi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/veryfi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/veryfi/security/veryfi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veryfi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veryfi/security/veryfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veryfi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/veryfi/authentication/veryfi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veryfi-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/veryfi-inc
- group: company
  title: Veryfi - OCR APIs for Invoices, Receipts, Checks
  type: Website
  url: https://www.veryfi.com/
- group: docs
  title: Veryfi API Documentation
  type: Documentation
  url: https://docs.veryfi.com/
- group: start
  title: Veryfi Interactive API Docs
  type: Console
  url: https://hub.veryfi.com/
- group: start
  title: Veryfi API Sign Up
  type: Signup
  url: https://app.veryfi.com/signup/api/
- group: operate
  title: Veryfi Help Center
  type: Support
  url: https://faq.veryfi.com/
- group: build
  title: Veryfi GitHub Organization
  type: GitHubOrganization
  url: https://github.com/veryfi
- group: commercial
  title: Veryfi Privacy Policy
  type: PrivacyPolicy
  url: https://www.veryfi.com/privacy-policy/
- group: commercial
  title: Veryfi Terms of Service
  type: TermsOfService
  url: https://www.veryfi.com/terms-of-service/
- group: build
  title: Veryfi Python SDK (PyPI)
  type: SDKs
  url: https://pypi.org/project/veryfi/
- group: build
  title: Veryfi Node.js SDK (npm)
  type: SDKs
  url: https://www.npmjs.com/package/veryfi
- group: build
  title: ''
  type: Integrations
  url: https://www.veryfi.com/integrations/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/veryfi/mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-openclaw-skill
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.veryfi.com/llms.txt
- group: other
  href: https://artifacts.apis.io/veryfi/compliance/veryfi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/veryfi-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/document-to-markdown-claude
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-lens-headless-credit-cards-android-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-lens-receipts-android-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-lens-credit-cards-android-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-lens-long-receipts-android-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-lens-checks-android-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-lens-business-cards-android-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-lens-w9-android-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-lens-w2-android-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-lens-ocr-android-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/veryfi/veryfi-lens-headless-receipts-android-demo
created: '2026-05-03'
description: Veryfi provides AI-powered OCR APIs for extracting structured data from financial documents including receipts, invoices, bank statements, checks, W-2s, W-8s, W-9s, business cards, contracts, and custom documents. The platform captures line items, taxes, totals, barcodes, vendor details, and more across 91 currencies and 38 languages with enterprise-grade accuracy. Veryfi offers SDKs in Python, Node.js, Go, Java, Swift, C#, Ruby, PHP, Rust, Kotlin, and Dart, plus mobile SDKs (Veryfi Lens) for iOS, Android, React Native, Ionic, Xamarin, and Cordova.
examples:
- key_count: 2
  name: Veryfi Process Bank Statement Example
  slug: veryfi-process-bank-statement-example
- key_count: 2
  name: Veryfi Process Document Example
  slug: veryfi-process-document-example
- key_count: 2
  name: Veryfi Process W2 Example
  slug: veryfi-process-w2-example
finops:
- has_sources: true
  method: generated
  name: Veryfi Finops
  primary_unit: ''
  service_category: Document AI / OCR
  slug: veryfi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/veryfi.png
json_schemas:
- name: Veryfi Bank Statement
  property_count: 9
  slug: veryfi-bank-statement
- name: BankStatement
  property_count: 9
  slug: veryfi-bankstatement
- name: Check
  property_count: 9
  slug: veryfi-check
- name: Veryfi Document
  property_count: 16
  slug: veryfi-document
- name: Error
  property_count: 3
  slug: veryfi-error
- name: ProcessDocumentRequest
  property_count: 13
  slug: veryfi-processdocumentrequest
- name: W2Form
  property_count: 12
  slug: veryfi-w2form
- name: W9Form
  property_count: 10
  slug: veryfi-w9form
json_structures:
- name: Veryfi Document Structure
  property_count: 0
  slug: veryfi-document-structure
- name: Veryfi Structure
  property_count: 0
  slug: veryfi-structure
jsonld:
- class_count: 9
  name: Veryfi Context
  property_count: 28
  slug: veryfi-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-10-06'
name: Veryfi
nav: Providers
network: true
overview: 'Veryfi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Any Documents API, Bank Statements API, Checks API, and 11 more. Tagged areas include Artificial Intelligence, Document Processing, Finance, Invoices, and OCR.


  The Veryfi catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Veryfi''s developer surface includes engineering blog, authentication, documentation, developer console, signup flow, support, and 32 more developer resources.'
plans:
- name: Veryfi Plans Pricing
  plan_count: 3
  slug: veryfi-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Veryfi Rate Limits
  slug: veryfi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Veryfi — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: veryfi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Veryfi — ocr rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 7
  slug: veryfi-ocr-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.57
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.4
  facets:
    access_clarity: 44.7
    contract_governance: 13.6
    contract_quality: 68.1
    developer_ergonomics: 49.3
    discoverability: 63.3
    operational_transparency: 19.0
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/veryfi/veryfi-2026-06-20T201000.png
security:
- kind: authentication
  name: Veryfi Authentication
  slug: veryfi-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Veryfi Domain Security
  slug: veryfi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Veryfi Vulnerability Disclosure
  slug: veryfi-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Veryfi Trust Center
  slug: veryfi-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 1
skills:
- name: veryfi-documents-ai
  slug: veryfi-documents-ai
slug: veryfi
tags:
- Artificial Intelligence
- Document Processing
- Finance
- Invoices
- OCR
- Receipts
- Tax Forms
website: https://www.veryfi.com/
---
