---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Skribble Agentic Access
  operation_count: 54
  slug: skribble-agentic-access
  summary_line: 54 operations · 22 acting
api_count: 3
apis:
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for authentication, authorization, and user access management.
  name: Skribble Access API
  phrasing_intents:
  - id: accessLogin
    intent: Get an access token for the API
    question: How do I get an access token to call the Skribble API?
  phrasing_ops: 1
  slug: skribble-access-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints providing extra metadata or supplementary details for documents.
  name: Skribble Additional Information API
  phrasing_intents:
  - id: getInfosValidation
    intent: Get the validation of a document
    question: What does the validation of a signed document say about its status?
  - id: getInfosSigners
    intent: Get the signers of a document
    question: Who signed a document and when?
  - id: getInfosFormat
    intent: Get the format of a document
    question: What format was a document submitted in?
  phrasing_ops: 3
  slug: skribble-additional-information-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for managing account credits, billing information, and payment operations.
  name: Skribble Billing and Credits API
  phrasing_intents:
  - id: getBillingCreditsInfos
    intent: List credit usage by endpoint
    question: Which endpoints consume the most billing credits?
  - id: getBillingCreditsUsage
    intent: Show current credit usage
    question: How many credits have I used so far this billing period?
  - id: getBillingCreditsInvoiced
    intent: Get invoiced credit details
    question: How many credits did I get invoiced for last billing period?
  phrasing_ops: 3
  slug: skribble-billing-and-credits-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for uploading and managing documents.
  name: Skribble Document API
  phrasing_intents:
  - id: uploadDocument
    intent: Upload a document
    question: How do I upload a PDF so I can sign it?
  - id: getDocuments
    intent: List accessible documents
    question: Which documents can I access across my account?
  - id: getDocumentMetadata
    intent: Get a document's metadata
    question: What title and status does a document have?
  - id: deleteDocument
    intent: Delete a document
    question: How do I delete a document I no longer need?
  - id: getDocumentContent
    intent: Download a document's content
    question: Can I download the signed PDF of a document?
  - id: getDocumentPreview
    intent: Get a page preview of a document
    question: Can I see a thumbnail of a page in an uploaded PDF?
  phrasing_ops: 6
  slug: skribble-document-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for retrieving, checking status, and downloading identification evidence collected during identification.
  name: Skribble Identification API
  phrasing_intents:
  - id: getIdentificationEvidenceStatus
    intent: Check a signer's ID evidence status
    question: Has the signer's ID evidence been submitted yet?
  - id: getIdentificationEvidenceJSON
    intent: Get a signer's ID evidence as JSON
    question: Can I download the full JSON record of a signer's ID evidence?
  - id: getIdentificationEvidenceFiles
    intent: Download a signer's ID evidence files as ZIP
    question: Can I download all the ID documents a signer submitted as a ZIP?
  - id: getIdentificationEvidenceJWT
    intent: Get the JWT for a signer's ID evidence
    question: Can I verify a signer's ID evidence cryptographically with a JWT?
  phrasing_ops: 4
  slug: skribble-identification-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for monitoring system health.
  name: Skribble Monitoring API
  phrasing_intents:
  - id: getSystemHealth
    intent: Check Skribble API system health
    question: Is the Skribble API up and responding right now?
  phrasing_ops: 1
  slug: skribble-monitoring-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for signature activity reporting.
  name: Skribble Report API
  phrasing_intents:
  - id: getActivitiesSignaturesByBusiness
    intent: Get signature activities for a business
    question: Which documents were signed by my business members in a date range?
  phrasing_ops: 1
  slug: skribble-report-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for generating, retrieving, and managing reports related to document processing.
  name: Skribble Reports API
  phrasing_intents:
  - id: getSkribbleReport
    intent: Download a Skribble validation report PDF
    question: How do I get the signed Skribble validation report as a PDF?
  - id: getReportsETSI
    intent: Download the ETSI XML validation report
    question: Where is the ETSI TS 119 102-2 XML validation report?
  phrasing_ops: 2
  slug: skribble-reports-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for applying electronic seals to documents.
  name: Skribble Seal API
  phrasing_intents:
  - id: sealDocument
    intent: Seal a document with a legal entity signature
    question: How do I affix an electronic seal to a document in one call?
  phrasing_ops: 1
  slug: skribble-seal-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for the Send-To signing flow.
  name: Skribble Send To API
  phrasing_intents:
  - id: createSendTo
    intent: Start a signing request for a PDF
    question: How do I send a PDF out for signature with a title?
  - id: trackSendTo
    intent: Track a signing request
    question: Has the recipient claimed my Send-To request?
  - id: downloadSendTo
    intent: Download a signed or open signing request
    question: Can I download the PDF that was sent for signature?
  - id: deleteSendTo
    intent: Delete a signing request
    question: How do I cancel a signing request before it is claimed?
  phrasing_ops: 4
  slug: skribble-sendto-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for creating and managing signature requests.
  name: Skribble Signature API
  phrasing_intents:
  - id: createSignatureRequest
    intent: Create a signature request
    question: How do I send a document out for signature with Skribble?
  - id: initiateSignatureRequest
    intent: Invite signers and start signing
    question: How do I send out the signing invitations for a signature request?
  - id: getSignatureRequestDetails
    intent: Get a signature request
    question: What is the status of a signature request?
  - id: deleteSignatureRequest
    intent: Delete a signature request
    question: Can I delete a signature request that is still open?
  - id: withdrawSignatureRequest
    intent: Withdraw a signature request
    question: How do I withdraw a signature request because the signing is no longer needed?
  - id: addDocumentInSignatureRequest
    intent: Add a document to a draft signature request
    question: How do I attach an extra document to a signature request that is still a draft?
  - id: deleteDocumentInSignatureRequest
    intent: Remove a document from a signature request
    question: How do I remove a document from a signature request?
  phrasing_ops: 7
  slug: skribble-signature-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for managing attachments on a signature request.
  name: Skribble Signature Attachment API
  phrasing_intents:
  - id: createSignatureAttachment
    intent: Attach a document to a signature request
    question: How do I add a Terms & Conditions document to a signature request?
  - id: getSignatureAttachmentContent
    intent: Download a signature request attachment
    question: Can I download the document I attached to a signature request?
  - id: deleteSignatureAttachment
    intent: Remove an attachment from a signature request
    question: How do I delete an attachment I uploaded to a signature request?
  phrasing_ops: 3
  slug: skribble-signature-attachment-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for handling signature requests and callbacks.
  name: Skribble Signature Handling API
  phrasing_intents:
  - id: getSignatureRequest
    intent: List signature requests
    question: Which signature requests have I sent out?
  - id: updateSignatureRequest
    intent: Update a signature request
    question: Can I change the message or signers on a signature request after it's sent?
  - id: bulkGetSignatureRequests
    intent: Fetch multiple signature requests in one call
    question: Can I fetch several signature requests by ID in a single call?
  - id: getSignatureRequestDetails
    intent: Get one signature request
    question: What are the details of a specific signature request?
  - id: remindSignatureRequest
    intent: Remind open signers of a signature request
    question: Can I send a manual reminder to people who haven't signed a document yet?
  - id: deleteSignatureRequestExpiresAt
    intent: Clear a draft signature request's expiry
    question: Can I remove the expiry date from a signature request still in draft?
  - id: getSignatureReport
    intent: Download a signature request's report
    question: Where do I get a legally valid report of a signature request?
  - id: getSignatureRequestCallbacks_v3
    intent: Check callback execution for a signature request
    question: Has the callback fired for a signature request I created?
  phrasing_ops: 8
  slug: skribble-signature-handling-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for managing observers on a signature request.
  name: Skribble Signature Observer API
  phrasing_intents:
  - id: addSignatureObserver
    intent: Add an observer to a signature request
    question: Can I add someone to a signature request who doesn't sign but gets email updates?
  - id: listSignatureObservers
    intent: List observers on a signature request
    question: Who is watching a signature request without signing it?
  - id: getSignatureObserver
    intent: Get one observer on a signature request
    question: What are the details of a single observer on a signature request?
  - id: deleteSignatureObserver
    intent: Remove an observer from a signature request
    question: Can I stop an observer from watching a signature request?
  phrasing_ops: 4
  slug: skribble-signature-observer-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for managing signers on a signature request.
  name: Skribble Signature Signer API
  phrasing_intents:
  - id: addSignatureSigner
    intent: Invite an individual signer to a signature request
    question: How do I invite a person to sign a document without a Skribble account?
  - id: removeSignatureSigner
    intent: Remove a signer from a signature request
    question: How do I take a signer off a signature request?
  phrasing_ops: 2
  slug: skribble-signature-signer-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints for user information and signature quality queries.
  name: Skribble User API
  phrasing_intents:
  - id: getUserSignatureQualities
    intent: Get a user's effective signature quality
    question: Which signature quality will a user actually sign with?
  phrasing_ops: 1
  slug: skribble-user-api
