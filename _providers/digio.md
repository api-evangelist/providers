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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 0
  name: Digiotech Solutions Private Limited Agentic Access
  operation_count: 93
  slug: digio-agentic-access
  summary_line: 93 operations · 65 acting
api_count: 2
apis:
- description: Fetch government-issued documents (Aadhaar, PAN, driving licence and others) directly from India's DigiLocker with citizen consent for KYC.
  name: Digio DigiLocker API
  slug: digio-digilocker-api
- description: DigiShield - Anti-Money-Laundering and Counter-Financing-of-Terrorism screening and ongoing monitoring against sanctions and watchlists.
  name: Digio AML/CFT API
  slug: digio-aml-cft-api
- baseURL: https://api.digio.in
  baseurl_source: declared
  description: DigiDocs - template-based document and agreement creation with eStamp.
  name: Digio Documents API
  phrasing_intents:
  - id: createSignRequestFromTemplate
    intent: Generate and send a signed document from a template
    question: How do I generate a document from a DigiDocs template and send it out for eSign?
  phrasing_ops: 1
  slug: digio-documents-api
- baseURL: https://api.digio.in
  baseurl_source: declared
  description: DigiCollect - eNACH / NACH electronic mandates for recurring debit.
  name: Digio eMandate API
  phrasing_intents:
  - id: createMandate
    intent: Create an eNACH or NACH mandate
    question: How do I set up an eNACH mandate for a customer's recurring debit?
  - id: getMandate
    intent: Get an eNACH or NACH mandate
    question: What is the status of a mandate I created?
  - id: cancelMandate
    intent: Cancel an eNACH or NACH mandate
    question: How do I stop a customer's recurring debit by cancelling their mandate?
  phrasing_ops: 3
  slug: digio-emandate-api
- baseURL: https://api.digio.in
  baseurl_source: declared
  description: DigiKYC - identity verification via CKYC, KRA, DigiLocker, and offline Aadhaar.
  name: Digio KYC API
  phrasing_intents:
  - id: signExtractionV2_1
    intent: Extract signatures from an image
    question: How do I pull the signature out of a scanned document image?
  - id: livenessCheck_1
    intent: Do a passive liveness check on a photo
    question: Can I confirm a selfie is of a live person without them moving?
  - id: maskAadhaarFile_2
    intent: Mask an Aadhaar card image for privacy
    question: How do I get a masked image of an Aadhaar card to protect the numbers?
  - id: analyzeMultipleFileOcr_1
    intent: OCR and verify an ID card
    question: How do I extract and verify the details on both sides of an ID card?
  - id: maskAadhaarImageBase64_2
    intent: Mask an Aadhaar card from a base64 image
    question: Can I mask an Aadhaar card from a base64-encoded image?
  - id: createKycRequest
    intent: Start a KYC verification with a template
    question: How do I start a KYC verification for a customer using a template?
  - id: getKycResponse
    intent: Get the result of a completed KYC request
    question: What identity data and verification result came back for a completed KYC request?
  phrasing_ops: 7
  slug: digio-kyc-api
- baseURL: https://api.digio.in
  baseurl_source: declared
  description: The Client API from Digio — 74 operation(s) for client.
  name: Digio Client API
  phrasing_intents:
  - id: getKycResponse
    intent: Get the details of a KYC form request
    question: How do I see what information a customer submitted on a KYC form?
  - id: requestForm
    intent: Request a KYC form for a customer
    question: How do I send a KYC form to a customer?
  - id: getFormData
    intent: Get the data collected on a KYC form
    question: How do I download the data a customer filled in on a KYC form?
  - id: uploadPdfFile
    intent: Create a signature request from a PDF
    question: How do I send a PDF for signature?
  - id: cancelSignRequest
    intent: Cancel a signature request
    question: How do I cancel a signature request that hasn't been signed yet?
  - id: getDocumentAuditLogV2
    intent: Download a document's audit trail
    question: How do I see the signing history of a document?
  - id: uploadFile
    intent: Create a signature request from a multipart PDF upload
    question: How do I upload a PDF for signature using a multipart form?
  - id: getDocumentObject
    intent: Get a document's details
    question: How do I check the status of a signature request?
  phrasing_ops: 79
  slug: digio-client-api
- baseURL: https://api.digio.in
  baseurl_source: declared
  description: The Form API from Digio — 1 operation(s) for form.
  name: Digio Form API
  phrasing_intents:
  - id: getFilteredFilledFormResponseData
    intent: Get responses for a form
    question: Can I pull the filled-in responses for a form?
  phrasing_ops: 1
  slug: digio-form-api
- baseURL: https://api.digio.in
  baseurl_source: declared
  description: The Sign API from Digio — 2 operation(s) for sign.
  name: Digio Sign API
  phrasing_intents:
  - id: verifySignedPdf
    intent: Verify a signed PDF (v1)
    question: How do I check that a signed PDF was actually signed?
  - id: verifySignedPdfV2
    intent: Verify a signed PDF (v2)
    question: How do I verify a signed PDF with the v2 endpoint?
  phrasing_ops: 2
  slug: digio-sign-api
