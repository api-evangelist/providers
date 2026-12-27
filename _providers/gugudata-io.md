---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: GuGuData Agentic Access
  operation_count: 405
  slug: gugudata-io-agentic-access
  summary_line: 405 operations · 36 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that exposes the GuGuData API tools available to the authorized account, with readable API documentation as resources and prompts for selecting A
  name: GuGuData Remote MCP
  slug: gugudata-remote-mcp
- baseURL: https://api.gugudata.io
  baseurl_source: declared
  description: AI & Knowledge — RAG knowledge base chat completions and global LLM real-time pricing & cost estimation APIs.
  name: GuGuData AI API
  slug: gugudata-io-ai-api
- baseURL: https://api.gugudata.io
  baseurl_source: declared
  description: Document & PDF — HTML/Markdown/Word/PPT/PDF conversion, OCR, splitting, and AI summary APIs.
  name: GuGuData Document API
  slug: gugudata-io-document-api
- baseURL: https://api.gugudata.io
  baseurl_source: declared
  description: Education & Universities — Global university directories, QS rankings, open academic evaluation, and US college institutions/programs/CIP APIs.
  name: GuGuData Education API
  slug: gugudata-io-education-api
- baseURL: https://api.gugudata.io
  baseurl_source: declared
  description: Finance & Markets — US/HK stock symbols, SEC EDGAR filings, global holidays/exchange calendars, sanctions screening, FDA/ClinicalTrials, and global macroeconomic data APIs.
  name: GuGuData Finance API
  slug: gugudata-io-finance-api
- baseURL: https://api.gugudata.io
  baseurl_source: declared
  description: Image & OCR — Image compression, image OCR text extraction, and image OCR to Word APIs.
  name: GuGuData Imagerecognition API
  slug: gugudata-io-imagerecognition-api
- baseURL: https://api.gugudata.io
  baseurl_source: declared
  description: Location & Telecom — IP geolocation, geographic coordinate conversion, and international phone formatting APIs.
  name: GuGuData Location API
  slug: gugudata-io-location-api
- baseURL: https://api.gugudata.io
  baseurl_source: declared
  description: QRcode & Barcode — Universal QR code, Wi-Fi QR code, barcode generation, and QR code decoding APIs.
  name: GuGuData Qrcode Barcode API
  slug: gugudata-io-qrcode-barcode-api
- baseURL: https://api.gugudata.io
  baseurl_source: declared
  description: Text & NLP — Language detection, text similarity, Simplified/Traditional Chinese conversion, and ISBN book metadata APIs.
  name: GuGuData Text API
  slug: gugudata-io-text-api
- baseURL: https://api.gugudata.io
  baseurl_source: declared
  description: Website Tools — URL extraction, rendering, SEO, DNS, SSL, WHOIS, and software supply chain security APIs.
  name: GuGuData Websitetools API
  slug: gugudata-io-websitetools-api
artifact_total: 31
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.gugudata.io</code
- group: agent
  href: https://artifacts.apis.io/gugudata-io/agentic-access/gugudata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gugudata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gugudata-io/rate-limits/gugudata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gugudata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gugudata-io/plans/gugudata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gugudata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gugudata-io/rules/gugudata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gugudata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gugudata-io/json-ld/gugudata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gugudata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gugudata-io/vocabulary/gugudata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gugudata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gugudata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gugudata-io/data-model/gugudata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gugudata-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/gugudata-io/conventions/gugudata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gugudata-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/gugudata-io/sandbox/gugudata-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gugudata-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/gugudata-io/scopes/gugudata-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gugudata-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/gugudata-io/lifecycle/gugudata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gugudata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gugudata-io/errors/gugudata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gugudata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gugudata-io/conformance/gugudata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gugudata-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gugudata-io/llms/gugudata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gugudata-io-llms.txt
- group: build
  href: https://artifacts.apis.io/gugudata-io/mcp/gugudata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gugudata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gugudata-io/mcp/gugudata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gugudata-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gugudata-io/well-known/gugudata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gugudata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gugudata-io/hosts/gugudata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gugudata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/gugudata-io/vendors/gugudata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gugudata-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gugudata-io/authentication/gugudata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gugudata-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://gugudata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gugudata.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://gugudata.io/list/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/gugudata/gugudata-io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gugudata
- group: start
  title: ''
  type: SignUp
  url: https://gugudata.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://gugudata.io/sign-in
