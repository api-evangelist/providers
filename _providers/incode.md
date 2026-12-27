---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 126
  human_in_the_loop: 1
  name: Incode Agentic Access
  operation_count: 210
  slug: incode-agentic-access
  summary_line: 210 operations · 126 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: Validation against government databases.
  name: Incode Government Validation API
  slug: incode-government-validation-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: Create and complete onboarding sessions.
  name: Incode Onboarding API
  slug: incode-onboarding-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: Following endpoints facilitate API key rotation, for security reasons - current key gets stolen, user access needs to be revoked, organization expires, etc. It is good practice to rotate them every on
  name: Incode API Keys API
  slug: incode-api-keys-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: Standalone API validations that are not related to any interview or onboarding process. This helps with various identity verifications specific to certain countries such as CURP and INE in Mexico or S
  name: Incode API validations API
  slug: incode-api-validations-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Authentications API from Incode — 2 operation(s) for authentications.
  name: Incode Authentications API
  slug: incode-authentications-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Curp validation API from Incode — 4 operation(s) for curp validation.
  name: Incode Curp validation API
  slug: incode-curp-validation-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Custom fields API from Incode — 2 operation(s) for custom fields.
  name: Incode Custom fields API
  slug: incode-custom-fields-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Custom watchlist API from Incode — 5 operation(s) for custom watchlist.
  name: Incode Custom watchlist API
  slug: incode-custom-watchlist-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Document capture API from Incode — 6 operation(s) for document capture.
  name: Incode Document capture API
  slug: incode-document-capture-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Ekyb API from Incode — 4 operation(s) for ekyb.
  name: Incode Ekyb API
  slug: incode-ekyb-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Ekyc API from Incode — 4 operation(s) for ekyc.
  name: Incode Ekyc API
  slug: incode-ekyc-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Electronic signature advanced API from Incode — 1 operation(s) for electronic signature advanced.
  name: Incode Electronic signature advanced API
  slug: incode-electronic-signature-advanced-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Electronic signature API from Incode — 4 operation(s) for electronic signature.
  name: Incode Electronic signature API
  slug: incode-electronic-signature-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Email input API from Incode — 2 operation(s) for email input.
  name: Incode Email input API
  slug: incode-email-input-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Face capture API from Incode — 3 operation(s) for face capture.
  name: Incode Face capture API
  slug: incode-face-capture-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Fiscal qr url API from Incode — 3 operation(s) for fiscal qr url.
  name: Incode Fiscal qr url API
  slug: incode-fiscal-qr-url-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Forms and data entry API from Incode — 1 operation(s) for forms and data entry.
  name: Incode Forms and data entry API
  slug: incode-forms-and-data-entry-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Frame analysis API from Incode — 2 operation(s) for frame analysis.
  name: Incode Frame analysis API
  slug: incode-frame-analysis-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Geolocation API from Incode — 1 operation(s) for geolocation.
  name: Incode Geolocation API
  slug: incode-geolocation-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Global watchlist API from Incode — 3 operation(s) for global watchlist.
  name: Incode Global watchlist API
  slug: incode-global-watchlist-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Id capture API from Incode — 17 operation(s) for id capture.
  name: Incode Id capture API
  slug: incode-id-capture-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Identities API from Incode — 1 operation(s) for identities.
  name: Incode Identities API
  slug: incode-identities-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Identity reuse API from Incode — 2 operation(s) for identity reuse.
  name: Incode Identity reuse API
  slug: incode-identity-reuse-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Interview API from Incode — 38 operation(s) for interview.
  name: Incode Interview API
  slug: incode-interview-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Login API from Incode — 5 operation(s) for login.
  name: Incode Login API
  slug: incode-login-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Nom151 API from Incode — 4 operation(s) for nom151.
  name: Incode Nom151 API
  slug: incode-nom151-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Omni API from Incode — 4 operation(s) for omni.
  name: Incode Omni API
  slug: incode-omni-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Onboarding authentication API from Incode — 4 operation(s) for onboarding authentication.
  name: Incode Onboarding authentication API
  slug: incode-onboarding-authentication-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Organization API from Incode — 4 operation(s) for organization.
  name: Incode Organization API
  slug: incode-organization-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Phone number input API from Incode — 3 operation(s) for phone number input.
  name: Incode Phone number input API
  slug: incode-phone-number-input-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Proof of address capture API from Incode — 3 operation(s) for proof of address capture.
  name: Incode Proof of address capture API
  slug: incode-proof-of-address-capture-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Shared consent API from Incode — 2 operation(s) for shared consent.
  name: Incode Shared consent API
  slug: incode-shared-consent-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Trust graph API from Incode — 5 operation(s) for trust graph.
  name: Incode Trust graph API
  slug: incode-trust-graph-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The User consent API from Incode — 2 operation(s) for user consent.
  name: Incode User consent API
  slug: incode-user-consent-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Video conference API from Incode — 25 operation(s) for video conference.
  name: Incode Video conference API
  slug: incode-video-conference-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Videoselfie API from Incode — 5 operation(s) for videoselfie.
  name: Incode Videoselfie API
  slug: incode-videoselfie-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The Identity search API from Incode, for identity search.
  name: Incode Identity search API
  slug: incode-identity-search-api