- baseURL: https://api.digio.in
  baseurl_source: declared
  description: The User API from Digio — 1 operation(s) for user.
  name: Digio User API
  phrasing_intents:
  - id: generateGatewayToken
    intent: Regenerate a user access token
    question: How do I get a new access token for a user?
  phrasing_ops: 1
  slug: digio-user-api
- baseURL: https://api.digio.in
  baseurl_source: declared
  description: DigiSign - Aadhaar and OTP based legally-valid electronic signatures.
  name: Digiotech Solutions Private Limited e Sign API
  phrasing_intents:
  - id: uploadDocumentForSign
    intent: Upload a PDF and send it out for signature
    question: How do I send a PDF out for signature with eSign?
  - id: uploadPdfForSign
    intent: Create a signature request from a base64 PDF
    question: Can I create an eSign request from a base64-encoded PDF without a multipart upload?
  - id: getDocument
    intent: Check the status of an eSign request
    question: Has the person I sent a signature request to signed it yet?
  - id: downloadSignedDocument
    intent: Download a signed document
    question: Where do I download the completed, signed PDF of an eSign request?
  phrasing_ops: 4
  slug: digio-e-sign-api
artifact_total: 52
asyncapis:
- description: ''
  name: Digio Webhooks
  slug: digio-webhooks
collections:
- collection_type: postman
  name: Digio Documents API
  slug: postman-digio-documents-api
- collection_type: postman
  name: Digio Documents eMandate API
  slug: postman-digio-emandate-api
- collection_type: postman
  name: Digio Documents eSign API
  slug: postman-digio-esign-api
- collection_type: postman
  name: Digio Documents KYC API
  slug: postman-digio-kyc-api
- collection_type: open
  name: Digio Documents API
  slug: open-digio-documents-api
- collection_type: open
  name: Digio Documents eMandate API
  slug: open-digio-emandate-api
- collection_type: open
  name: Digio Documents eSign API
  slug: open-digio-esign-api
- collection_type: open
  name: Digio Documents KYC API
  slug: open-digio-kyc-api
common:
- group: design
  href: https://artifacts.apis.io/digio/rules/digio-rules.yml
  title: ''
  type: Spectral
  url: rules/digio-rules.yml
- group: design
  href: https://artifacts.apis.io/digio/json-ld/digio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/digio-context.jsonld
- group: design
  href: https://artifacts.apis.io/digio/vocabulary/digio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/digio-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/digio/security/digio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/digio-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/digio/lifecycle/digio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/digio-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/digio/hosts/digio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digio-hosts.yml
- group: build
  href: https://artifacts.apis.io/digio/integrations/digio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/digio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/digio/vendors/digio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digio-vendors.yml
- group: other
  href: https://artifacts.apis.io/digio/capabilities/digio-capability-edges.yml
  title: Digio Business Capability Map
  type: CapabilityMap
  url: capabilities/digio-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/digio/overview
- group: agent
  href: https://artifacts.apis.io/digio/agentic-access/digio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/digio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/digio/security/digio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/digio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/digio/security/digio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/digio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/digio/security/digio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/digio/authentication/digio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digio-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/digio-tech
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/digio.in
- group: company
  title: ''
  type: Website
  url: https://www.digio.in/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.digio.in/
- group: commercial
  href: https://artifacts.apis.io/digio/plans/digio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/digio/rate-limits/digio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/digio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/digio/finops/digio-finops.yml
  title: ''
  type: FinOps
  url: finops/digio-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.digio.in/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.digio.in/
- group: operate
  title: ''
  type: Support
  url: https://www.digio.in/contact-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.digio.in/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.digio.in/get-started/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digio.in/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digio.in/privacy-policy/
- group: build
  href: https://artifacts.apis.io/digio/collections/digio.postman_collection.json
  title: ''
  type: Postman
  url: collections/digio.postman_collection.json
- group: agent
  href: https://artifacts.apis.io/digio/llms/digio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digio-llms.txt
- group: build
  href: https://artifacts.apis.io/digio/packages/digio-packages.yml
  title: ''
  type: Packages
  url: packages/digio-packages.yml
- group: build
  href: https://artifacts.apis.io/digio/packages/digio-packages.yml
  title: ''
  type: SDKs
  url: packages/digio-packages.yml
- group: agent
  href: https://artifacts.apis.io/digio/mcp/digio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/digio-mcp.yml
- group: other
  href: https://artifacts.apis.io/digio/overlays/digio-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/digio-overlay.yaml
- group: design
  href: https://artifacts.apis.io/digio/conformance/digio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/digio/security/digio-trust-center.yml
  title: ''
  type: Compliance
  url: security/digio-trust-center.yml
- group: design
  href: https://artifacts.apis.io/digio/errors/digio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/digio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/digio/lifecycle/digio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/digio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/digio/conventions/digio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digio-conventions.yml
- group: design
  href: https://artifacts.apis.io/digio/data-model/digio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/digio-data-model.yml
