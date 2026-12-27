---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: invoicexml-com Agentic Access
  operation_count: 61
  slug: invoicexml-com-agentic-access
  summary_line: 61 operations · 58 acting
api_count: 1
apis:
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  description: The Convert API from invoicexml-com — 16 operation(s) for convert.
  name: invoicexml-com Convert API
  phrasing_intents:
  - id: postV1ConvertCiiToUbl
    intent: Convert CII to UBL
    question: How do I turn a CII invoice into UBL?
  - id: postV1ConvertUblToCii
    intent: Convert UBL to Cross-Industry Invoice
    question: How do I turn a UBL invoice into a Cross-Industry Invoice?
  - id: postV1ConvertXrechnungToUbl
    intent: Convert xRechnung to UBL
    question: How do I convert a German xRechnung into UBL?
  - id: postV1ConvertXrechnungToCii
    intent: Convert xRechnung to CII
    question: How do I convert a German xRechnung into CII?
  - id: postV1ConvertUblToXrechnung
    intent: Convert UBL to xRechnung
    question: Can I convert a UBL invoice into the German xRechnung format?
  - id: postV1ConvertCiiToXrechnung
    intent: Convert CII to xRechnung
    question: How do I convert a Cross-Industry Invoice to an xRechnung file?
  - id: postV1ConvertFacturxToUbl
    intent: Convert Factur-X to UBL
    question: How do I convert a Factur-X invoice into UBL?
  - id: postV1ConvertFacturxToCii
    intent: Convert Factur-X to CII
    question: How do I convert a Factur-X invoice into CII?
  phrasing_ops: 16
  slug: invoicexml-com-convert-api
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  description: The Create API from invoicexml-com — 12 operation(s) for create.
  name: invoicexml-com Create API
  phrasing_intents:
  - id: postV1CreateUbl
    intent: Create a UBL e-invoice
    question: How do I create a UBL e-invoice from structured JSON?
  - id: postV1CreateCii
    intent: Create a CII e-invoice
    question: How do I create a CII e-invoice from structured JSON?
  - id: postV1CreateXrechnung
    intent: Create an XRechnung invoice
    question: How do I create an XRechnung invoice from structured JSON?
  - id: postV1CreateCio
    intent: Create a Cross-Industry Order XML
    question: How do I create a Cross-Industry Order XML from a purchase order?
  - id: postV1CreateOrderX
    intent: Create a hybrid Order-X PDF
    question: How do I create a hybrid Order-X PDF from a purchase order?
  - id: postV1CreateFacturx
    intent: Create a Factur-X hybrid PDF
    question: How do I create a Factur-X hybrid PDF/A-3 from structured JSON?
  - id: postV1CreateZugferd
    intent: Create a ZUGFeRD hybrid PDF
    question: How do I create a ZUGFeRD 2.x hybrid PDF/A-3 from structured JSON?
  - id: postV1CreateZugferdEmail
    intent: Create and email a ZUGFeRD hybrid PDF
    question: How do I create a ZUGFeRD invoice and email it to a recipient?
  phrasing_ops: 12
  slug: invoicexml-com-create-api
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  description: The Embed API from invoicexml-com — 5 operation(s) for embed.
  name: invoicexml-com Embed API
  phrasing_intents:
  - id: postV1EmbedFacturx
    intent: Embed a CII XML into a PDF as Factur-X
    question: How do I turn a CII XML and a PDF into a Factur-X compliant PDF/A-3?
  - id: postV1EmbedZugferd
    intent: Embed a CII XML into a PDF as ZUGFeRD
    question: How do I embed a CII XML into a PDF so it's ZUGFeRD 2.x compliant?
  - id: postV1EmbedXml
    intent: Embed a CII XML into a PDF (legacy)
    question: Is there still a legacy endpoint that embeds a CII XML into a PDF without a standard format?
  - id: postV1EmbedFacturxEmail
    intent: Embed a CII XML into a PDF and email it as Factur-X
    question: Can I embed a CII XML into a PDF and email the Factur-X result to a customer?
  - id: postV1EmbedZugferdEmail
    intent: Email a ZUGFeRD invoice as PDF
    question: How do I email a ZUGFeRD invoice as a PDF with my own subject and message?
  phrasing_ops: 5
  slug: invoicexml-com-embed-api
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  description: The Extract API from invoicexml-com — 3 operation(s) for extract.
  name: invoicexml-com Extract API
  phrasing_intents:
  - id: postV1ExtractXml
    intent: Extract XML from an invoice file
    question: How do I pull the XML of an invoice out of a scanned file?
  - id: postV1ExtractJson
    intent: Extract JSON from an invoice file
    question: Can I get an invoice's data as JSON instead of XML?
  - id: postV1ExtractAttachments
    intent: Extract attachments from an invoice file
    question: How do I pull the attachments attached to an invoice?
  phrasing_ops: 3
  slug: invoicexml-com-extract-api
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Home API from invoicexml-com — 1 operation(s) for home.
  name: invoicexml-com Home API
  phrasing_intents:
  - id: getRoot
    intent: Get the root document
    question: What does the root document of the InvoiceXML API return?
  phrasing_ops: 1
  slug: invoicexml-com-home-api
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  description: The InvoiceXml.Api API from invoicexml-com — 1 operation(s) for invoicexml.api.
  name: invoicexml-com Invoice Xml.Api API
  phrasing_intents:
  - id: getRobotsTxt
    intent: Get the site's robots.txt
    question: Which URLs does the invoicing service allow crawlers to access?
  phrasing_ops: 1
  slug: invoicexml-com-invoicexml-api-api
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  description: The Me API from invoicexml-com — 1 operation(s) for me.
  name: invoicexml-com Me API
  phrasing_intents:
  - id: getV1Me
    intent: Get my own user details
    question: How do I check which user account I am signed in as?
  phrasing_ops: 1
  slug: invoicexml-com-me-api
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  description: The Parse API from invoicexml-com — 1 operation(s) for parse.
  name: invoicexml-com Parse API
  phrasing_intents:
  - id: postV1ParseJson
    intent: Extract text and data from a scanned invoice PDF
    question: How do I turn a photographed invoice into machine-readable text?
  phrasing_ops: 1
  slug: invoicexml-com-parse-api
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  description: The Render API from invoicexml-com — 4 operation(s) for render.
  name: invoicexml-com Render API
  phrasing_intents:
  - id: postV1RenderXmlToPdf
    intent: Render an invoice XML as a PDF
    question: How do I turn an invoice XML file into a PDF preview?
  - id: postV1RenderXrechnungToPdf
    intent: Render an xRechnung XML as a PDF
    question: Can I render a German xRechnung XML as a PDF?
  - id: postV1RenderCiiToPdf
    intent: Render a Cross-Industry Invoice as a PDF
    question: How do I preview a Cross-Industry Invoice XML as a PDF?
  - id: postV1RenderUblToPdf
    intent: Render an invoice XML as a PDF preview
    question: Can I turn an invoice XML into a printable PDF preview?
  phrasing_ops: 4
  slug: invoicexml-com-render-api
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  description: The Transform API from invoicexml-com — 5 operation(s) for transform.
  name: invoicexml-com Transform API
  phrasing_intents:
  - id: postV1TransformToUbl
    intent: Convert an invoice to UBL
    question: How do I turn an invoice file into UBL XML?
  - id: postV1TransformToCii
    intent: Convert an invoice to CII
    question: Can I convert an invoice to CII format?
  - id: postV1TransformToXrechnung
    intent: Convert an invoice to xRechnung
    question: How do I convert an invoice to xRechnung?
  - id: postV1TransformToZugferd
    intent: Read a PDF invoice and return ZUGFeRD
    question: Can I read a scanned PDF invoice and return a ZUGFeRD PDF/A-3?
  - id: postV1TransformToFacturx
    intent: Read a PDF invoice and return Factur-X
    question: Can I read a PDF invoice and return Factur-X?
  phrasing_ops: 5
  slug: invoicexml-com-transform-api