- baseURL: https://api.skribble.com/v2
  baseurl_source: declared
  description: Endpoints to validate documents, data formats, and signatures.
  name: Skribble Validation API
  phrasing_intents:
  - id: postValidateDocument
    intent: Validate signatures in a signed PDF or XML
    question: How do I check that a signed PDF has valid signatures?
  - id: postValidateSignature
    intent: Validate a signature without the signed content
    question: Can I verify a CMS or CAdES signature without the original signed file?
  - id: deleteValidation
    intent: Delete a signature validation
    question: How do I clean up a signature validation I no longer need?
  phrasing_ops: 3
  slug: skribble-validation-api
artifact_total: 59
common:
- group: other
  href: https://artifacts.apis.io/skribble/capabilities/skribble-capability-edges.yml
  title: Skribble Business Capability Map
  type: CapabilityMap
  url: capabilities/skribble-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/skribble/agentic-access/skribble-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skribble-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skribble/rate-limits/skribble-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skribble-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skribble/plans/skribble-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skribble-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skribble/rules/skribble-rules.yml
  title: ''
  type: Spectral
  url: rules/skribble-rules.yml
- group: design
  href: https://artifacts.apis.io/skribble/json-ld/skribble-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skribble-context.jsonld
- group: design
  href: https://artifacts.apis.io/skribble/vocabulary/skribble-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skribble-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skribble/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skribble/data-model/skribble-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skribble-data-model.yml