- group: design
  href: https://artifacts.apis.io/digio/asyncapi/digio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/digio-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/digio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/digio/sandbox/digio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/digio-sandbox.yml
- group: other
  href: https://artifacts.apis.io/digio/compliance/digio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/digio-compliance.yml
created: '2026-07-17'
description: Digiotech Solutions Private Limited is an Indian trust‑technology company offering digital KYC, document automation, electronic signing, recurring payment mandates, consent management, screening and account aggregator solutions for banks, lenders, insurers and capital‑markets firms. Its APIs enable secure onboarding, eSign, eNACH, DigiLocker integration and AML/CFT screening, providing a comprehensive operating system of trust for businesses.
finops:
- has_sources: true
  method: generated
  name: Digiotech Solutions Private Limited Finops
  primary_unit: ''
  service_category: Identity and Digital Trust
  slug: digio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/digio.png
json_schemas:
- name: CreateMandateRequest
  property_count: 8
  slug: digio-create-mandate-request
- name: CreateUpiMandateRequest_Client
  property_count: 37
  slug: digio-create-upi-mandate-request-client
- name: ExternalDocDetails
  property_count: 23
  slug: digio-external-doc-details
- name: FetchIdCardResponse
  property_count: 61
  slug: digio-fetch-id-card-response
- name: FormDataMultiPart
  property_count: 10
  slug: digio-form-data-multi-part
- name: FormHttpRequest
  property_count: 26
  slug: digio-form-http-request
- name: FormResponseFilter
  property_count: 9
  slug: digio-form-response-filter
- name: GenerateDocFromTemplateAndGetSignRequest
  property_count: 36
  slug: digio-generate-doc-from-template-and-get-sign-request
- name: GenerateSignRequestFromMultiTemplateRequest
  property_count: 29
  slug: digio-generate-sign-request-from-multi-template-request
- name: GenericSuccessResponse
  property_count: 1
  slug: digio-generic-success-response
- name: KycRequest
  property_count: 5
  slug: digio-kyc-request
- name: KycResponse
  property_count: 5
  slug: digio-kyc-response
- name: Mandate
  property_count: 6
  slug: digio-mandate
- name: OrgGatewayTokenGenerationRequest
  property_count: 2
  slug: digio-org-gateway-token-generation-request
- name: SignDocument
  property_count: 7
  slug: digio-sign-document
- name: TemplateSignRequest
  property_count: 3
  slug: digio-template-sign-request
- name: TokenResponse
  property_count: 4
  slug: digio-token-response
- name: UploadDocumentRequest
  property_count: 7
  slug: digio-upload-document-request
- name: UploadPdfRequest
  property_count: 7
  slug: digio-upload-pdf-request
jsonld:
- class_count: 120
  name: Digio Context
  property_count: 825
  slug: digio-context
layout: provider
modified: '2026-06-20'
name: Digiotech Solutions Private Limited
nav: Providers
network: true
overview: 'Digiotech Solutions Private Limited publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Digio Documents API, Digio eMandate API, Digio KYC API, and 7 more. Tagged areas include E-Signature, KYC, eNACH, E Mandate, and Digital Signature.


  The Digiotech Solutions Private Limited catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Digiotech Solutions Private Limited''s developer surface includes authentication, documentation, engineering blog, support, pricing, signup flow, sandbox, and 38 more developer resources.'
plans:
- name: Digiotech Solutions Private Limited Plans Pricing
  plan_count: 1
  slug: digio-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Digiotech Solutions Private Limited Rate Limits
  slug: digio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Digiotech Solutions Private Limited API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 8
    warn: 11
  slug: digio-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.55
  coverage:
    artifact_dirs: 42
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 47.1
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 37.5
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/digio/digio-2026-07-25T212007.png
security:
- kind: authentication
  name: Digiotech Solutions Private Limited Authentication
  slug: digio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Digiotech Solutions Private Limited Domain Security
  slug: digio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Digiotech Solutions Private Limited Vulnerability Disclosure
  slug: digio-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Digiotech Solutions Private Limited Trust Center
  slug: digio-trust-center
  summary_line: ISO 27001, SOC 2
skill_count: 4
skills:
- name: Register an eNACH / UPI Autopay recurring-debit mandate
  slug: digio-create-emandate
  url: https://artifacts.apis.io/digio/skills/digio-create-emandate.md
- name: collect-a-legally-valid-esignature-on-a-document
  slug: digio-esign-document
  url: https://artifacts.apis.io/digio/skills/digio-esign-document.md
- name: run-a-digikyc-identity-verification-workflow
  slug: digio-run-kyc
  url: https://artifacts.apis.io/digio/skills/digio-run-kyc.md
- name: generate-a-document-from-a-template-and-collect-esign
  slug: digio-template-sign
  url: https://artifacts.apis.io/digio/skills/digio-template-sign.md
slug: digio
tags:
- E-Signature
- KYC
- eNACH
- E Mandate
- Digital Signature
- India
- Fintech
- Identity Verification
website: https://www.digio.in/
---