- baseURL: https://api.invoicexml.com
  baseurl_source: declared
  description: The Validate API from invoicexml-com — 12 operation(s) for validate.
  name: invoicexml-com Validate API
  phrasing_intents:
  - id: postV1ValidateUbl
    intent: Validate an UBL invoice
    question: Is this UBL invoice valid against the EN 16931 rules?
  - id: postV1ValidateCii
    intent: Validate a Cross-Industry Invoice
    question: Can I validate a Cross-Industry Invoice against the EN 16931 standard?
  - id: postV1ValidateXrechnung
    intent: Validate a xRechnung invoice
    question: Is this xRechnung invoice valid?
  - id: postV1ValidateOrderX
    intent: Validate an Order-X file
    question: Can I validate an Order-X file?
  - id: postV1ValidateFacturx
    intent: Validate a Factur-X invoice
    question: Is this Factur-X invoice valid?
  - id: postV1ValidateZugferd
    intent: Validate a ZUGFeRD e-invoice
    question: How do I check if a ZUGFeRD invoice is valid?
  - id: postV1ValidateUblReport
    intent: Validate UBL and return a PDF report
    question: Can I get a printable PDF report for a UBL validation?
  - id: postV1ValidateCiiReport
    intent: Validate CII and return a PDF report
    question: Can I get a printable PDF report for a CII validation?
  phrasing_ops: 12
  slug: invoicexml-com-validate-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/invoicexml-com/capabilities/invoicexml-com-capability-edges.yml
  title: invoicexml-com Business Capability Map
  type: CapabilityMap
  url: capabilities/invoicexml-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/invoicexml-com/agentic-access/invoicexml-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invoicexml-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/invoicexml-com/plans/invoicexml-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invoicexml-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invoicexml-com/rules/invoicexml-com-rules.yml
  title: ''
  type: Spectral
  url: rules/invoicexml-com-rules.yml