- baseURL: https://demo-api.incodesmile.com
  baseurl_source: declared
  description: The anti Fraud API from Incode, for anti fraud.
  name: Incode anti Fraud API
  slug: incode-anti-fraud-api
artifact_total: 177
asyncapis:
- description: ''
  name: Incode Webhooks
  slug: incode-webhooks
collections:
- collection_type: open
  name: Incode Omni Face and Liveness API
  slug: open-incode-face-and-liveness-api
- collection_type: open
  name: Incode Omni Face and Liveness Government Validation API
  slug: open-incode-government-validation-api
- collection_type: open
  name: Incode Omni Face and Liveness ID Verification API
  slug: open-incode-id-verification-api
- collection_type: open
  name: Incode Omni Face and Liveness Onboarding API
  slug: open-incode-onboarding-api
- collection_type: open
  name: Incode Omni Face and Liveness Results API
  slug: open-incode-results-api
- collection_type: open
  name: Incode Omni Face and Liveness Watchlist and AML API
  slug: open-incode-watchlist-and-aml-api
- collection_type: open
  name: Incode Omni API
  slug: open-incode
common:
- group: auth
  href: https://artifacts.apis.io/incode/well-known/incode-incode-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/incode-incode-security.txt
- group: auth
  href: https://artifacts.apis.io/incode/well-known/incode-client-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/incode-client-security.txt
- group: design
  href: https://artifacts.apis.io/incode/rules/incode-rules.yml
  title: ''
  type: Spectral
  url: rules/incode-rules.yml
- group: design
  href: https://artifacts.apis.io/incode/json-ld/incode-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/incode-context.jsonld
- group: design
  href: https://artifacts.apis.io/incode/vocabulary/incode-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/incode-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/incode/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/incode/asyncapi/incode-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/incode-webhooks.yml
- group: design
  href: https://artifacts.apis.io/incode/data-model/incode-data-model.yml
  title: ''
  type: DataModel
  url: data-model/incode-data-model.yml
- group: operate
  href: https://artifacts.apis.io/incode/changelog/incode-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/incode-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.incode.com/
- group: auth
  title: ''
  type: Security
  url: https://client.inspectiv.com/vdp/incode
- group: design
  href: https://artifacts.apis.io/incode/errors/incode-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/incode-problem-types.yml
- group: design
  href: https://artifacts.apis.io/incode/conformance/incode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/incode-conformance.yml
- group: agent
  href: https://artifacts.apis.io/incode/llms/incode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incode-llms.txt
- group: auth
  href: https://artifacts.apis.io/incode/well-known/incode-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/incode-www-security.txt