- group: design
  href: https://artifacts.apis.io/skribble/conventions/skribble-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skribble-conventions.yml
- group: start
  href: https://artifacts.apis.io/skribble/sandbox/skribble-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/skribble-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/skribble/lifecycle/skribble-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/skribble-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skribble/lifecycle/skribble-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skribble-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skribble/errors/skribble-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skribble-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skribble/conformance/skribble-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skribble-conformance.yml
- group: other
  href: https://artifacts.apis.io/skribble/overlays/skribble-sign-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skribble-sign-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skribble/llms/skribble-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skribble-llms.txt
- group: auth
  href: https://artifacts.apis.io/skribble/well-known/skribble-skribble-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skribble-skribble-security.txt
- group: auth
  href: https://artifacts.apis.io/skribble/well-known/skribble-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skribble-security.txt
- group: agent
  href: https://artifacts.apis.io/skribble/well-known/skribble-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skribble-well-known.yml
- group: other
  href: https://artifacts.apis.io/skribble/hosts/skribble-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skribble-hosts.yml
- group: build
  href: https://artifacts.apis.io/skribble/integrations/skribble-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skribble-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skribble/vendors/skribble-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skribble-vendors.yml
- group: build
  href: https://artifacts.apis.io/skribble/packages/skribble-packages.yml
  title: ''
  type: SDKs
  url: packages/skribble-packages.yml