- group: design
  href: https://artifacts.apis.io/invoicexml-com/json-ld/invoicexml-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invoicexml-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/invoicexml-com/vocabulary/invoicexml-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invoicexml-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/invoicexml-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/invoicexml-com/data-model/invoicexml-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invoicexml-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.invoicexml.com/trust
- group: design
  href: https://artifacts.apis.io/invoicexml-com/errors/invoicexml-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invoicexml-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invoicexml-com/conformance/invoicexml-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invoicexml-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invoicexml-com/llms/invoicexml-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invoicexml-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/invoicexml-com/well-known/invoicexml-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invoicexml-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/invoicexml-com/hosts/invoicexml-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invoicexml-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/invoicexml-com/vendors/invoicexml-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invoicexml-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/invoicexml-com/packages/invoicexml-com-packages.yml
  title: ''
  type: SDKs
  url: packages/invoicexml-com-packages.yml
- group: build
  href: https://artifacts.apis.io/invoicexml-com/packages/invoicexml-com-packages.yml
  title: ''
  type: Packages
  url: packages/invoicexml-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.invoicexml.com/account/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.invoicexml.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.invoicexml.com</code
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InvoiceXML
- group: auth
  href: https://artifacts.apis.io/invoicexml-com/security/invoicexml-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/invoicexml-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/invoicexml-com/security/invoicexml-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoicexml-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/invoicexml-com/security/invoicexml-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/invoicexml-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/invoicexml-com/security/invoicexml-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoicexml-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.invoicexml.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.invoicexml.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.invoicexml.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.invoicexml.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.invoicexml.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.invoicexml.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.invoicexml.com/privacy
- group: commercial
  href: https://artifacts.apis.io/invoicexml-com/terms/invoicexml-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/invoicexml-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/invoicexml-com/privacy/invoicexml-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/invoicexml-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/invoicexml-com/compliance/invoicexml-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/invoicexml-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/invoicexml-com/eligibility/invoicexml-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/invoicexml-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/invoicexml-com/ai-preferences/invoicexml-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/invoicexml-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/invoicexml-com/data-license/invoicexml-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/invoicexml-com-data-license.yml
created: '2026-10-30'
description: InvoiceXML provides a RESTful e‑invoicing service that creates, validates, converts, renders, extracts and validates invoices in multiple European standards (Peppol BIS, XRechnung, Factur‑X, ZUGFeRD, UBL, CII). The platform offers a public OpenAPI 3.1 specification, free online conversion tools, a 30‑day free trial with no credit‑card required, and detailed documentation covering API reference, pricing, and compliance. It targets businesses needing automated invoice processing and compliance with EN 16931. The service is hosted at api.invoicexml.com and documented at www.invoicexml.com.
finops:
- has_sources: true
  method: derived
  name: invoicexml-com Finops
  primary_unit: ''
  service_category: ''
  slug: invoicexml-com-finops
  template: true
image: https://www.invoicexml.com/img/logo.svg
json_schemas:
- name: CreateInvoiceEmailRequest
  property_count: 3
  slug: invoicexml-com-create-invoice-email-request
- name: CreateInvoiceRequest
  property_count: 2
  slug: invoicexml-com-create-invoice-request
- name: CreateOrderRequest
  property_count: 2
  slug: invoicexml-com-create-order-request
- name: EmailSendResponse
  property_count: 2
  slug: invoicexml-com-email-send-response
- name: InvoiceJsonResponse
  property_count: 3
  slug: invoicexml-com-invoice-json-response
- name: MeResponse
  property_count: 6
  slug: invoicexml-com-me-response
- name: ValidationResponse
  property_count: 6
  slug: invoicexml-com-validation-response
jsonld:
- class_count: 58
  name: Invoicexml Com Context
  property_count: 184
  slug: invoicexml-com-context
layout: provider
modified: '2026-10-30'
name: invoicexml-com
nav: Providers
network: true
overview: 'invoicexml-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Convert API, Create API, Embed API, and 8 more. Tagged areas include Company, E-Invoicing, Finance, Compliance, and European Standards.


  The invoicexml-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  invoicexml-com''s developer surface includes changelog, documentation, API reference, pricing, engineering blog, and 33 more developer resources.'
plans:
- name: invoicexml-com Plans Pricing
  plan_count: 4
  slug: invoicexml-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: invoicexml-com Rate Limits
  slug: invoicexml-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: invoicexml-com API Rules
  rule_count: 13
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 5
  slug: invoicexml-com-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.08
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 64.5
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/invoicexml-com/invoicexml-com-2026-11-03T134008.png
security:
- kind: authentication
  name: invoicexml-com Authentication
  slug: invoicexml-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: invoicexml-com Domain Security
  slug: invoicexml-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: invoicexml-com Trust Center
  slug: invoicexml-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: invoicexml-com
tags:
- Company
- E-Invoicing
- Finance
- Compliance
- European Standards
website: https://www.invoicexml.com/
---