- group: auth
  href: https://artifacts.apis.io/incode/well-known/incode-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/incode-security.txt
- group: auth
  href: https://artifacts.apis.io/incode/well-known/incode-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/incode-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/incode/well-known/incode-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/incode-well-known.yml
- group: other
  href: https://artifacts.apis.io/incode/hosts/incode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/incode-hosts.yml
- group: build
  href: https://artifacts.apis.io/incode/integrations/incode-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/incode-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/incode/vendors/incode-vendors.yml
  title: ''
  type: Vendors
  url: vendors/incode-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.incode.com/glossary/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.incode.com/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.incode.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.incode.com/register/affiliates
- group: start
  title: ''
  type: Sandbox
  url: https://www.incode.com/glossary/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.incode.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.incode.com/press/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.incode.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.incode.com/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.incode.com/get-started-with-incode/onboarding-session-lifecycle
- group: docs
  title: ''
  type: APIReference
  url: https://developer.incode.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/incode/security/incode-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/incode-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/incode/capabilities/incode-capability-edges.yml
  title: Incode Business Capability Map
  type: CapabilityMap
  url: capabilities/incode-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://incode.com/rss.xml
- group: agent
  href: https://artifacts.apis.io/incode/agentic-access/incode-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/incode-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/incode/security/incode-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/incode-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/incode/security/incode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incode-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/incode/authentication/incode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/incode-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Incode-Technologies-Example-Repos
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/incodetech
- group: company
  title: ''
  type: Website
  url: https://www.incode.com
- group: commercial
  href: https://artifacts.apis.io/incode/plans/incode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/incode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/incode/rate-limits/incode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/incode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/incode/finops/incode-finops.yml
  title: ''
  type: FinOps
  url: finops/incode-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://incode.com/blog
created: '2026-06-25'
description: Incode is an AI-powered identity verification and biometric authentication platform. The Incode Omni API runs configurable onboarding sessions that capture and validate government IDs, perform face match and passive liveness, run government-database and watchlist/AML checks, and return scores, OCR data, and images via REST.
finops:
- has_sources: true
  method: generated
  name: Incode Finops
  primary_unit: ''
  service_category: Identity and Compliance
  slug: incode-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/incode.png
json_schemas:
- name: AddBarcodeResponseDto
  property_count: 5
  slug: incode-add-barcode-response-dto
- name: AddCurpRequest
  property_count: 1
  slug: incode-add-curp-request
- name: AddDocumentRequest
  property_count: 2
  slug: incode-add-document-request
- name: AddDocumentResponse
  property_count: 1
  slug: incode-add-document-response
- name: AddFaceRequest
  property_count: 3
  slug: incode-add-face-request
- name: AddFaceResponse
  property_count: 10
  slug: incode-add-face-response
- name: AddFiscalQrUrlRequest
  property_count: 1
  slug: incode-add-fiscal-qr-url-request
- name: AddFiscalQrUrlResponse
  property_count: 28
  slug: incode-add-fiscal-qr-url-response
- name: AddIdResponse
  property_count: 29
  slug: incode-add-id-response
- name: AddPhoneResponse
  property_count: 3
  slug: incode-add-phone-response
- name: AddSelfieToIdentityRequestDto
  property_count: 2
  slug: incode-add-selfie-to-identity-request-dto
- name: AddSingleWatchlistResponse
  property_count: 4
  slug: incode-add-single-watchlist-response
- name: AntifraudCheckResultBaseDto
  property_count: 2
  slug: incode-antifraud-check-result-base-dto
- name: AsyncVendorVerificationResultResponse
  property_count: 4
  slug: incode-async-vendor-verification-result-response
- name: AttachSignatureOnAnnotationRequest
  property_count: 4
  slug: incode-attach-signature-on-annotation-request
- name: AttachSignatureV2Request
  property_count: 5
  slug: incode-attach-signature-v2-request
- name: AttachStampOnAnnotationRequest
  property_count: 2
  slug: incode-attach-stamp-on-annotation-request