- group: build
  href: https://artifacts.apis.io/skribble/packages/skribble-packages.yml
  title: ''
  type: Packages
  url: packages/skribble-packages.yml
- group: auth
  href: https://artifacts.apis.io/skribble/authentication/skribble-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skribble-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.skribble.com/en-eu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.docs.skribble.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.docs.skribble.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://api.docs.skribble.com/api/sign-v2
- group: start
  title: ''
  type: GettingStarted
  url: https://api.docs.skribble.com/sign-api-quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skribble.com/business-admin/
- group: operate
  title: ''
  type: Support
  url: https://help.skribble.com/de
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skribble.com/
- group: company
  title: ''
  type: Blog
  url: https://www.skribble.com/en-eu/blog/category/all/page/1/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skribble.com/en-eu/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://my.skribble.com/business/signup/?lang=en
- group: start
  title: ''
  type: Login
  url: https://my.skribble.com/login/
- group: build
  title: ''
  type: Integrations
  url: https://www.skribble.com/en-eu/integrations/
- group: auth
  title: ''
  type: Security
  url: https://www.skribble.com/en-eu/security/
- group: other
  title: ''
  type: Leadership
  url: https://www.skribble.com/en-eu/team/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skribble.com/en-eu/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skribble.com/en-eu/privacy/
- group: auth
  href: https://artifacts.apis.io/skribble/security/skribble-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skribble-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skribble/security/skribble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skribble-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/skribble/terms/skribble-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skribble-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skribble/privacy/skribble-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skribble-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skribble/eligibility/skribble-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skribble-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/skribble/ai-preferences/skribble-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/skribble-ai-preferences.yml
created: '2026-10-18'
description: Skribble (Skribble AG) is a Swiss electronic signature provider offering simple (SES/EES), advanced (AES/FES) and qualified (QES) electronic signatures that are legally valid under Swiss ZertES and EU eIDAS law, hosted in Switzerland and GDPR-compliant. Beyond its web app, Skribble publishes a developer portal at api.docs.skribble.com documenting the Sign API v2 (stable), Sign API v3 (preview, with draft workflows and multi-document requests) and the Validation API v1 for verifying signed PDFs and certificates.
finops:
- has_sources: true
  method: derived
  name: Skribble Finops
  primary_unit: seat
  service_category: ''
  slug: skribble-finops
  template: false
image: https://images.prismic.io/covebe/aUkWynNYClf9okDs_ThumbnailHomeEN.webp?auto=format,compress&rect=0,0,2400,1260&w=1200&h=630
json_schemas:
- name: Activities Signatures by Business Response
  property_count: 5
  slug: skribble-activities-signatures-response
- name: BillingCreditInfos
  property_count: 2
  slug: skribble-billing-credit-infos
- name: BillingCreditUsage
  property_count: 4
  slug: skribble-billing-credit-usage
- name: Create Seal Request
  property_count: 4
  slug: skribble-create-seal-request
- name: Create Seal Response
  property_count: 1
  slug: skribble-create-seal-response
- name: Create Send-To Request
  property_count: 2
  slug: skribble-create-send-to-request
- name: Create Send-To Response
  property_count: 3
  slug: skribble-create-send-to-response
- name: Signature Observer
  property_count: 1
  slug: skribble-create-signature-observer-request
- name: Create Signature Request
  property_count: 0
  slug: skribble-create-signature-request
- name: Document Response
  property_count: 14
  slug: skribble-document-response
- name: DocumentValidationResponse
  property_count: 10
  slug: skribble-document-validation-response
- name: Identification Evidence Status Response
  property_count: 11
  slug: skribble-identification-evidence-status-response
- name: LoginRequest
  property_count: 2
  slug: skribble-login-request
- name: SignatureObserverResponse
  property_count: 0
  slug: skribble-signature-observer-response
- name: SignatureRecipient
  property_count: 0
  slug: skribble-signature-recipient