- group: operate
  title: ''
  type: Support
  url: https://gugudata.io/aboutus/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gugudata.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gugudata.io/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/gugudata-io/security/gugudata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gugudata-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gugudata.io/privacy-policy/
created: '2026-12-25'
description: 'GuGuData (GuGuData, LLC, Dover, Delaware) publishes individually purchasable data and utility APIs for developers, automation systems and AI agents: normalized public and regulatory datasets (SEC EDGAR filings, sanctions screening, corporate registries, FDA and education data, macro series, exchange calendars), document conversion and OCR, QR and barcode generation, web content extraction (URL to Markdown, readability, screenshots, DNS/WHOIS/TLS checks) and LLM pricing feeds. Every API is described in a public OpenAPI 3.1 contract served from api.gugudata.io with appkey authentication, and is reachable through an OAuth-protected Remote MCP server at mcp.gugudata.io, a Postman collection and published Agent Skills. Plans are flat annual USD subscriptions per API with a limited free trial.'
image: https://gugudata.io/og-image.jpg
json_schemas:
- name: InstitutionSuccessResponse
  property_count: 2
  slug: gugudata-io-institution-success-response
- name: KnowledgeChatRequest
  property_count: 6
  slug: gugudata-io-knowledge-chat-request
- name: ProgramSuccessResponse
  property_count: 2
  slug: gugudata-io-program-success-response
- name: STConvertSuccessResponse
  property_count: 2
  slug: gugudata-io-stconvert-success-response
- name: UsSecEdgarInstitutionalHoldingsSuccessResponse
  property_count: 2
  slug: gugudata-io-us-sec-edgar-institutional-holdings-success-response
- name: UsStockSymbolsSuccessResponse
  property_count: 2
  slug: gugudata-io-us-stock-symbols-success-response
jsonld:
- class_count: 120
  name: Gugudata Io Context
  property_count: 233
  slug: gugudata-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gugudata.io over streamable HTTP requiring OAuth; 8 tools listed.
  name: GuGuData Remote MCP
  slug: io-gugudata-gugudata-io
modified: '2026-12-25'
name: GuGuData
nav: Providers
network: true
overview: 'GuGuData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including AI API, Document API, Education API, and 7 more. Tagged areas include Company, Data, Documents, OCR, and Web Scraping.


  The GuGuData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GuGuData''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, support, and 28 more developer resources.'
plans:
- name: GuGuData Plans Pricing
  plan_count: 2
  slug: gugudata-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: GuGuData Rate Limits
  slug: gugudata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: GuGuData API Rules
  rule_count: 66
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 15
  slug: gugudata-io-rules
scopes:
- name: GuGuData Scopes
  scope_count: 1
  slug: gugudata-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.32
      facet: regulatory
      mean: 18.4
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.95
  coverage:
    artifact_dirs: 27
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 79.2
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GuGuData Authentication
  slug: gugudata-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: GuGuData Domain Security
  slug: gugudata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 6
skills:
- name: review-compliance-and-supply-chain
  slug: gugudata-io-review-compliance-and-supply-chain
  url: https://artifacts.apis.io/gugudata-io/skills/gugudata-io-review-compliance-and-supply-chain.md
- name: review-document-ocr
  slug: gugudata-io-review-document-ocr
  url: https://artifacts.apis.io/gugudata-io/skills/gugudata-io-review-document-ocr.md
- name: review-financial-and-ai-reference
  slug: gugudata-io-review-financial-and-ai-reference
  url: https://artifacts.apis.io/gugudata-io/skills/gugudata-io-review-financial-and-ai-reference.md
- name: review-stock-symbol-integration
  slug: gugudata-io-review-stock-symbol-integration
  url: https://artifacts.apis.io/gugudata-io/skills/gugudata-io-review-stock-symbol-integration.md
- name: review-website-quality
  slug: gugudata-io-review-website-quality
  url: https://artifacts.apis.io/gugudata-io/skills/gugudata-io-review-website-quality.md
- name: use-gugudata-api
  slug: gugudata-io-use-gugudata-api
  url: https://artifacts.apis.io/gugudata-io/skills/gugudata-io-use-gugudata-api.md
slug: gugudata-io
tags:
- Company
- Data
- Documents
- OCR
- Web Scraping
- Financial Data
- Compliance
- MCP
- Education
website: https://gugudata.io/
---