- name: AuthVerificationRequestDTO
  property_count: 4
  slug: incode-auth-verification-request-dto
- name: AuthVerificationResponseDTO
  property_count: 3
  slug: incode-auth-verification-response-dto
- name: AuthenticationAttemptResponse
  property_count: 15
  slug: incode-authentication-attempt-response
- name: Base64ImageOrImgUrlRequest
  property_count: 2
  slug: incode-base64-image-or-img-url-request
- name: Base64ImageRequest
  property_count: 1
  slug: incode-base64-image-request
- name: BasicResponse
  property_count: 2
  slug: incode-basic-response
- name: BusinessVerificationRequestDto
  property_count: 14
  slug: incode-business-verification-request-dto
- name: CalculateContractNom151SignatureRequest
  property_count: 3
  slug: incode-calculate-contract-nom151-signature-request
- name: CompleteVideoUploadRequest
  property_count: 2
  slug: incode-complete-video-upload-request
- name: ConferenceDetailsResponse
  property_count: 8
  slug: incode-conference-details-response
- name: ConferenceEvent
  property_count: 6
  slug: incode-conference-event
- name: CurpDataRequest
  property_count: 8
  slug: incode-curp-data-request
- name: CurpRequest
  property_count: 2
  slug: incode-curp-request
- name: CurpResponse
  property_count: 16
  slug: incode-curp-response
- name: CurpResult
  property_count: 22
  slug: incode-curp-result
- name: CustomFieldsRequest
  property_count: 1
  slug: incode-custom-fields-request
- name: CustomFieldsResponse
  property_count: 1
  slug: incode-custom-fields-response
- name: CustomerAuthenticationsExternalResponse
  property_count: 3
  slug: incode-customer-authentications-external-response
- name: CustomerEditableOcrDataRequest
  property_count: 13
  slug: incode-customer-editable-ocr-data-request
- name: DefraudInterviewBatchRequestDto
  property_count: 1
  slug: incode-defraud-interview-batch-request-dto
- name: DeviceInfoResponse
  property_count: 21
  slug: incode-device-info-response
- name: DiagnosticsEnvelopeRequest
  property_count: 7
  slug: incode-diagnostics-envelope-request
- name: DiagnosticsResponse
  property_count: 1
  slug: incode-diagnostics-response
- name: EkybChecksRequestDto
  property_count: 15
  slug: incode-ekyb-checks-request-dto
- name: EkybChecksResult
  property_count: 7
  slug: incode-ekyb-checks-result
- name: EkybDataResponse
  property_count: 5
  slug: incode-ekyb-data-response
- name: EkybPrefillRequestDto
  property_count: 6
  slug: incode-ekyb-prefill-request-dto
- name: EkybPrefillResponse
  property_count: 45
  slug: incode-ekyb-prefill-response
- name: EkybVerificationResponse
  property_count: 5
  slug: incode-ekyb-verification-response
- name: EkycDataResponse
  property_count: 3
  slug: incode-ekyc-data-response
- name: EkycIncomeVerificationRequest
  property_count: 2
  slug: incode-ekyc-income-verification-request
- name: EkycVerificationRequest
  property_count: 27
  slug: incode-ekyc-verification-request
- name: EkycVerificationResponse
  property_count: 5
  slug: incode-ekyc-verification-response
- name: EmailRequest
  property_count: 1
  slug: incode-email-request
- name: EmailResponse
  property_count: 1
  slug: incode-email-response
- name: ESignedDocumentsResponse
  property_count: 3
  slug: incode-esigned-documents-response
- name: ExecutiveCognitoLoginRequest
  property_count: 2
  slug: incode-executive-cognito-login-request
- name: ExecutiveEventFilter
  property_count: 10
  slug: incode-executive-event-filter
- name: ExecutiveEventResponse
  property_count: 4
  slug: incode-executive-event-response
- name: ExecutiveLoginResponse
  property_count: 1
  slug: incode-executive-login-response