- name: Signature Report
  property_count: 3
  slug: skribble-signature-report
- name: SignatureResponse
  property_count: 27
  slug: skribble-signature-response
- name: SignatureResponse_v3
  property_count: 29
  slug: skribble-signature-response-v3
- name: SignatureValidationResponse
  property_count: 8
  slug: skribble-signature-validation-response
- name: System Health Response
  property_count: 2
  slug: skribble-system-health-response
- name: TrackSendToResponse
  property_count: 3
  slug: skribble-track-send-to-response
- name: Update Signature Request
  property_count: 15
  slug: skribble-update-signature-request
- name: User Signature Qualities Response
  property_count: 4
  slug: skribble-user-signature-qualities-response
- name: ValidationInfosResponse
  property_count: 3
  slug: skribble-validation-infos-response
jsonld:
- class_count: 63
  name: Skribble Context
  property_count: 156
  slug: skribble-context
layout: provider
modified: '2026-10-18'
name: Skribble
nav: Providers
network: true
overview: 'Skribble publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Access API, Additional Information API, Billing and Credits API, and 14 more. Tagged areas include Company, E-Signature, Digital Signature, Qualified Electronic Signature, and Signature Validation.


  The Skribble catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Skribble''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 42 more developer resources.'
plans:
- name: Skribble Plans Pricing
  plan_count: 4
  slug: skribble-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Skribble Rate Limits
  slug: skribble-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Skribble API Rules
  rule_count: 74
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 13
  slug: skribble-rules
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.89
  coverage:
    artifact_dirs: 45
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 78.1
    developer_ergonomics: 71.5
    discoverability: 91.1
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/skribble/skribble-2026-11-03T143306.png
security:
- kind: authentication
  name: Skribble Authentication
  slug: skribble-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Skribble Domain Security
  slug: skribble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Skribble Vulnerability Disclosure
  slug: skribble-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 9
skills:
- name: skribble-add-and-manage-signature-attachments
  slug: skribble-add-and-manage-signature-attachments
  url: https://artifacts.apis.io/skribble/skills/skribble-add-and-manage-signature-attachments.md
- name: skribble-create-and-manage-signature-request
  slug: skribble-create-and-manage-signature-request
  url: https://artifacts.apis.io/skribble/skills/skribble-create-and-manage-signature-request.md
- name: skribble-create-and-track-a-signature-request
  slug: skribble-create-and-track-a-signature-request
  url: https://artifacts.apis.io/skribble/skills/skribble-create-and-track-a-signature-request.md
- name: skribble-draft-and-initiate-a-multi-document-request
  slug: skribble-draft-and-initiate-a-multi-document-request
  url: https://artifacts.apis.io/skribble/skills/skribble-draft-and-initiate-a-multi-document-request.md
- name: skribble-manage-signature-signer
  slug: skribble-manage-signature-signer
  url: https://artifacts.apis.io/skribble/skills/skribble-manage-signature-signer.md
- name: skribble-seal-a-document
  slug: skribble-seal-a-document
  url: https://artifacts.apis.io/skribble/skills/skribble-seal-a-document.md
- name: skribble-send-to-request-workflow
  slug: skribble-send-to-request-workflow
  url: https://artifacts.apis.io/skribble/skills/skribble-send-to-request-workflow.md
- name: skribble-upload-and-retrieve-document
  slug: skribble-upload-and-retrieve-document
  url: https://artifacts.apis.io/skribble/skills/skribble-upload-and-retrieve-document.md
- name: skribble-validate-a-signed-pdf
  slug: skribble-validate-a-signed-pdf
  url: https://artifacts.apis.io/skribble/skills/skribble-validate-a-signed-pdf.md
slug: skribble
tags:
- Company
- E-Signature
- Digital Signature
- Qualified Electronic Signature
- Signature Validation
- eIDAS
- Switzerland
website: https://www.skribble.com/en-eu/
---