- name: ExtendedResponse
  property_count: 3
  slug: incode-extended-response
- name: FetchIdentityDataResponseDto
  property_count: 4
  slug: incode-fetch-identity-data-response-dto
- name: FinalizeDocumentRequest
  property_count: 1
  slug: incode-finalize-document-request
- name: FingerprintsData
  property_count: 2
  slug: incode-fingerprints-data
- name: FormAnswersResponse
  property_count: 1
  slug: incode-form-answers-response
- name: FrameAnalysisRequest
  property_count: 3
  slug: incode-frame-analysis-request
- name: FrameAnalysisResponse
  property_count: 4
  slug: incode-frame-analysis-response
- name: FraudCandidateRequestB2BDto
  property_count: 3
  slug: incode-fraud-candidate-request-b2-bdto
- name: FraudCandidateRequestDto
  property_count: 3
  slug: incode-fraud-candidate-request-dto
- name: IdCaptureV2Request
  property_count: 2
  slug: incode-id-capture-v2-request
- name: IdentityReuseDocumentsResponse
  property_count: 1
  slug: incode-identity-reuse-documents-response
- name: IdentityReuseRequest
  property_count: 2
  slug: incode-identity-reuse-request
- name: ImagesRequest
  property_count: 1
  slug: incode-images-request
- name: IneResult
  property_count: 12
  slug: incode-ine-result
- name: IneScraperRequest
  property_count: 5
  slug: incode-ine-scraper-request
- name: InitiateVideoUploadResponse
  property_count: 1
  slug: incode-initiate-video-upload-response
- name: InsertIdentityToWatchlistRequest
  property_count: 3
  slug: incode-insert-identity-to-watchlist-request
- name: InsertSessionToWatchlistRequest
  property_count: 3
  slug: incode-insert-session-to-watchlist-request
- name: InsertWatchlistRequest
  property_count: 12
  slug: incode-insert-watchlist-request
- name: Interview
  property_count: 551
  slug: incode-interview
- name: LanguageConsentDto
  property_count: 6
  slug: incode-language-consent-dto
- name: MdlIssuanceRequestDto
  property_count: 1
  slug: incode-mdl-issuance-request-dto
- name: MdlIssuanceResponseDto
  property_count: 3
  slug: incode-mdl-issuance-response-dto
- name: OcrDataResponse
  property_count: 94
  slug: incode-ocr-data-response
- name: OnboardingAuthenticationRequest
  property_count: 4
  slug: incode-onboarding-authentication-request
- name: OnboardingAuthenticationResponse
  property_count: 4
  slug: incode-onboarding-authentication-response
- name: OneToNMfaRequest
  property_count: 2
  slug: incode-one-to-nmfa-request
- name: OneToNRequest
  property_count: 2
  slug: incode-one-to-nrequest
- name: OneToNRequestV2
  property_count: 2
  slug: incode-one-to-nrequest-v2
- name: OneToOneIdentifyCustomerRequest
  property_count: 8
  slug: incode-one-to-one-identify-customer-request
- name: OneToOneIdentifyCustomerRequestV2
  property_count: 8
  slug: incode-one-to-one-identify-customer-request-v2
- name: PhoneRequest
  property_count: 2
  slug: incode-phone-request
- name: PhoneResponse
  property_count: 1
  slug: incode-phone-response
- name: ProcessFaceResponse
  property_count: 5
  slug: incode-process-face-response
- name: ProcessIdResponseDto
  property_count: 3
  slug: incode-process-id-response-dto
- name: ProcessWatchlistResponse
  property_count: 3
  slug: incode-process-watchlist-response
- name: ReasonCategoriesResponseDto
  property_count: 1
  slug: incode-reason-categories-response-dto
- name: RegistraduriaRequest
  property_count: 5
  slug: incode-registraduria-request
- name: ReportIssueRequest
  property_count: 3
  slug: incode-report-issue-request
- name: ReverseGeolocationRequest
  property_count: 12
  slug: incode-reverse-geolocation-request
- name: ScoreResponseDto
  property_count: 28
  slug: incode-score-response-dto
- name: SessionContinueResponse
  property_count: 10
  slug: incode-session-continue-response
- name: SignCombinedConsentRequest
  property_count: 2
  slug: incode-sign-combined-consent-request
- name: SignNom151DocumentRequest
  property_count: 1
  slug: incode-sign-nom151-document-request
- name: SignNom151HashRequest
  property_count: 1
  slug: incode-sign-nom151-hash-request
- name: SignNom151StringRequest
  property_count: 1
  slug: incode-sign-nom151-string-request
- name: SigningCeremonyUrlResponse
  property_count: 1
  slug: incode-signing-ceremony-url-response
- name: StartRequest
  property_count: 9
  slug: incode-start-request
- name: StartResponse
  property_count: 13
  slug: incode-start-response
- name: StatelessAuthenticationSelfieRequest
  property_count: 3
  slug: incode-stateless-authentication-selfie-request
- name: StatelessAuthenticationSelfieResponse
  property_count: 2
  slug: incode-stateless-authentication-selfie-response
- name: TrustGraphCheckResultB2BDto
  property_count: 4
  slug: incode-trust-graph-check-result-b2-bdto
- name: UnifiedEkycRequest
  property_count: 3
  slug: incode-unified-ekyc-request
- name: UnifiedEkycResponse
  property_count: 7
  slug: incode-unified-ekyc-response
- name: UploadVideoPartResponse
  property_count: 2
  slug: incode-upload-video-part-response
- name: UserConsentRequest
  property_count: 3
  slug: incode-user-consent-request
- name: UserConsentResponse
  property_count: 5
  slug: incode-user-consent-response
- name: ValidateSsnRequest
  property_count: 6
  slug: incode-validate-ssn-request
- name: VideoSelfieHashResponse
  property_count: 3
  slug: incode-video-selfie-hash-response
- name: VideoUploadStatusResponse
  property_count: 1
  slug: incode-video-upload-status-response
- name: WatchlistRequest
  property_count: 8
  slug: incode-watchlist-request
- name: WatchlistSearchResultResponse
  property_count: 0
  slug: incode-watchlist-search-result-response
jsonld:
- class_count: 120
  name: Incode Context
  property_count: 1105
  slug: incode-context
layout: provider
modified: '2026-10-06'
name: Incode
nav: Providers
network: true
overview: 'Incode publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Government Validation API, Onboarding API, API Keys API, and 35 more. Tagged areas include Identity Verification, Biometrics, KYC, Liveness, and Onboarding.


  The Incode catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Incode''s developer surface includes changelog, signup flow, sandbox, getting-started guide, API reference, authentication, engineering blog, and 39 more developer resources.'
plans:
- name: Incode Plans Pricing
  plan_count: 2
  slug: incode-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Incode Rate Limits
  slug: incode-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Incode API Rules
  rule_count: 70
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 20
  slug: incode-rules
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 17.9
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 60.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.76
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 81.8
    developer_ergonomics: 61.0
    discoverability: 85.7
    operational_transparency: 57.1
  previous_composite: 64.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 97.4
      total: 38
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/incode/incode-2026-07-25T222333.png
security:
- kind: authentication
  name: Incode Authentication
  slug: incode-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Incode Domain Security
  slug: incode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Incode Vulnerability Disclosure
  slug: incode-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Incode Trust Center
  slug: incode-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP
skill_count: 2
skills:
- name: incode-authentications-verify-flow
  slug: incode-authentications-verify-flow
  url: https://artifacts.apis.io/incode/skills/incode-authentications-verify-flow.md
- name: incode-login
  slug: incode-login
  url: https://artifacts.apis.io/incode/skills/incode-login.md
slug: incode
tags:
- Identity Verification
- Biometrics
- KYC
- Liveness
- Onboarding
website: https://www.incode.com
---
