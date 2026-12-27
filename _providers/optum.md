---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 85
  human_in_the_loop: 1
  name: Optum Agentic Access
  operation_count: 419
  slug: optum-agentic-access
  summary_line: 419 operations · 85 acting · 1 human-in-the-loop
api_count: 59
apis:
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: 'Optum Real point-of-care APIs on the oihub gateway: pre-service eligibility, claim pre-check, claim actions, claim inquiry, patient benefit check, document search, auth referral submission, plus HL7 F'
  name: Optum Real (Medical) API
  phrasing_intents:
  - id: authReferralSubmission
    intent: Submit an authorization referral
    question: How do I submit a referral for prior authorization?
  phrasing_ops: 1
  slug: optum-real-medical-api
- description: Optum's payer-side CMS Interoperability and Patient Access (CMS-9115-F) surface — Patient Access, Provider Directory and Payer-to-Payer exchange for the Optum behavioral and physical health plans. The
  name: Optum Interoperability APIs (CMS Patient Access)
  slug: optum-interoperability-apis-cms-patient-access
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Anesthesia Fee APIs API from Optum — 1 operation(s) for anesthesia fee apis.
  name: Optum Anesthesia Fee APIs API
  phrasing_intents:
  - id: fetchAnesthesiaFee
    intent: Look up anesthesia fee carrier localities and units
    question: What carrier localities and units are set for an anesthesia CPT code?
  phrasing_ops: 1
  slug: optum-anesthesia-fee-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The APC Calculator APIs API from Optum — 1 operation(s) for apc calculator apis.
  name: Optum APC Calculator APIs API
  phrasing_intents:
  - id: outpatientClaims
    intent: Calculate outpatient APCs for a claim
    question: How much should an outpatient surgery APC be for a patient with a diagnosis code?
  phrasing_ops: 1
  slug: optum-apc-calculator-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The APC Cross Codes APIs API from Optum — 3 operation(s) for apc cross codes apis.
  name: Optum APC Cross Codes APIs API
  phrasing_intents:
  - id: fetchAPCCrossCodes
    intent: List APC cross codes for a facility type
    question: Which APCs cross-code to a facility type?
  - id: fetchCodeSpecificAPCCrossCodes
    intent: Get APC cross codes for one CPT or HCPCS code
    question: Which APCs cover a specific CPT or HCPCS code?
  - id: fetchAPCCrossCodeDetail
    intent: Get the APC cross codes for an APC
    question: Which APCs cross-code to a given APC?
  phrasing_ops: 3
  slug: optum-apc-cross-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Application.wadl API from Optum — 2 operation(s) for application.wadl.
  name: Optum Application.wadl API
  phrasing_intents:
  - id: getExternalGrammar
    intent: Get an external grammar file
    question: Where do I get the external grammar file for the eContent application?
  - id: getWadl
    intent: Get the application WADL
    question: How do I get the full WADL for the eContent application?
  phrasing_ops: 2
  slug: optum-application-wadl-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Attachment API from Optum — 11 operation(s) for attachment.
  name: Optum Attachment API
  phrasing_intents:
  - id: postDentalnetworkAttachmentsV1CreateAttachment
    intent: Create a dental attachment container
    question: How do I create an attachment container for a dental claim?
  - id: postDentalnetworkAttachmentsV1AddAttachment
    intent: Add files to an attachment container
    question: How do I attach a dental claim form to an existing container?
  - id: putDentalnetworkAttachmentsV1ByAttachmentIdUpdateAttachmentFileByAttachmentFileId
    intent: Update a file in an attachment container
    question: Can I replace an image file already in a dental attachment container?
  - id: patchDentalnetworkAttachmentsV1CommitAttachmentByAttachmentId
    intent: Commit a dental attachment container
    question: What happens to an attachment container once it is committed?
  - id: getDentalnetworkAttachmentsV1GetAttachmentbyIdByAttachmentId
    intent: Get a dental attachment container
    question: What claim details are stored in an attachment container?
  - id: getDentalnetworkAttachmentsV1GetAttachmentListByAttachmentId
    intent: List files in an attachment container
    question: Which files are attached to a dental claim container?
  - id: deleteDentalnetworkAttachmentsV1ByAttachmentIdDeleteAttachmentFileByAttachmentFileId
    intent: Delete a file from an attachment container
    question: Can I remove a file from a dental claim container?
  - id: getDentalnetworkAttachmentsV1GetAllParticipatingPayers
    intent: List payers participating in attachments
    question: Which dental payers take attachments?
  phrasing_ops: 11
  slug: optum-attachment-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Attachment Document API from Optum — 2 operation(s) for attachment document.
  name: Optum Attachment Document API
  phrasing_intents:
  - id: postSearch
    intent: Search medical attachment documents
    question: How do I find medical documents uploaded between two dates?
  - id: getByDocumentId
    intent: Download an attachment document
    question: How do I download a medical attachment document by its ID?
  phrasing_ops: 2
  slug: optum-attachment-document-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Attachment Status API from Optum — 2 operation(s) for attachment status.
  name: Optum Attachment Status API
  phrasing_intents:
  - id: getByTraceId
    intent: Look up an attachment's status by trace ID
    question: How do I check whether a claim attachment was processed, given its trace ID?
  - id: postMetadata
    intent: Look up attachment status by claim metadata
    question: Can I find out which attachments were received by a payer between two dates?
  phrasing_ops: 2
  slug: optum-attachment-status-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Attachment Submission
  name: Optum Attachment Submission API
  phrasing_intents:
  - id: upload
    intent: Submit a 275 attachment
    question: How do I submit a 275 attachment for a patient?
  phrasing_ops: 1
  slug: optum-attachment-submission-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Authentication API from Optum — 1 operation(s) for authentication.
  name: Optum Authentication API
  phrasing_intents:
  - id: postApipAuthSntlV1Token
    intent: Get a bearer token for Real APIs
    question: How do I get a bearer token to call the Real APIs?
  phrasing_ops: 1
  slug: optum-authentication-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Authorization (Orchestration) API from Optum — 2 operation(s) for authorization (orchestration).
  name: Optum Authorization (Orchestration) API
  phrasing_intents:
  - id: postAuthorizationX12
    intent: Orchestrate a prior authorization over X12 278x215
    question: How do I send an EDI 278x215 request to get prior authorization for a patient?
  - id: postAuthorization
    intent: Orchestrate a prior authorization with a JSON request
    question: How do I submit a prior authorization request in JSON?
  phrasing_ops: 2
  slug: optum-authorization-orchestration-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The CC/MCC Code and Excludes List for I10CM and I9V1 APIs API from Optum — 2 operation(s) for cc/mcc code and excludes list for i10cm and i9v1 apis.
  name: Optum CC/MCC Code and Excludes List for I10CM and I9V1 APIs API
  phrasing_intents:
  - id: getCCMCCCodeExcludesList
    intent: Get excluded CC/MCC codes for a condition
    question: Which CC/MCC codes are excluded for a given condition type and code?
  - id: getCCMCCCodeList
    intent: List CC/MCC codes for a condition type
    question: What CC/MCC codes apply to a condition type?
  phrasing_ops: 2
  slug: optum-cc-mcc-code-and-excludes-list-for-i10cm-and-i9v1-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The CDI and Coding Support PDF Information API from Optum — 1 operation(s) for cdi and coding support pdf information.
  name: Optum CDI and Coding Support PDF Information API
  phrasing_intents:
  - id: getCDIPDF
    intent: Get a CDI or coding support PDF
    question: Can I download a clinical documentation improvement PDF by its ID?
  phrasing_ops: 1
  slug: optum-cdi-and-coding-support-pdf-information-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The CDI Information API from Optum — 2 operation(s) for cdi information.
  name: Optum CDI Information API
  phrasing_intents:
  - id: getCDICodeLinks
    intent: List CDI documents for a code
    question: Which clinical documentation improvement documents apply to a given ICD-10 code?
  - id: getCDIPDF_1
    intent: Get an ICD-10 physician CDI PDF
    question: Can I download the physician CDI document for an ICD-10 code?
  phrasing_ops: 2
  slug: optum-cdi-information-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Check Enhanced Dental Eligibility API from Optum — 1 operation(s) for check enhanced dental eligibility.
  name: Optum Check Enhanced Dental Eligibility API
  phrasing_intents:
  - id: checkEnhancedEligibility
    intent: Check enhanced dental eligibility
    question: Is a patient eligible for enhanced dental coverage before their visit?
  phrasing_ops: 1
  slug: optum-check-enhanced-dental-eligibility-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim Adjustment Reasons Codes APIs API from Optum — 1 operation(s) for claim adjustment reasons codes apis.
  name: Optum Claim Adjustment Reasons Codes APIs API
  phrasing_intents:
  - id: fetchCARCList
    intent: List CMS facility claim adjustment reasons codes
    question: What adjustment reasons can I give for a facility claim?
  phrasing_ops: 1
  slug: optum-claim-adjustment-reasons-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim API from Optum — 2 operation(s) for claim.
  name: Optum Claim API
  phrasing_intents:
  - id: dentalClaimPrecheck
    intent: Run a pre-check on a dental claim
    question: Can I validate a dental claim against payer rules before submitting it?
  - id: dentalClaimPrecheckHealth
    intent: Check the dental claim pre-check service
    question: Is the dental claim pre-check service up?
  phrasing_ops: 2
  slug: optum-claim-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim Review API from Optum — 1 operation(s) for claim review.
  name: Optum Claim Review API
  phrasing_intents:
  - id: getClaims
    intent: Get claims information
    question: What claims are in the claims5x endpoint?
  - id: process
    intent: Process a claim response
    question: How do I send a claim response back to claims5x?
  phrasing_ops: 2
  slug: optum-claim-review-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Claim Status API
  name: Optum Claim Status API
  phrasing_intents:
  - id: rawX12Enhanced
    intent: Check claim status from an X12 file
    question: Can I send an X12 file and get back enhanced claim status?
  - id: claimstatus
    intent: Check claim status for a patient claim
    question: How do I check the status of a patient's claim?
  - id: healthCheck
    intent: Check the claim status service health
    question: Is the claim status service up?
  - id: rawX12
    intent: Check claim status from an X12 file
    question: Can I check the status of a claim using the original 276 X12 file?
  phrasing_ops: 4
  slug: optum-claim-status-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim Status API from Optum — 1 operation(s) for claim status.
  name: Optum Claim Status API
  phrasing_intents:
  - id: claimStatus
    intent: Check dental claim status and 277CA
    question: Has my dental claim been paid yet?
  phrasing_ops: 1
  slug: optum-claim-status-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim Status Category Code APIs API from Optum — 1 operation(s) for claim status category code apis.
  name: Optum Claim Status Category Code APIs API
  phrasing_intents:
  - id: getClaimStatusCategoryCode
    intent: List CMS facility claim status codes
    question: What claim status codes apply to facilities in CMS claims?
  phrasing_ops: 1
  slug: optum-claim-status-category-code-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim Status Code APIs API from Optum — 1 operation(s) for claim status code apis.
  name: Optum Claim Status Code APIs API
  phrasing_intents:
  - id: getClaimStatusCode
    intent: List CMS claim status codes
    question: What do the CMS claim status codes mean?
  phrasing_ops: 1
  slug: optum-claim-status-code-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ClaimPreCheck API from Optum — 1 operation(s) for claimprecheck.
  name: Optum Claim Pre Check API
  phrasing_intents:
  - id: claimPreCheck
    intent: Run a pre-service claim pre-check
    question: Can I check whether a patient's service is covered before they come in?
  phrasing_ops: 1
  slug: optum-claimprecheck-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Book APIs API from Optum — 2 operation(s) for code book apis.
  name: Optum Code Book APIs API
  phrasing_intents:
  - id: fetchCodeBook
    intent: Get a code book for a code type
    question: Where can I look up the ICD-10 code book?
  - id: fetchPcsCodeBook
    intent: Get the ICD-10 PCS code book
    question: What does the ICD-10 PCS code book contain?
  phrasing_ops: 2
  slug: optum-code-book-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Fee API from Optum — 4 operation(s) for code fee.
  name: Optum Code Fee API
  phrasing_intents:
  - id: getCarriers
    intent: List Medicare localities for a code
    question: Which Medicare localities cover a CPT code and where do I get MPFS data for them?
  - id: getFee
    intent: Get Medicare physician fees for a locality
    question: What is the Medicare physician fee for a CPT code in a specific locality?
  - id: getGlobal
    intent: Get Medicare global information for a code
    question: What does Medicare global information say about a CPT code?
  - id: getMpfsLinks
    intent: Get MPFS data links for a locality
    question: Where can I get MPFS data for a specific locality?
  phrasing_ops: 4
  slug: optum-code-fee-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code History APIs API from Optum — 1 operation(s) for code history apis.
  name: Optum Code History APIs API
  phrasing_intents:
  - id: codeHistory
    intent: Get the history of a code
    question: What has changed over time for a given CPT or ICD code?
  phrasing_ops: 1
  slug: optum-code-history-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Image APIs API from Optum — 3 operation(s) for code image apis.
  name: Optum Code Image APIs API
  phrasing_intents:
  - id: imageLinkResource
    intent: Get a code image for a code type and code
    question: Can I get the I9v1, I9v3, CPT, HCPCS, I10_pcs or I10_cm image for a code?
  - id: searchImages
    intent: Search code images by code or term
    question: How do I find images for a CPT or HCPCS code by its term?
  - id: imageResource
    intent: Get a code image file
    question: Can I download a code image file directly?
  phrasing_ops: 3
  slug: optum-code-image-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Information API from Optum — 15 operation(s) for code information.
  name: Optum Code Information API
  phrasing_intents:
  - id: getAnesBaseUnit
    intent: Get base units for an anesthesia CPT code
    question: How many base units does a given CPT anesthesia code carry?
  - id: getColumnCci
    intent: Get CCI column data for a code
    question: Which CCI column does a given code belong to?
  - id: getCodehistory
    intent: Get the history of a code
    question: What has changed with a CPT or HCPCS code over time?
  - id: getProperty
    intent: Get properties of a code
    question: What properties are available for a given code?
  - id: getCodeImageLinks
    intent: Get image filenames for a code
    question: Which images are available for a CPT or HCPCS code?
  - id: getImage
    intent: Get an image for a code
    question: Can I download the image for a code?
  - id: getProperties
    intent: Get all links for a code
    question: What information is available about a given code?
  - id: getCodeTypes
    intent: List valid code types
    question: Which code types can I look up?
  phrasing_ops: 15
  slug: optum-code-information-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Information APIs API from Optum — 9 operation(s) for code information apis.
  name: Optum Code Information APIs API
  phrasing_intents:
  - id: codeType
    intent: Get the code type for a code
    question: What code type does a given code belong to?
  - id: validateCode
    intent: Check whether a code is valid or deleted
    question: Is a CPT code still valid or has it been deleted?
  - id: codeDetail
    intent: Get details of a code
    question: What does a given CPT code cover, and when did it change?
  - id: range
    intent: Get the complete code range for a code
    question: What is the full range of a CPT code, including its sub-codes?
  - id: rootOperationDefinitionTerm
    intent: Get the root operation definition for a term
    question: What is the root operation definition for a term like 'ablation' in CPT?
  - id: rootOperationDefinition
    intent: Get the root operation definition for a code
    question: What is the root operation definition for a CPT code?
  - id: layDescription
    intent: Get a lay description of a code
    question: How would a patient understand a CPT code in plain language?
  - id: fetchMultiCodeDetails
    intent: Search codes by a partial code
    question: What codes start with a given prefix, like CPT 36000?
  phrasing_ops: 9
  slug: optum-code-information-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Specific Guidelines API from Optum — 2 operation(s) for code specific guidelines.
  name: Optum Code Specific Guidelines API
  phrasing_intents:
  - id: getCodeSpecificGuidelines
    intent: Show color codes for an ICD-10-CM code
    question: What color codes apply to a given ICD-10-CM code?
  - id: getCodeSpecificGuidelines_1
    intent: Show code-specific guidelines for an ICD-10-PCS code
    question: What are the code-specific guidelines for an ICD-10-PCS procedure code?
  phrasing_ops: 2
  slug: optum-code-specific-guidelines-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Coding Documentation Guideline APIs API from Optum — 2 operation(s) for coding documentation guideline apis.
  name: Optum Coding Documentation Guideline APIs API
  phrasing_intents:
  - id: fetchCDGList
    intent: List clinical documentation guidelines for a code type
    question: What clinical documentation guidelines exist for CPT or ICD-10 codes?
  - id: fetchCDGPDF
    intent: Get the PDF of a clinical coding guideline
    question: Where do I download the PDF of a clinical documentation guideline?
  phrasing_ops: 2
  slug: optum-coding-documentation-guideline-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Coding Support API from Optum — 1 operation(s) for coding support.
  name: Optum Coding Support API
  phrasing_intents:
  - id: getDocuments
    intent: Get an E&M or Auditors Desk Reference document
    question: How do I get the E&M coding assistant document for a CPT code?
  phrasing_ops: 1
  slug: optum-coding-support-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Coding Tips API API from Optum — 2 operation(s) for coding tips api.
  name: Optum Coding Tips API
  phrasing_intents:
  - id: getCodingTips
    intent: Get coding tips for a CPT or HCPCS code
    question: What coding tips apply to a CPT or HCPCS code?
  - id: getAnnotations
    intent: Get annotations for an HCPCS code
    question: What annotations exist for an HCPCS code?
  phrasing_ops: 2
  slug: optum-coding-tips-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Color Codes API from Optum — 5 operation(s) for color codes.
  name: Optum Color Codes API
  phrasing_intents:
  - id: getColorCodes
    intent: Get color codes for a CPT code
    question: What color codes apply to a CPT code?
  - id: getColorCodes_1
    intent: Get color codes for an HCPCS code
    question: What color codes apply to an HCPCS code?
  - id: getColorCodes_2
    intent: Get color codes for an ICD-10-CM code
    question: What color codes apply to an ICD-10-CM code?
  - id: getColorCodes_3
    intent: Get color codes for an ICD-10-PCS code
    question: What color codes apply to an ICD-10-PCS code?
  - id: getColorCodes_4
    intent: Get color codes for an ICD-9V1 code
    question: What color codes apply to an ICD-9V1 code?
  phrasing_ops: 5
  slug: optum-color-codes-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Color codes APIs API from Optum — 23 operation(s) for color codes apis.
  name: Optum Color codes APIs API
  phrasing_intents:
  - id: fetchI9SexCodes
    intent: List I9v1 or I9v3 sex color codes
    question: What sex color codes exist for I9v1 or I9v3?
  - id: getSexColorCodes
    intent: Get an I10CM sex color code
    question: What does a specific I10CM sex color code mean?
  - id: getPacColorCodes
    intent: Get an I10CM post-acute care color code
    question: What does a specific I10CM post-acute care color code mean?
  - id: getOtherColorCodeType
    intent: Get an I10CM other color code
    question: What does a specific I10CM other color code mean?
  - id: fetchManifestationCodes
    intent: Get I10CM manifestation color codes
    question: What manifestation color codes exist for facility and physician I10CM?
  - id: getColorCodes
    intent: Get I10CM age color codes
    question: What age color codes exist for I9v3?
  - id: fetchReinstatedColorCodes
    intent: List reinstated CPT or HCPCS color codes
    question: Which CPT or HCPCS codes were reinstated?
  - id: fetchColorCodes
    intent: List new, revised or deleted color codes
    question: What new, revised or deleted color codes exist?
  phrasing_ops: 23
  slug: optum-color-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Create and retrieve asynchronous Coverage Discovery tasks. Coverage Discovery paths and add-ons are enabled per customer and are not included automatically. These endpoints support direct submission u
  name: Optum Coverage Discovery API
  phrasing_intents:
  - id: postDiscovery
    intent: Start coverage discovery from a JSON 270
    question: How do I start a coverage discovery using a canonical 270 eligibility request?
  - id: getAllDiscoveries
    intent: List coverage discovery tasks
    question: Which coverage discovery tasks have been run for a patient?
  - id: postDiscoveryX12
    intent: Start coverage discovery from X12 270 and 271
    question: Can I submit the raw X12 270 inquiry and 271 response for coverage discovery?
  - id: getDiscoveryById
    intent: Get a coverage discovery task
    question: What did a specific coverage discovery task return?
  phrasing_ops: 4
  slug: optum-coverage-discovery-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Operations for creating and uploading attachments.
  name: Optum Create Attachments API
  phrasing_intents:
  - id: createAttachments
    intent: Upload documents for a dental claim
    question: How do I attach scanned dental records to a claim?
  phrasing_ops: 1
  slug: optum-create-attachments-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Data File API from Optum — 2 operation(s) for data file.
  name: Optum Data File API
  phrasing_intents:
  - id: getDatafileList
    intent: List the available data files
    question: Which data files are available for download?
  - id: getFile
    intent: Download a data file
    question: How do I download a specific data file by name?
  phrasing_ops: 2
  slug: optum-data-file-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The DecisionSupportRecordService API from Optum — 2 operation(s) for decisionsupportrecordservice.
  name: Optum Decision Support Record Service API
  phrasing_intents:
  - id: postAbmDsrserviceV1
    intent: Create a decision support record
    question: How do I create a decision support record with a score for a procedure?
  - id: getAbmDsrservicesearchV1ByDecisionSupportNumber
    intent: Get a decision support record
    question: What score was given on a decision support record?
  - id: deleteAbmDsrservicesearchV1ByDecisionSupportNumber
    intent: Delete a decision support record
    question: Can I delete a decision support record?
  phrasing_ops: 3
  slug: optum-decisionsupportrecordservice-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Dental Claim Actions API from Optum — 1 operation(s) for dental claim actions.
  name: Optum Dental Claim Actions API
  phrasing_intents:
  - id: dntClaimActions
    intent: Submit a dental claim
    question: How do I submit a dental claim in X12 format?
  phrasing_ops: 1
  slug: optum-dental-claim-actions-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Determination API from Optum — 2 operation(s) for determination.
  name: Optum Determination API
  phrasing_intents:
  - id: postDeterminationX12
    intent: Get a prior authorization decision over X12
    question: How do I get a prior authorization determination from an X12 278x215 file?
  - id: postDetermination
    intent: Get a prior authorization decision over JSON
    question: How do I request a prior authorization determination with a JSON payload?
  phrasing_ops: 2
  slug: optum-determination-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Device Codes APIs API from Optum — 3 operation(s) for device codes apis.
  name: Optum Device Codes APIs API
  phrasing_intents:
  - id: getProcedureToDeviceToProcedureCodes
    intent: List facility procedure-device codes
    question: Which devices map to a given procedure type?
  - id: getProcedureToDeviceToProcedureCodeSpecific
    intent: Look up one facility procedure-device code
    question: What does a single facility procedure-device code map to?
  - id: fetchDeviceCodes
    intent: List facility device codes
    question: What device codes exist for a facility type?
  phrasing_ops: 3
  slug: optum-device-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Device Offset Codes Pair APIs API from Optum — 1 operation(s) for device offset codes pair apis.
  name: Optum Device Offset Codes Pair APIs API
  phrasing_intents:
  - id: getDeviceOffsetCodePairs
    intent: List device offset code pairs
    question: Which CPT codes pair with which device codes for a facility?
  phrasing_ops: 1
  slug: optum-device-offset-codes-pair-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Diagnostic Related Groups (DRG) Indicators APIs API from Optum — 1 operation(s) for diagnostic related groups (drg) indicators apis.
  name: Optum Diagnostic Related Groups (DRG) Indicators APIs API
  phrasing_intents:
  - id: getDRGIndicatorList
    intent: List DRG indicators
    question: What DRG indicators are available for a facility?
  phrasing_ops: 1
  slug: optum-diagnostic-related-groups-drg-indicators-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Discovery API from Optum — 1 operation(s) for discovery.
  name: Optum Discovery API
  phrasing_intents:
  - id: getDiscovery
    intent: Discover CDS hooks for prior authorization
    question: Which clinical decision support hooks does a payer expose for prior authorization?
  phrasing_ops: 1
  slug: optum-discovery-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The documentRetrieve API from Optum — 1 operation(s) for documentretrieve.
  name: Optum Document Retrieve API
  phrasing_intents:
  - id: documentRetrieve
    intent: Retrieve a patient clinical document
    question: How do I pull a patient's clinical document by its lookup criteria?
  phrasing_ops: 1
  slug: optum-documentretrieve-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The DRG Calculator APIs API from Optum — 1 operation(s) for drg calculator apis.
  name: Optum DRG Calculator APIs API
  phrasing_intents:
  - id: calculateDrg
    intent: Calculate a DRG for a hospital stay
    question: What DRG code should a patient be assigned for a hospital stay?
  phrasing_ops: 1
  slug: optum-drg-calculator-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The DRG Codes API from Optum — 1 operation(s) for drg codes.
  name: Optum DRG Codes API
  phrasing_intents:
  - id: getProperty_1
    intent: Get DRG code properties
    question: What does a DRG code mean in ICD-9 or ICD-10?
  phrasing_ops: 1
  slug: optum-drg-codes-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The DRG Information APIs API from Optum — 6 operation(s) for drg information apis.
  name: Optum DRG Information APIs API
  phrasing_intents:
  - id: drgCodesForIcdCode
    intent: Find DRG codes for an ICD code
    question: Which DRG codes apply to a given ICD-10 or ICD-9 code?
  - id: fetchDRGCodeListForMDC
    intent: Find DRG codes for an MDC code
    question: What DRG codes are assigned to a medical diagnostic category (MDC) code?
  - id: fetchMCEEdits_1
    intent: List MDC codes for ICD-10 or ICD-9
    question: What MDC codes exist for ICD-10 or ICD-9?
  - id: getI9CodesForDrgCode
    intent: Find ICD-9 codes that map to a DRG
    question: Which ICD-9 codes cross-code to a given DRG?
  - id: getI10CodesForDrgCode
    intent: Find ICD-10 codes that map to a DRG
    question: Which ICD-10 codes cross-code to a given DRG?
  - id: drgCodesAll
    intent: List all DRG codes for a code type
    question: What is the complete list of DRG codes for ICD-10 or ICD-9?
  phrasing_ops: 6
  slug: optum-drg-information-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The DtrCapabilityStatement API from Optum — 1 operation(s) for dtrcapabilitystatement.
  name: Optum Dtr Capability Statement API
  phrasing_intents:
  - id: getDtrCapabilityStatement
    intent: Get the prior authorization DTR capability statement
    question: Which prior authorization DTR endpoints does a payer support?
  phrasing_ops: 1
  slug: optum-dtrcapabilitystatement-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Submit new real-time eligibility transactions. These endpoints accept either a normalized JSON request or a JSON request body with `x12` set to the X12 270 payload, and return a normalized JSON eligib
  name: Optum Eligibility Requests API
  phrasing_intents:
  - id: postEligibility
    intent: Submit a real-time eligibility request
    question: How do I check a patient's insurance benefits in real time?
  - id: postEligibilityX12
    intent: Submit a raw X12 270 eligibility request
    question: Can I send a raw 270 eligibility inquiry instead of a JSON request?
  phrasing_ops: 2
  slug: optum-eligibility-requests-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Retrieve previously processed real-time eligibility transactions. Use these endpoints to list transactions, filter by status, date range, patient details, or correlation metadata, and fetch a single t
  name: Optum Eligibility Transactions API
  phrasing_intents:
  - id: getRcmEligibilityV1Transactions
    intent: Find eligibility transactions
    question: How do I find eligibility transactions for a patient?
  - id: getRcmEligibilityV1TransactionsById
    intent: Get an eligibility transaction
    question: How do I look up one eligibility transaction by ID?
  phrasing_ops: 2
  slug: optum-eligibility-transactions-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: ERA Enrollment API
  name: Optum ERA Enrollment API
  phrasing_intents:
  - id: submitEraEnrollment
    intent: Submit ERA enrollment records for processing
    question: How do I send ERA enrollment records to Optum for processing?
  - id: getResults
    intent: Get results of ERA enrollment processing
    question: Did my ERA enrollment records get processed successfully?
  phrasing_ops: 2
  slug: optum-era-enrollment-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Exports API from Optum — 1 operation(s) for exports.
  name: Optum Exports API
  phrasing_intents:
  - id: exportPayers
    intent: Export payer list data
    question: How do I get the payer list for a payer system?
  phrasing_ops: 1
  slug: optum-exports-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Federal Register Addendum B API API from Optum — 1 operation(s) for federal register addendum b api.
  name: Optum Federal Register Addendum B API
  phrasing_intents:
  - id: getFederalRegAddBList
    intent: List federal register addendum B data
    question: What does the federal register addendum B table contain?
  phrasing_ops: 1
  slug: optum-federal-register-addendum-b-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Federal Register Addendum B History API API from Optum — 1 operation(s) for federal register addendum b history api.
  name: Optum Federal Register Addendum B History API
  phrasing_intents:
  - id: getFederalRegAddBHistoryList
    intent: Get federal register addendum B history
    question: What does the federal register addendum B history contain?
  phrasing_ops: 1
  slug: optum-federal-register-addendum-b-history-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Fields API from Optum — 1 operation(s) for fields.
  name: Optum Fields API
  phrasing_intents:
  - id: getPayerListFields
    intent: List payer list fields
    question: Which fields can I request for payer lists?
  phrasing_ops: 1
  slug: optum-fields-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Filter dictionary terms from a given string
  name: Optum Filter Dictionary Terms API
  phrasing_intents:
  - id: dictTerms
    intent: Find dictionary terms matching a value
    question: How do I find dictionary terms that match a given value?
  phrasing_ops: 1
  slug: optum-filter-dictionary-terms-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Future Codes APIs API from Optum — 1 operation(s) for future codes apis.
  name: Optum Future Codes APIs API
  phrasing_intents:
  - id: getFutureCodes
    intent: Get future codes for a code type
    question: What new, revised or deleted future codes exist for a code type?
  phrasing_ops: 1
  slug: optum-future-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The GetDocCounts API from Optum — 1 operation(s) for getdoccounts.
  name: Optum Get Doc Counts API
  phrasing_intents:
  - id: getGetDocCountsByContextID
    intent: Get file and document counts for a context
    question: How many files and documents are in a context?
  phrasing_ops: 1
  slug: optum-getdoccounts-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The GetDocumentStatus API from Optum — 1 operation(s) for getdocumentstatus.
  name: Optum Get Document Status API
  phrasing_intents:
  - id: getGetDocumentStatusByContextIDByFileNameByClaimNumberByClaimTypeByRecipientType
    intent: Get a file or document's processing status
    question: Has the file my client sent been processed yet?
  phrasing_ops: 1
  slug: optum-getdocumentstatus-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The GetFileStatus API from Optum — 1 operation(s) for getfilestatus.
  name: Optum Get File Status API
  phrasing_intents:
  - id: getGetFileStatusByContextIDByFileName
    intent: Get the status of a file
    question: Has a file I sent to Optum been processed yet?
  phrasing_ops: 1
  slug: optum-getfilestatus-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The GetListofDocStatus API from Optum — 1 operation(s) for getlistofdocstatus.
  name: Optum Get Listof Doc Status API
  phrasing_intents:
  - id: getGetListofDocStatusByContextIDByRecipientType
    intent: Get file and document status for a context
    question: How do I check the processing status of files sent to a recipient?
  phrasing_ops: 1
  slug: optum-getlistofdocstatus-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The GetListOfFileStatus API from Optum — 1 operation(s) for getlistoffilestatus.
  name: Optum Get List Of File Status API
  phrasing_intents:
  - id: getGetListOfFileStatusByContextID
    intent: Get file processing status for a client
    question: How do I check whether the files a client imported have been processed?
  phrasing_ops: 1
  slug: optum-getlistoffilestatus-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The HCC Information API from Optum — 4 operation(s) for hcc information.
  name: Optum HCC Information API
  phrasing_intents:
  - id: getDiagList
    intent: List diagnosis codes for an HCC code
    question: Which ICD-10 diagnosis codes map to a given HCC code?
  - id: getI9I10HccData
    intent: Get HCC data for I9 or I10 codes
    question: What HCC codes apply to a given I9 or I10 diagnosis code?
  - id: getHccData
    intent: List HCC codes for an HCC type
    question: Which HCC codes belong to a given HCC type?
  - id: getHCCTypes
    intent: List valid HCC types
    question: What HCC types are available to look up?
  phrasing_ops: 4
  slug: optum-hcc-information-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The HCPCS Table of Drugs API API from Optum — 1 operation(s) for hcpcs table of drugs api.
  name: Optum HCPCS Table of Drugs API
  phrasing_intents:
  - id: getHCPCSDrugsList
    intent: Get the HCPCS drug table
    question: What HCPCS codes and drugs are in the facility drug table?
  phrasing_ops: 1
  slug: optum-hcpcs-table-of-drugs-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Health Care Decision Reason API API from Optum — 1 operation(s) for health care decision reason api.
  name: Optum Health Care Decision Reason API
  phrasing_intents:
  - id: getHealthCareReasonCodes
    intent: List health care reason codes
    question: What reason codes can I use for a patient's health care facility?
  phrasing_ops: 1
  slug: optum-health-care-decision-reason-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The I-OCE Edits APIs API from Optum — 4 operation(s) for i-oce edits apis.
  name: Optum I-OCE Edits APIs API
  phrasing_intents:
  - id: getIOCEAssociatedForICD10CmI9V1Code
    intent: Get I-OCE edits for a diagnosis code
    question: Which I-OCE edits apply to a given ICD-10-CM or I-9V1 diagnosis code?
  - id: getIOCEAssociatedForCptHcpcsCode
    intent: Get I-OCE edits for a CPT or HCPCS procedure code
    question: Which I-OCE edits apply to a CPT or HCPCS procedure code?
  - id: getIOCEEdits
    intent: List facility I-OCE edits
    question: What I-OCE edits exist for facilities?
  - id: getCodesAssociatedForEdit
    intent: List codes affected by an I-OCE edit
    question: Which diagnosis or procedure codes does a given I-OCE edit cover?
  phrasing_ops: 4
  slug: optum-i-oce-edits-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The I10PCS Code Builder APIs API from Optum — 3 operation(s) for i10pcs code builder apis.
  name: Optum I10PCS Code Builder APIs API
  phrasing_intents:
  - id: searchCode
    intent: Look up an I10 PCS code
    question: What does a specific I10 PCS code describe?
  - id: autoSuggest
    intent: Autocomplete I10 PCS codes
    question: Which I10 PCS codes start with a given prefix?
  - id: fetchTabularList
    intent: List I10 PCS options for a body system and section
    question: What I10 PCS options are available for a body system and section?
  phrasing_ops: 3
  slug: optum-i10pcs-code-builder-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ICD10 Mapping API from Optum — 1 operation(s) for icd10 mapping.
  name: Optum ICD10 Mapping API
  phrasing_intents:
  - id: getI10Mapping
    intent: Map an ICD-9 code to ICD-10
    question: How do I find the ICD-10 code that corresponds to an ICD-9 code?
  phrasing_ops: 1
  slug: optum-icd10-mapping-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ICD9 Mapping API from Optum — 1 operation(s) for icd9 mapping.
  name: Optum ICD9 Mapping API
  phrasing_intents:
  - id: getI9Mapping
    intent: Map a code to its ICD-9-CM code
    question: How do I find the ICD-9-CM code a CPT or ICD-10 code maps to?
  phrasing_ops: 1
  slug: optum-icd9-mapping-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Operations for enabling Image Intelligence for attachments.
  name: Optum Image Intelligence API
  phrasing_intents:
  - id: createAttachmentsImageIntel
    intent: Upload dental attachments with image intelligence
    question: How do I upload dental attachments and enable image intelligence on them?
  phrasing_ops: 1
  slug: optum-image-intelligence-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Institutional Claims
  name: Optum Institutional Claims API
  phrasing_intents:
  - id: validateClaim
    intent: Validate an institutional claim before submission
    question: Can I check an institutional claim for errors before sending it to a payer?
  - id: processClaim
    intent: Submit an institutional claim
    question: How do I submit an institutional claim to a payer?
  - id: processClaim_1
    intent: Submit an institutional claim as raw X12
    question: Can I submit an institutional claim as raw X12 text?
  - id: validateRawX12
    intent: Validate a raw X12 institutional claim
    question: Can I validate an institutional claim sent as raw X12 text?
  phrasing_ops: 4
  slug: optum-institutional-claims-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The LCD API from Optum — 4 operation(s) for lcd.
  name: Optum LCD API
  phrasing_intents:
  - id: getContractors
    intent: List Medicare contractors
    question: Which Medicare contractors have LCD policies?
  - id: getPolicies
    intent: List a contractor's policies
    question: What LCD policies does a Medicare contractor have?
  - id: getPolicyDetails
    intent: Get a Medicare policy's details
    question: What does a specific Medicare LCD policy cover?
  - id: getRegions
    intent: List Medicare contractor regions
    question: Which regions do Medicare contractors cover?
  phrasing_ops: 4
  slug: optum-lcd-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Mapping APIs API from Optum — 4 operation(s) for mapping apis.
  name: Optum Mapping APIs API
  phrasing_intents:
  - id: i9v3Toi10pcsMapping
    intent: Map an I9V3 code to I10PCS
    question: How do I find the I10PCS code an I9V3 code maps to?
  - id: i9v1Toi10cmMapping
    intent: Map an I9V1 code to I10CM
    question: How do I find the I10CM code an I9V1 code maps to?
  - id: i10pcsToi9v3Mapping
    intent: Get I10PCS to I9V3 code mappings
    question: What I9V3 code does a given I10PCS code map to?
  - id: i10cmToi9v1Mapping
    intent: Get I10CM to I9V1 code mappings
    question: What I9V1 code is mapped to a given I10CM code?
  phrasing_ops: 4
  slug: optum-mapping-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The MCE Associated ICD10 APIs API from Optum — 3 operation(s) for mce associated icd10 apis.
  name: Optum MCE Associated ICD10 APIs API
  phrasing_intents:
  - id: getMCEAssociatedICD10ParentCode
    intent: Look up ICD-10 codes linked to an MCE parent code
    question: Which ICD-10 codes are associated with a given MCE parent code?
  - id: getDropdownValues
    intent: Get the dropdown options for MCE ICD-10 codes 4 and 5
    question: What values appear in the MCE ICD-10 dropdown for a facility?
  - id: getMCEAssociatedICD10ChildCode
    intent: Look up ICD-10 codes linked to an MCE child code
    question: Which ICD-10 codes are associated with an MCE child code?
  phrasing_ops: 3
  slug: optum-mce-associated-icd10-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The MCE Associated ICD9 APIs API from Optum — 1 operation(s) for mce associated icd9 apis.
  name: Optum MCE Associated ICD9 APIs API
  phrasing_intents:
  - id: getMCEAssociatedICD9Codes
    intent: List ICD-9 codes associated with an MCE
    question: Which ICD-9 codes are linked to a given MCE?
  phrasing_ops: 1
  slug: optum-mce-associated-icd9-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The MCE Edits ICD9 and ICD10 API API from Optum — 3 operation(s) for mce edits icd9 and icd10 api.
  name: Optum MCE Edits ICD9 and ICD10 API
  phrasing_intents:
  - id: fetchMCEEdits
    intent: List CMS MCE edits for a code type
    question: What MCE edits apply to a facility for a given code type?
  - id: getMCEEditsICD9
    intent: Get MCE edits for an ICD-9 code
    question: What MCE edits exist for a specific ICD-9 code?
  - id: fetchMCEEditsICD10
    intent: List MCE edits for an ICD-10 code
    question: Which MCE edits apply to a given ICD-10 code?
  phrasing_ops: 3
  slug: optum-mce-edits-icd9-and-icd10-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The MDC Optimizing Tips APIs API from Optum — 2 operation(s) for mdc optimizing tips apis.
  name: Optum MDC Optimizing Tips APIs API
  phrasing_intents:
  - id: getMDCOptimizingTipsDocument
    intent: Download an MDC optimization tips document
    question: Can I download the full text of an MDC optimization tips document?
  - id: getMDCOptimizingTips
    intent: List MDC optimizing tips codes
    question: What MDC codes come with optimizing tips?
  phrasing_ops: 2
  slug: optum-mdc-optimizing-tips-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Medicare Policy API from Optum — 3 operation(s) for medicare policy.
  name: Optum Medicare Policy API
  phrasing_intents:
  - id: getContractorLinks
    intent: Find Medicare contractors for a code
    question: Which Medicare contractor issues LCDs for a CPT code?
  - id: getPolicies_1
    intent: Get Medicare policy text for a code
    question: Where is the full Medicare policy text for a CPT code?
  - id: getPolicyLinks
    intent: List Medicare policy links for a code
    question: What Medicare policy links exist for a CPT code?
  phrasing_ops: 3
  slug: optum-medicare-policy-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Merck Manual API API from Optum — 2 operation(s) for merck manual api.
  name: Optum Merck Manual API
  phrasing_intents:
  - id: getMerckManuals
    intent: Look up Merck Manual information for a code
    question: What does the Merck Manual say about a given ICD-10 code?
  - id: getMerckManualPDF
    intent: Download a Merck Manual PDF
    question: How do I download the Merck Manual PDF for a document ID?
  phrasing_ops: 2
  slug: optum-merck-manual-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Modifiers API from Optum — 5 operation(s) for modifiers.
  name: Optum Modifiers API
  phrasing_intents:
  - id: getModifiers
    intent: List modifiers for a code type
    question: What modifiers apply to a given CPT or HCPCS code type?
  - id: getOptumAmaMod51Exempt
    intent: List -51 exempt modifiers
    question: Which modifiers are exempt from the -51 multiple procedure payment reduction?
  - id: getProperty_2
    intent: Get properties of a modifier for a code type
    question: What does a specific modifier mean for a CPT or HCPCS code?
  - id: getProperty_3
    intent: Get properties of a modifier code
    question: What does a given modifier code mean?
  - id: getModifiers_1
    intent: List modifiers for a code
    question: Which modifiers can be appended to a specific CPT or HCPCS code?
  phrasing_ops: 5
  slug: optum-modifiers-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Modifiers APIs API from Optum — 6 operation(s) for modifiers apis.
  name: Optum Modifiers APIs API
  phrasing_intents:
  - id: allModifierCodeList
    intent: List codes a modifier applies to (legacy)
    question: Which CPT or HCPCS codes can a given modifier be appended to?
  - id: printModCodesReport
    intent: Print a modifier code report as PDF
    question: Can I generate a PDF report of a modifier code's details for a product?
  - id: modifierCrosswalk
    intent: Crosswalk a code to its modifiers
    question: Which modifiers can I append to a CPT or HCPCS code?
  - id: modifierCodeList
    intent: List codes for a modifier
    question: Which CPT or ICD-10 codes use a given modifier?
  - id: modifiers
    intent: List modifiers for a code type
    question: What modifiers are available for CPT codes?
  - id: modifierValid
    intent: Check if a modifier is valid
    question: Is a given modifier code valid for a date?
  phrasing_ops: 6
  slug: optum-modifiers-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The MPFS National Payment Table Facility APIs API from Optum — 1 operation(s) for mpfs national payment table facility apis.
  name: Optum MPFS National Payment Table Facility APIs API
  phrasing_intents:
  - id: getMPFSFacilityPayment
    intent: Get MPFS national payment for a facility
    question: What does a facility pay under the Medicare Part B MPFS?
  phrasing_ops: 1
  slug: optum-mpfs-national-payment-table-facility-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The National Charge Data API API from Optum — 1 operation(s) for national charge data api.
  name: Optum National Charge Data API
  phrasing_intents:
  - id: getNationalChargeData
    intent: Get national charge data for a date
    question: What national charge data is available for a given date?
  phrasing_ops: 1
  slug: optum-national-charge-data-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The NextQuestion API from Optum — 1 operation(s) for nextquestion.
  name: Optum Next Question API
  phrasing_intents:
  - id: getNextQuestion
    intent: Get the next question in a prior authorization
    question: What is the next question a payer needs answered for a prior authorization?
  phrasing_ops: 1
  slug: optum-nextquestion-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Noa API from Optum — 2 operation(s) for noa.
  name: Optum Noa API
  phrasing_intents:
  - id: postNoaX12
    intent: Send a prior authorization admission notice as X12
    question: How do I send a prior authorization admission notice using the X12 278x216 format?
  - id: postNoa
    intent: Submit a JSON prior authorization admission notice
    question: How do I submit a prior authorization admission notice as JSON?
  phrasing_ops: 2
  slug: optum-noa-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Notes Information APIs API from Optum — 6 operation(s) for notes information apis.
  name: Optum Notes Information APIs API
  phrasing_intents:
  - id: fetchSectionGuidelinesPDF
    intent: Get AMA section guidelines for a code
    question: Where can I read the AMA section guidelines for a CPT or I10CM code?
  - id: chapterNotes
    intent: Get chapter notes for a code
    question: What chapter notes apply to a given I10CM code?
  - id: codeNotes
    intent: Get CPT or I10CM code notes
    question: What notes are attached to a CPT or I10CM code?
  - id: rangeNotes
    intent: Get CPT, I10CM or I9v1 range notes
    question: What range notes cover a CPT or I10CM code range?
  - id: sectionNotes
    intent: Get CPT, HCPCS or I10CM section notes
    question: What section notes apply to a CPT, HCPCS or I10CM code?
  - id: getSubSectionNotes
    intent: Get CPT subsection notes
    question: What subsection notes apply to a CPT code?
  phrasing_ops: 6
  slug: optum-notes-information-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Oihub API from Optum — 1 operation(s) for oihub.
  name: Optum Oihub API
  phrasing_intents:
  - id: get_oihub_dental_eligibility_preservice_v1_healthcheck
    intent: Check the dental pre-service eligibility API health
    question: Is the dental pre-service eligibility API up and responding?
  phrasing_ops: 1
  slug: optum-oihub-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The OperationDefinition API from Optum — 1 operation(s) for operationdefinition.
  name: Optum Operation Definition API
  phrasing_intents:
  - id: getOperationDefinition
    intent: Get a prior authorization operation definition
    question: What does a specific prior authorization operation definition contain?
  phrasing_ops: 1
  slug: optum-operationdefinition-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Opps Cross Codes API API from Optum — 1 operation(s) for opps cross codes api.
  name: Optum Opps Cross Codes API
  phrasing_intents:
  - id: getOppsCrossCodesList
    intent: List OPPS cross codes
    question: What CPT codes map to a given OPPS code?
  phrasing_ops: 1
  slug: optum-opps-cross-codes-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The OPPS CrossCode Code API from Optum — 1 operation(s) for opps crosscode code.
  name: Optum OPPS CrossCode Code API
  phrasing_intents:
  - id: getOPPSCrossCode
    intent: Get an OPPS cross-code
    question: What does a given CPT code cross-code to on the OPPS list?
  phrasing_ops: 1
  slug: optum-opps-crosscode-code-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The OPSI Codes APIs API from Optum — 3 operation(s) for opsi codes apis.
  name: Optum OPSI Codes APIs API
  phrasing_intents:
  - id: fetchOpsiCodesList
    intent: List facility OPSI codes
    question: What OPSI codes are available for a facility?
  - id: fetchOpsiCodeQuarterList
    intent: List quarters for an OPSI code
    question: Which quarters are available for a CPT or HCPCS code?
  - id: fetchOpsiCodesList_1
    intent: List CPT or HCPCS codes for an OPSI code
    question: Which CPT or HCPCS codes are linked to an OPSI code?
  phrasing_ops: 3
  slug: optum-opsi-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Optum Specialty Articles API from Optum — 1 operation(s) for optum specialty articles.
  name: Optum Specialty Articles API
  phrasing_intents:
  - id: getCodes_1
    intent: Get specialty articles for a code
    question: What articles are available for a specialty code?
  phrasing_ops: 1
  slug: optum-optum-specialty-articles-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Order Management API from Optum — 10 operation(s) for order management.
  name: Optum Order Management API
  phrasing_intents:
  - id: placeOrder
    intent: Place a legacy order to NCC
    question: How do I place a new order to NCC using the legacy /placeOrder endpoint?
  - id: getClientOrderDetails
    intent: Get a client order's details (legacy)
    question: How do I fetch the details of a client order through the legacy /clientOrderDetails API?
  - id: getClientOrderStatus
    intent: Check a client order's status (legacy)
    question: How do I check the status of a client order with the legacy /clientOrderStatus API?
  - id: getVendorOrderDetails
    intent: Look up a vendor order with the legacy endpoint
    question: How can I get old-style vendor order details by client order?
  - id: getVendorOrderStatus
    intent: Check a vendor order's status (legacy)
    question: How do I check the status of a vendor order with the legacy /vendorOrderStatus API?
  - id: v1CreateClientOrder
    intent: Place an order to NCC for vendors
    question: How do I place a new order to NCC for internal or external vendors?
  - id: v1GetClientOrderDetails
    intent: Get a client order's details
    question: How do I fetch the details of a client order through the v1 client-orders API?
  - id: v1GetClientOrderStatus
    intent: Check a client order's status
    question: How do I check the status of a client order through the v1 client-orders status API?
  phrasing_ops: 10
  slug: optum-order-management-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The OrderSign API from Optum — 1 operation(s) for ordersign.
  name: Optum Order Sign API
  phrasing_intents:
  - id: orderSign
    intent: Sign an order for prior authorization
    question: How do I sign an order in the prior authorization workflow?
  phrasing_ops: 1
  slug: optum-ordersign-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Outages API from Optum — 1 operation(s) for outages.
  name: Optum Outages API
  phrasing_intents:
  - id: getOutages
    intent: List payer outages
    question: Which payers are currently out of network?
  phrasing_ops: 1
  slug: optum-outages-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The PasCapabilityStatement API from Optum — 1 operation(s) for pascapabilitystatement.
  name: Optum Pas Capability Statement API
  phrasing_intents:
  - id: getPasCapabilityStatement
    intent: Get prior authorization capability statement
    question: What does a payer's prior authorization system support?
  phrasing_ops: 1
  slug: optum-pascapabilitystatement-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Payers API from Optum — 1 operation(s) for payers.
  name: Optum Payers API
  phrasing_intents:
  - id: getPayers
    intent: List payers in the payer list
    question: Which insurance payers are in the payer list for a given system?
  phrasing_ops: 1
  slug: optum-payers-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: API to process Payersheet information
  name: Optum Payersheet API
  phrasing_intents:
  - id: getClaimFormat
    intent: Look up a telecom claim format
    question: What does a payer sheet claim format contain for a given payer?
  - id: saveClaimFormat
    intent: Save a telecom claim format
    question: How do I add a new telecom claim format for a payer sheet?
  - id: updateClaimFormat
    intent: Update a telecom claim format
    question: Can I change the fields of an existing telecom claim format?
  phrasing_ops: 3
  slug: optum-payersheet-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Payments API from Optum — 2 operation(s) for payments.
  name: Optum Payments API
  phrasing_intents:
  - id: get-pes-enrollments
    intent: List PES payer enrollments
    question: Which PES payer enrollments were created between two dates?
  - id: patch-pes-payer-enrollments-v1
    intent: Update a PES payer enrollment
    question: How do I approve or reject a payer's PES enrollment?
  - id: get-pes-enrollments-enrollment-status
    intent: Check PES enrollment status
    question: What is the enrollment status of a payer with a given TIN?
  phrasing_ops: 3
  slug: optum-payments-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The prepaydme API from Optum — 1 operation(s) for prepaydme.
  name: Optum Prepaydme API
  phrasing_intents:
  - id: postAbmPrepaydmeV1
    intent: Prepay a DME claim
    question: How do I prepay a DME claim with a claim amount?
  phrasing_ops: 1
  slug: optum-prepaydme-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The prepaylab API from Optum — 1 operation(s) for prepaylab.
  name: Optum Prepaylab API
  phrasing_intents:
  - id: postAbmPrepaylabV1
    intent: Prepay a lab claim
    question: How do I prepay a lab claim with a claim amount?
  phrasing_ops: 1
  slug: optum-prepaylab-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Print Code Detail Summary API API from Optum — 1 operation(s) for print code detail summary api.
  name: Optum Print Code Detail Summary API
  phrasing_intents:
  - id: printCodeSummary
    intent: Print a code summary
    question: How do I print a summary of CPT or ICD-10 codes?
  phrasing_ops: 1
  slug: optum-print-code-detail-summary-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The prior auth api API from Optum — 1 operation(s) for prior auth api.
  name: Optum prior auth API
  phrasing_intents:
  - id: postAbmPriorauthV1
    intent: Request prior authorization details from ABM
    question: How do I request prior authorization details for a patient from ABM?
  phrasing_ops: 1
  slug: optum-prior-auth-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Professional Claims
  name: Optum Professional Claims API
  phrasing_intents:
  - id: validateClaim
    intent: Validate an insurance claim before submission
    question: Can I check an insurance claim for errors before sending it to a payer?
  - id: processClaim
    intent: Submit an insurance claim to a payer
    question: How do I send an insurance claim to a payer so it can be paid?
  - id: rawX12Submission
    intent: Submit an unprocessed X12 837 claim
    question: Can I send a raw 837 X12 claim file instead of structured data?
  - id: rawX12Validation
    intent: Validate a raw X12 837 claim
    question: Can I check a raw 837 EDI claim file for errors before submitting it as a bill?
  phrasing_ops: 4
  slug: optum-professional-claims-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Provider Lookup APIs API from Optum — 1 operation(s) for provider lookup apis.
  name: Optum Provider Lookup APIs API
  phrasing_intents:
  - id: getLookupTableData
    intent: Look up outpatient providers for a care setting
    question: Which outpatient providers are in a given care setting?
  phrasing_ops: 1
  slug: optum-provider-lookup-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Provider Participation List API from Optum — 1 operation(s) for provider participation list.
  name: Optum Provider Participation List API
  phrasing_intents:
  - id: findProviders
    intent: Find providers participating with a vendor
    question: How do I get a list of providers participating with an NCC data vendor?
  phrasing_ops: 1
  slug: optum-provider-participation-list-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ProviderAccessBulkMemberMatch API from Optum — 1 operation(s) for provideraccessbulkmembermatch.
  name: Optum Provider Access Bulk Member Match API
  phrasing_intents:
  - id: bulkMemberMatch
    intent: Match a group of members to payer records
    question: How do I bulk match a group of members to payer records?
  phrasing_ops: 1
  slug: optum-provideraccessbulkmembermatch-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ProviderAccessBulkMemberMatchStatus API from Optum — 1 operation(s) for provideraccessbulkmembermatchstatus.
  name: Optum Provider Access Bulk Member Match Status API
  phrasing_intents:
  - id: bulkMemberMatchStatus
    intent: Check a bulk member match job
    question: Has my bulk member match job finished?
  phrasing_ops: 1
  slug: optum-provideraccessbulkmembermatchstatus-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ProviderAccessDaVinciExport API from Optum — 1 operation(s) for provideraccessdavinciexport.
  name: Optum Provider Access Da Vinci Export API
  phrasing_intents:
  - id: davinciDataExport
    intent: Export patient data for a Da Vinci group
    question: How do I export patient data for a Da Vinci group?
  phrasing_ops: 1
  slug: optum-provideraccessdavinciexport-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ProviderAccessDaVinciExportDownload API from Optum — 1 operation(s) for provideraccessdavinciexportdownload.
  name: Optum Provider Access Da Vinci Export Download API
  phrasing_intents:
  - id: downloadDaVinciExportFile
    intent: Download a Da Vinci export file
    question: Where do I download a Da Vinci data export file for a payer and line of business?
  phrasing_ops: 1
  slug: optum-provideraccessdavinciexportdownload-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The QPP MIPS APIs API from Optum — 4 operation(s) for qpp mips apis.
  name: Optum QPP MIPS APIs API
  phrasing_intents:
  - id: getTableData
    intent: Look up MIPS quality performance measures
    question: What quality performance measures are available for MIPS?
  - id: qppMipsDocument
    intent: Download a MIPS measure document
    question: Can I download the full data for one MIPS measure?
  - id: getSpecialtyMeasures
    intent: List specialty-specific MIPS measures
    question: Which measures apply to a specific specialty?
  - id: getMeasureTypes
    intent: List MIPS measure types
    question: What measure types exist for the quality performance category?
  phrasing_ops: 4
  slug: optum-qpp-mips-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The QuestionnairePackage API from Optum — 1 operation(s) for questionnairepackage.
  name: Optum Questionnaire Package API
  phrasing_intents:
  - id: getQuestionnairePackage
    intent: Get a prior authorization questionnaire package
    question: What questions does a payer's prior authorization form ask?
  phrasing_ops: 1
  slug: optum-questionnairepackage-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Reference Code API from Optum — 6 operation(s) for reference code.
  name: Optum Reference Code API
  phrasing_intents:
  - id: getCodes
    intent: List the first 100 codes of a code type
    question: What are the first 100 codes in a given code type?
  - id: findRange
    intent: Get the code range for a code
    question: What does a given code range cover?
  - id: termSearch
    intent: Search codes by keyword
    question: Which codes match a keyword search?
  - id: termSearchGroups
    intent: Search all code types by keyword
    question: Can I search every code type at once for a keyword?
  - id: getAnnotations
    intent: Get annotations for a code
    question: What annotations apply to a given code?
  - id: getIncludesExcludesNotes
    intent: Get includes and excludes notes for a code
    question: What does a code include or exclude?
  phrasing_ops: 6
  slug: optum-reference-code-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Remittance Advice Remark Codes APIs API from Optum — 1 operation(s) for remittance advice remark codes apis.
  name: Optum Remittance Advice Remark Codes APIs API
  phrasing_intents:
  - id: getRemittanceAdviceCodes
    intent: List remittance advice remark codes
    question: What does each remittance advice remark code mean for a facility?
  phrasing_ops: 1
  slug: optum-remittance-advice-remark-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Report API from Optum — 3 operation(s) for report.
  name: Optum Report API
  phrasing_intents:
  - id: get_single_report_v2_reports__filename__get
    intent: Download a claims report
    question: How do I download a claims report file by name?
  - id: delete_single_report_v2_reports__filename__delete
    intent: Delete a claims report
    question: How do I delete a claims report file?
  - id: convert_report_277_v2_reports__filename__277_get
    intent: Convert a report to 277 format
    question: How do I convert a claims report to a 277 format?
  - id: convert_report_835_v2_reports__filename__835_get
    intent: Convert a report to 835 format
    question: How do I convert a claims report to an 835 format?
  phrasing_ops: 4
  slug: optum-report-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Reports API from Optum — 1 operation(s) for reports.
  name: Optum Reports API
  phrasing_intents:
  - id: list_reports_v2_reports_get
    intent: List medical claims response reports
    question: Which claims response reports are available to me?
  phrasing_ops: 1
  slug: optum-reports-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Revenue Code API from Optum — 4 operation(s) for revenue code.
  name: Optum Revenue Code API
  phrasing_intents:
  - id: getReveunueCodesList
    intent: List revenue codes of a type
    question: What revenue codes exist for a given code type?
  - id: getProperty_4
    intent: Get properties of a revenue code
    question: What does a particular revenue code mean?
  - id: getRevenueCodes
    intent: Crosswalk CPT/HCPCS to revenue codes
    question: Which revenue code does a CPT or HCPCS code map to?
  - id: getprocCodes
    intent: Crosswalk revenue codes to CPT/HCPCS
    question: Which CPT or HCPCS codes map to a revenue code?
  phrasing_ops: 4
  slug: optum-revenue-code-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Revenue Codes API API from Optum — 4 operation(s) for revenue codes api.
  name: Optum Revenue Codes API
  phrasing_intents:
  - id: getProcCodesForRevenueCode
    intent: List procedure codes for a revenue code
    question: Which CPT or HCPCS codes are reimbursed under a given revenue code?
  - id: getRevenueCodesForProcCode
    intent: Look up revenue codes for a procedure code
    question: What revenue codes apply to a given CPT or HCPCS code?
  - id: getCptHcpcsRequiredRevenueCodes
    intent: List revenue codes that require a CPT or HCPCS code
    question: Which revenue codes must have a CPT or HCPCS code assigned?
  - id: getAllRevenueCodes
    intent: List all revenue codes
    question: What is the complete list of revenue codes?
  phrasing_ops: 4
  slug: optum-revenue-codes-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Operations for retrieving attachments for review.
  name: Optum Review Attachments API
  phrasing_intents:
  - id: searchAttachments
    intent: Download original attachments by ID
    question: How do I get the original binary file for a dental attachment by its ID?
  phrasing_ops: 1
  slug: optum-review-attachments-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Roster Management API from Optum — 1 operation(s) for roster management.
  name: Optum Roster Management API
  phrasing_intents:
  - id: trackPackage
    intent: Track a data package by vendor ID
    question: How do I track a data package using its vendor package ID?
  phrasing_ops: 1
  slug: optum-roster-management-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Submission API from Optum — 2 operation(s) for submission.
  name: Optum Submission API
  phrasing_intents:
  - id: postSubmissionX12
    intent: Submit a prior authorization EDI request
    question: How do I submit a prior authorization using X12 278x217?
  - id: postSubmission
    intent: Submit a prior authorization as JSON
    question: Can I submit a prior authorization request as JSON instead of an X12 file?
  phrasing_ops: 2
  slug: optum-submission-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Submit API from Optum — 1 operation(s) for submit.
  name: Optum Submit API
  phrasing_intents:
  - id: submitClaim
    intent: Submit a prior authorization claim
    question: How do I submit a prior authorization claim to a payer?
  phrasing_ops: 1
  slug: optum-submit-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The SubmitAttachment API from Optum — 1 operation(s) for submitattachment.
  name: Optum Submit Attachment API
  phrasing_intents:
  - id: submitAttachment
    intent: Submit an attachment to a prior authorization claim
    question: How do I attach a supporting document to a prior authorization claim?
  phrasing_ops: 1
  slug: optum-submitattachment-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The submitter-api-request-http-controller API from Optum — 1 operation(s) for submitter-api-request-http-controller.
  name: Optum Submitter API Request HTTP Controller API
  phrasing_intents:
  - id: sendMessage
    intent: Submit a pharmacy claim
    question: How do I send a pharmacy claim to Optum?
  phrasing_ops: 1
  slug: optum-submitter-api-request-http-controller-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Supporting Documentation APIs API from Optum — 2 operation(s) for supporting documentation apis.
  name: Optum Supporting Documentation APIs API
  phrasing_intents:
  - id: getSupportingDocumentationDetails
    intent: List supporting documentation
    question: What supporting documents are published for a facility?
  - id: getSupportingDocumentPDF
    intent: Download a supporting document
    question: How do I download the PDF of a supporting document?
  phrasing_ops: 2
  slug: optum-supporting-documentation-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: API to format details received in a request
  name: Optum Telecom Format API
  phrasing_intents:
  - id: formatDetails
    intent: Format a prescription into NCPDP
    question: How do I turn a prescription and patient into a formatted NCPDP string?
  - id: formatIncomingData
    intent: Parse an NCPDP telecom message
    question: How do I turn a raw NCPDP telecom string back into JSON?
  phrasing_ops: 2
  slug: optum-telecom-format-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Type of Bill I/OCE Edit OPPS API from Optum — 2 operation(s) for type of bill i/oce edit opps.
  name: Optum Type of Bill I/OCE Edit OPPS API
  phrasing_intents:
  - id: getTobOce
    intent: List type of bill I/OCE edits
    question: What type of bill I/OCE edits are on file for a facility?
  - id: getTobOceByCode
    intent: Get a type of bill I/OCE edit
    question: What does a specific I/OCE edit code mean?
  phrasing_ops: 2
  slug: optum-type-of-bill-i-oce-edit-opps-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The UB04 Code Lists API from Optum — 1 operation(s) for ub04 code lists.
  name: Optum UB04 Code Lists API
  phrasing_intents:
  - id: getUb04Codes
    intent: List UB04 codes for a code type
    question: What CPT and HCPCS codes are on a UB04 form?
  phrasing_ops: 1
  slug: optum-ub04-code-lists-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: ODX V3 Ingestion Service API for processing XDR Request in P&R request with HL7 V3 payload
  name: Optum V3 Ingestion API
  phrasing_intents:
  - id: ingestV3Payload
    intent: Ingest an HL7 V3 P&R request
    question: How do I send an XDR request in Provide and Register format with an HL7 V3 payload?
  phrasing_ops: 1
  slug: optum-v3-ingestion-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Wage Index API API from Optum — 1 operation(s) for wage index api.
  name: Optum Wage Index API
  phrasing_intents:
  - id: getWageIndexList
    intent: List facility wage indexes
    question: What are the current facility wage indexes?
  phrasing_ops: 1
  slug: optum-wage-index-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Ambulance Fee Schedule APIs API from Optum — 2 operation(s) for ambulance fee schedule apis.
  name: Optum Ambulance Fee Schedule APIs API
  phrasing_intents:
  - id: getMedicareCarrierLocalities
    intent: List Medicare carrier localities
    question: Which Medicare carriers and localities are in the ambulance fee schedule?
  - id: getAmbulanceFees
    intent: Get ambulance fees for a carrier and locality
    question: What ambulance fees apply to a carrier in a given locality?
  phrasing_ops: 2
  slug: optum-ambulance-fee-schedule-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Average Sales Price APIs API from Optum — 1 operation(s) for average sales price apis.
  name: Optum Average Sales Price APIs API
  phrasing_intents:
  - id: getAverageSales
    intent: Get the average sales price of drugs
    question: What is the average sales price for a drug on a given date?
  phrasing_ops: 1
  slug: optum-average-sales-price-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The CCI Edits APIs API from Optum — 10 operation(s) for cci edits apis.
  name: Optum CCI Edits APIs API
  phrasing_intents:
  - id: fetchRelatedLCDPolicyByPolicyById_1
    intent: Look up modifiers for a CCI code
    question: What modifiers apply to a given CCI code?
  - id: getSingleCodeView_1
    intent: Get CCI edits for one facility code
    question: What CCI edits apply to a single facility code?
  - id: printCCIResults_1
    intent: Print CCI edits for several facility codes
    question: Can I print CCI edits for a batch of facility codes?
  - id: getCCIEffectiveDateAndVersionDesc
    intent: Get the effective date and version of CCI edits
    question: When do the current CCI edits take effect?
  - id: getMultiCodeCodeView_1
    intent: Compare CCI edits across facility codes
    question: Can I compare CCI edits for several facility codes side by side?
  - id: getCCIEditsList
    intent: List facility CCI edits by type
    question: Which facility CCI edits were added or deleted?
  - id: printCCIResults
    intent: Print CCI edits for several physician codes
    question: Can I print CCI edits for a batch of physician codes?
  - id: getMultiCodeConflictView
    intent: Compare CCI edits across physician codes
    question: Can I compare CCI edits for several physician codes side by side?
  phrasing_ops: 10
  slug: optum-cci-edits-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The CCI Edits Code Validator API API from Optum — 1 operation(s) for cci edits code validator api.
  name: Optum CCI Edits Code Validator API
  phrasing_intents:
  - id: fetchValidCodes
    intent: Check which CCI codes are valid
    question: Which of these CCI codes are valid?
  phrasing_ops: 1
  slug: optum-cci-edits-code-validator-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Clinical Diagnostic Laboratory APIs API from Optum — 1 operation(s) for clinical diagnostic laboratory apis.
  name: Optum Clinical Diagnostic Laboratory APIs API
  phrasing_intents:
  - id: getClinicalDiagnostic
    intent: List clinical diagnostic laboratory codes
    question: What CPT codes and payment amounts are in the clinical diagnostic lab table?
  phrasing_ops: 1
  slug: optum-clinical-diagnostic-laboratory-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The CMS HCC APIs API from Optum — 3 operation(s) for cms hcc apis.
  name: Optum CMS HCC APIs API
  phrasing_intents:
  - id: getDiagnosisCodes
    intent: List diagnosis codes for an HCC code
    question: Which diagnosis codes are linked to a given HCC code?
  - id: getHCCCodes
    intent: List HCC codes for a type
    question: What HCC codes exist for a given type?
  - id: getHCCDiagnosisCodes
    intent: Find HCC codes for a diagnosis code
    question: Which HCC codes apply to a given diagnosis code?
  phrasing_ops: 3
  slug: optum-cms-hcc-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The CMS IOM's Policy APIs API from Optum — 1 operation(s) for cms iom's policy apis.
  name: Optum CMS IOM's Policy APIs API
  phrasing_intents:
  - id: getCMSIOMSPolicies
    intent: Get a CMS IOM policy
    question: What does a specific CMS IOM policy cover?
  phrasing_ops: 1
  slug: optum-cms-iom-s-policy-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The CMS Transmittal APIs API from Optum — 3 operation(s) for cms transmittal apis.
  name: Optum CMS Transmittal APIs API
  phrasing_intents:
  - id: getCMSTransmittal
    intent: Search CMS transmittals
    question: How do I find CMS transmittals for a given CPT or HCPCS code?
  - id: getCMSTransmittalDocument
    intent: Download a CMS transmittal file
    question: How do I download the file for a CMS transmittal?
  - id: getCodeDetailCMSTransmittals
    intent: Get CMS transmittals for a code
    question: What transmittals apply to a given CPT or HCPCS code?
  phrasing_ops: 3
  slug: optum-cms-transmittal-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Code Specific Guidelines APIs API from Optum — 2 operation(s) for code specific guidelines apis.
  name: Optum Code Specific Guidelines APIs API
  phrasing_intents:
  - id: fetchCodeSpecificArticle
    intent: Read one code-specific guideline article
    question: What does a specific code type's guideline article say?
  - id: fetchCodeSpecificArticlesList
    intent: List code-specific guideline articles
    question: Which guideline articles exist for a code type and code?
  phrasing_ops: 2
  slug: optum-code-specific-guidelines-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Compliance APIs API from Optum — 5 operation(s) for compliance apis.
  name: Optum Compliance APIs API
  phrasing_intents:
  - id: getABNForm
    intent: Get an Advance Beneficiary Notice form
    question: Can I generate an ABN form for a patient with their services listed?
  - id: fetchMedicareContractors
    intent: List Medicare contractors
    question: Which Medicare contractors are available for a given contractor type?
  - id: getSourceRationale
    intent: Get the source rationale for a code
    question: What source rationale applies to a given DRG or CPT code?
  - id: getPolicyURL
    intent: Get a policy URL for a contract and policy
    question: Can I get a link to a policy document for a contract?
  - id: getPlaceOfServiceCodes
    intent: List place of service codes
    question: What place of service codes are in use for compliance?
  phrasing_ops: 5
  slug: optum-compliance-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Consumer Code Manager API API from Optum — 1 operation(s) for consumer code manager api.
  name: Optum Consumer Code Manager API
  phrasing_intents:
  - id: consumerInfo
    intent: Look up a consumer code
    question: What does a given consumer code mean for a facility?
  phrasing_ops: 1
  slug: optum-consumer-code-manager-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Cross Coder API API from Optum — 3 operation(s) for cross coder api.
  name: Optum Cross Coder API
  phrasing_intents:
  - id: getCrossCoderDataListI10CM
    intent: Look up HCPCS codes cross-coded to ICD-10-CM
    question: Which ICD-10-CM codes map to a given HCPCS code?
  - id: getCrossCoderDataListI10CMFromCPT
    intent: Look up CPT codes cross-coded to ICD-10-CM
    question: Which ICD-10-CM codes are linked to a CPT code?
  - id: getCrossCoderDataList
    intent: Look up cross-coding table data
    question: What does ICD-10 code X map to on the cross-coding tables?
  phrasing_ops: 3
  slug: optum-cross-coder-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The DME and PEN Fee Schedule APIs API from Optum — 3 operation(s) for dme and pen fee schedule apis.
  name: Optum DME and PEN Fee Schedule APIs API
  phrasing_intents:
  - id: getOutpatientFees
    intent: Get a DME or PEN fee schedule for all states
    question: What is the current fee schedule for DME or PEN across every state?
  - id: getOutpatientFees_1
    intent: Get a DME or PEN fee schedule for one state
    question: What fees apply to DME or PEN services in a single state?
  - id: getZipCodes
    intent: List rural ZIP codes for a state
    question: Which ZIP codes in a state are classified as rural for fee purposes?
  phrasing_ops: 3
  slug: optum-dme-and-pen-fee-schedule-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Document Reference API from Optum — 1 operation(s) for document reference.
  name: Optum Document Reference API
  phrasing_intents:
  - id: getDocumentReference
    intent: Get a prior authorization document reference
    question: How do I get the document reference for a prior authorization?
  phrasing_ops: 1
  slug: optum-document-reference-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: Medical Eligibility
  name: Optum Eligibility API
  phrasing_intents:
  - id: medicalEligibility
    intent: Check a patient's medical eligibility
    question: Is a patient covered for a procedure with their medical plan?
  - id: rawX12
    intent: Send a raw 270 EDI eligibility request
    question: Can I send an unprocessed 270 EDI string and get a 271 back?
  - id: checkEligibility
    intent: Check dental pre-care eligibility
    question: Is a patient eligible for dental treatment before they come in?
  - id: checkEligibility
    intent: Check a member's eligibility before service
    question: Can I check a member's eligibility before they receive care?
  phrasing_ops: 4
  slug: optum-eligibility-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Facility Compliance APIs API from Optum — 12 operation(s) for facility compliance apis.
  name: Optum Facility Compliance APIs API
  phrasing_intents:
  - id: updateClaim
    intent: Update a field on a claim
    question: How do I change a field value on a claim?
  - id: updateClaimLine
    intent: Update a claim line
    question: How do I change a field on a claim line?
  - id: updateClaimDiagnosis
    intent: Update a claim diagnosis
    question: How do I change a diagnosis on a claim?
  - id: submitClaim
    intent: Submit a claim for a compliance scenario
    question: How do I submit a claim for a compliance scenario?
  - id: resetClaim
    intent: Reset a claim to a previous state
    question: How do I reset a claim to an earlier tab state?
  - id: createClaim
    intent: Create a new facility claim
    question: How do I create a new facility claim for a patient's stay?
  - id: createClaimLine
    intent: Add a line to a claim
    question: How do I add a revenue code line to a claim?
  - id: createClaimDiagnosis
    intent: Add a diagnosis to a claim
    question: How do I add a principal diagnosis to a claim?
  phrasing_ops: 12
  slug: optum-facility-compliance-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Health Check API from Optum — 21 operation(s) for health check.
  name: Optum Health Check API
  phrasing_intents:
  - id: getAbmDsrservicehcV1
    intent: Health check the Decision Support API
    question: Is the Decision Support API up?
  - id: healthCheck
    intent: Check the patient auth referral service
    question: Is the patient auth referral submission service working?
  - id: healthCheck
    intent: Check the claim actions service
    question: Is the claim actions service up?
  - id: healthCheck
    intent: Check the claim inquiry service
    question: Is the claim inquiry service responding?
  - id: healthCheck
    intent: Check the document search service
    question: Is the document search API up?
  - id: healthCheck
    intent: Check the eligibility pre-service
    question: Is the eligibility pre-service up?
  - id: healthcheck
    intent: Check the enhanced eligibility workflow
    question: Is the enhanced eligibility workflow up?
  - id: getHealthFormattingRules
    intent: Check the formatting rule engine
    question: Is the formatting rule engine up?
  phrasing_ops: 21
  slug: optum-health-check-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Inquiry API from Optum — 3 operation(s) for inquiry.
  name: Optum Inquiry API
  phrasing_intents:
  - id: postInquiryX12
    intent: Submit an X12 278x215 prior auth inquiry
    question: Can I send a raw X12 278x215 prior authorization inquiry and get a 278 response back?
  - id: postInquiry
    intent: Submit a prior authorization request as JSON
    question: How do I request prior authorization using a JSON payload?
  - id: inquireClaim
    intent: Inquire about a claim's prior authorization status
    question: Has a prior authorization been issued for a claim I'm tracking?
  phrasing_ops: 3
  slug: optum-inquiry-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Medically Unlikely Edits(MUEs) APIs API from Optum — 1 operation(s) for medically unlikely edits(mues) apis.
  name: Optum Medically Unlikely Edits(MUEs) APIs API
  phrasing_intents:
  - id: getMueTableData
    intent: Get Medically Unlikely Edits for a facility
    question: What is the medically unlikely edit (MUE) for a facility code?
  phrasing_ops: 1
  slug: optum-medically-unlikely-edits-mues-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Medicare Carrier Localities API from Optum — 1 operation(s) for medicare carrier localities.
  name: Optum Medicare Carrier Localities API
  phrasing_intents:
  - id: getMedicareCarrierLocalities
    intent: List Medicare carrier localities
    question: Which Medicare carriers cover a given ZIP code?
  phrasing_ops: 1
  slug: optum-medicare-carrier-localities-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Medicare Coverage Policy for part A and Part B APIs API from Optum — 4 operation(s) for medicare coverage policy for part a and part b apis.
  name: Optum Medicare Coverage Policy for part A and Part B APIs API
  phrasing_intents:
  - id: getNCDPolicyList
    intent: Look up National Coverage Determination policies
    question: Does a given CPT code have a National Coverage Determination?
  - id: getLCDPolicyList
    intent: Look up Local Coverage Determination policies
    question: What does a local contractor's LCD policy say about a code?
  - id: getMedicareNCDPolicyList
    intent: List national coverage decisions for a contractor part
    question: What national coverage decisions apply to a Medicare contractor part?
  - id: getMedicareLCDPolicyList
    intent: List local coverage decisions for a contractor part
    question: Which local coverage decisions cover an item for a contractor part?
  phrasing_ops: 4
  slug: optum-medicare-coverage-policy-for-part-a-and-part-b-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Medicare Fee Schedule APIs API from Optum — 10 operation(s) for medicare fee schedule apis.
  name: Optum Medicare Fee Schedule APIs API
  phrasing_intents:
  - id: getPhysicianTime
    intent: Get physician time for a CPT or HCPCS code
    question: How many physician minutes are allowed for a given HCPCS code?
  - id: getStatusCodes
    intent: List MPFS status codes
    question: What do the MPFS status codes mean?
  - id: getPaymentIndicatorList
    intent: List MPFS payment indicators for a rule type
    question: What payment indicators apply to a given medicare rule type?
  - id: fetchPaymentIndicatorAndStatusFees
    intent: Get payment indicators and status fees for a code
    question: Which payment indicators and status apply to a CPT or HCPCS code?
  - id: getRelativeFile
    intent: Get the MPFS relative file content
    question: What does the MPFS relative file contain?
  - id: getGlobalDays
    intent: Get global days for a CPT or HCPCS code
    question: How many global days are assigned to a CPT or HCPCS code?
  - id: fetchMedicareFees
    intent: Get the MPFS fee schedule for a code
    question: What is the Medicare fee for a CPT or HCPCS code in a carrier and locality?
  - id: getHcpcsMedicareReductionGroups
    intent: List MPFS reduction groups for an HCPCS code
    question: Which MPFS reduction groups apply to an HCPCS code?
  phrasing_ops: 10
  slug: optum-medicare-fee-schedule-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Modifier CrossWalk API API from Optum — 2 operation(s) for modifier crosswalk api.
  name: Optum Modifier CrossWalk API
  phrasing_intents:
  - id: printModCodesReport
    intent: Download a modifier code details PDF
    question: How do I get the details of a specific modifier code as a PDF?
  - id: modifierCrosswalk
    intent: Crosswalk a CPT or HCPCS code to modifiers
    question: Which modifiers apply to a CPT or HCPCS code?
  phrasing_ops: 2
  slug: optum-modifier-crosswalk-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The National Drug Code API API from Optum — 1 operation(s) for national drug code api.
  name: Optum National Drug Code API
  phrasing_intents:
  - id: fetchNationalDrugCodeList
    intent: Get national drug code data for a code
    question: What national drug code data is available for a given code?
  phrasing_ops: 1
  slug: optum-national-drug-code-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Not Otherwise Classified (NOC) Drug Pricing APIs API from Optum — 1 operation(s) for not otherwise classified (noc) drug pricing apis.
  name: Optum Not Otherwise Classified (NOC) Drug Pricing APIs API
  phrasing_intents:
  - id: getNocDrugPriceList
    intent: Get the NOC drug pricing list
    question: What is the current pricing for not otherwise classified drugs?
  phrasing_ops: 1
  slug: optum-not-otherwise-classified-noc-drug-pricing-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Policy Lookup APIs API from Optum — 4 operation(s) for policy lookup apis.
  name: Optum Policy Lookup APIs API
  phrasing_intents:
  - id: searchPolicyLookup
    intent: Search CMS common policy lookup
    question: How do I find the CMS common policy lookup for a procedure code?
  - id: fetchRelatedLCDPolicyByPolicyById
    intent: Get LCD articles for a policy
    question: What LCD articles are related to a given LCD policy?
  - id: fetchPolicyByIdValue
    intent: Look up a common policy by type and number
    question: How do I look up a CMS common policy by policy type and number?
  - id: fetchMedicareContractors
    intent: List Medicare contractors
    question: Which Medicare contractors are listed for a given contractor part?
  phrasing_ops: 4
  slug: optum-policy-lookup-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Prometheus API from Optum — 2 operation(s) for prometheus.
  name: Optum Prometheus API
  phrasing_intents:
  - id: postPrometheusCheckjobV1
    intent: Check a Prometheus job's status
    question: Has my Prometheus job finished processing?
  - id: postPrometheusJobsubmissionV1
    intent: Submit a Prometheus job
    question: How do I kick off a Prometheus job for a control file?
  phrasing_ops: 2
  slug: optum-prometheus-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Query Service API from Optum — 1 operation(s) for query service.
  name: Optum Query Service API
  phrasing_intents:
  - id: getAbmDsrservicesearchV1
    intent: Search decision support records for a procedure
    question: Can I get decision support records for a procedure at an organization?
  phrasing_ops: 1
  slug: optum-query-service-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Release Dates API API from Optum — 1 operation(s) for release dates api.
  name: Optum Release Dates API
  phrasing_intents:
  - id: getReleaseDate
    intent: Get a CMS common facility release date
    question: When is a particular CMS common facility release scheduled?
  phrasing_ops: 1
  slug: optum-release-dates-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The State List Fee Schedule APIs API from Optum — 1 operation(s) for state list fee schedule apis.
  name: Optum State List Fee Schedule APIs API
  phrasing_intents:
  - id: getStateList
    intent: List states for a fee schedule
    question: Which states have fee schedules available for a given date?
  phrasing_ops: 1
  slug: optum-state-list-fee-schedule-apis-api
artifact_total: 350
asyncapis:
- description: ''
  name: Optum Webhooks
  slug: optum-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/optum/finops/optum-finops.yml
  title: ''
  type: FinOps
  url: finops/optum-finops.yml
- group: design
  href: https://artifacts.apis.io/optum/rules/optum-rules.yml
  title: ''
  type: Spectral
  url: rules/optum-rules.yml
- group: design
  href: https://artifacts.apis.io/optum/json-ld/optum-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/optum-context.jsonld
- group: design
  href: https://artifacts.apis.io/optum/vocabulary/optum-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/optum-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/optum/lifecycle/optum-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/optum-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/optum/hosts/optum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optum-hosts.yml
- group: build
  href: https://artifacts.apis.io/optum/integrations/optum-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/optum-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/optum/vendors/optum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/optum-vendors.yml
- group: build
  href: https://artifacts.apis.io/optum/packages/optum-packages.yml
  title: ''
  type: SDKs
  url: packages/optum-packages.yml
- group: other
  href: https://artifacts.apis.io/optum/capabilities/optum-capability-edges.yml
  title: Optum Business Capability Map
  type: CapabilityMap
  url: capabilities/optum-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/optum/agentic-access/optum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/optum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/optum/scopes/optum-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/optum-scopes.yml
- group: auth
  href: https://artifacts.apis.io/optum/security/optum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/optum-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.optum.com/vulnerability.html
- group: auth
  href: https://artifacts.apis.io/optum/security/optum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/optum/authentication/optum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optum-authentication.yml
- group: design
  href: https://artifacts.apis.io/optum/conventions/optum-conventions.yml
  title: ''
  type: Conventions
  url: conventions/optum-conventions.yml
- group: design
  href: https://artifacts.apis.io/optum/conformance/optum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optum-conformance.yml
- group: design
  href: https://artifacts.apis.io/optum/lifecycle/optum-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/optum-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/optum/well-known/optum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/optum-well-known.yml
- group: auth
  href: https://artifacts.apis.io/optum/well-known/optum-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/optum-security.txt
- group: agent
  href: https://artifacts.apis.io/optum/llms/optum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optum-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.optum.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.optum.com/apitools/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.optum.com/eligibilityandclaims/reference/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.optum.com/eligibilityandclaims/docs/get-started-with-optum-api
- group: operate
  title: ''
  type: Support
  url: https://community.optum.com/developers/home
- group: start
  title: ''
  type: SignUp
  url: https://marketplace.optum.com/apiservices/api-sandbox-access
- group: start
  title: ''
  type: Sandbox
  url: https://marketplace.optum.com/apiservices/api-sandbox-access
- group: company
  title: ''
  type: Website
  url: https://www.optum.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.optum.com/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optum.com/privacy-policy.html
- group: build
  href: https://artifacts.apis.io/optum/packages/optum-packages.yml
  title: ''
  type: Packages
  url: packages/optum-packages.yml
- group: auth
  title: ''
  type: Compliance
  url: https://business.optum.com/en/federal-government/about-optum-serve/certifications-partnerships.html
- group: design
  href: https://artifacts.apis.io/optum/errors/optum-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/optum-problem-types.yml
- group: design
  href: https://artifacts.apis.io/optum/data-model/optum-data-model.yml
  title: ''
  type: DataModel
  url: data-model/optum-data-model.yml
- group: build
  href: https://artifacts.apis.io/optum/examples/optum-examples.yml
  title: ''
  type: Examples
  url: examples/optum-examples.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.optum.com/
- group: operate
  href: https://artifacts.apis.io/optum/changelog/optum-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/optum-changelog.yml
- group: start
  href: https://artifacts.apis.io/optum/sandbox/optum-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/optum-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/optum/rate-limits/optum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/optum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/optum/plans/optum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/optum-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://marketplace.optum.com/apiservices/api-sandbox-access
- group: design
  href: https://artifacts.apis.io/optum/asyncapi/optum-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/optum-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/optum/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/optum/overlays/optum-servers-and-provenance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optum-servers-and-provenance-overlay.yaml
- group: other
  title: ''
  type: APICatalog
  url: https://developer.optum.com/.well-known/api-catalog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Optum
- group: company
  title: ''
  type: Blog
  url: https://www.optum.com/en/newsroom.html
- group: commercial
  href: https://artifacts.apis.io/optum/terms/optum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/optum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/optum/privacy/optum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/optum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/optum/compliance/optum-compliance.yml
  title: ''
  type: Attestations
  url: compliance/optum-compliance.yml
- group: other
  href: https://artifacts.apis.io/optum/eligibility/optum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/optum-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/optum/ai-preferences/optum-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/optum-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/optum/data-license/optum-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/optum-data-license.yml
coverage:
  checked: '2026-12-03'
  detail: Optum's reimbursement-side contracts (Payer Enrollment Services, ERA enrollment, payments, benefit check) are already in this profile, PES credentials are granted only after a contract with Optum sales, and no Market Access API is published on developer.optum.com, so there was nothing new to add.
  evidence:
  - status: 200
    url: https://developer.optum.com/paymentandreimbursement/reference/payer-enrollment-services-api-overview.md
  - status: 200
    url: https://developer.optum.com/pharmacysolutions/reference
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: 'Optum, part of UnitedHealth Group, is a health services and technology company that operates one of the largest medical, dental and pharmacy networks in the United States and runs the clearinghouse formerly known as Change Healthcare. Its developer platform (developer.optum.com) publishes eight product lines of RESTful JSON, native X12 EDI and HL7 FHIR R4 APIs: eligibility and coverage discovery, professional and institutional claim validation and submission, claim status, ERA/remittance reports, attachments, payer directory and outage feeds, prior authorization in both X12 278 and FHIR Da Vinci PAS/DTR/CRD form, provider access and bulk member match, dental pre-care estimates and claims, pharmacy formatting and submitter services, payer enrollment and document tracking, and Optum Insight Platform data, code-search and analytics services. Every API is secured with an OAuth2 client-credentials JWT bearer token over TLS 1.2+, with a free canned-response sandbox on a separate
  host. Optum also publishes an RFC 9727 API catalog at /.well-known/api-catalog, which is how the 59 OpenAPI documents in this repo were harvested.'
finops:
- has_sources: true
  method: derived
  name: Optum Finops
  primary_unit: ''
  service_category: ''
  slug: optum-finops
  template: true
image: https://www.optum.com/content/dam/optum4/images/logos/optum-logo.svg
json_schemas:
- name: ABNForm
  property_count: 8
  slug: optum-abnform
- name: ApcCalculatorRequest
  property_count: 11
  slug: optum-apc-calculator-request
- name: ApiResponseClientOrderDetailsResponse
  property_count: 4
  slug: optum-api-response-client-order-details-response
- name: ApiResponseClientOrderStatusResponse
  property_count: 4
  slug: optum-api-response-client-order-status-response
- name: ApiResponseProviderParticipationResponse
  property_count: 4
  slug: optum-api-response-provider-participation-response
- name: ApiResponseVendorOrderDetailsResponse
  property_count: 4
  slug: optum-api-response-vendor-order-details-response
- name: ApiResponseVendorOrderStatusResponse
  property_count: 4
  slug: optum-api-response-vendor-order-status-response
- name: AttachmentFile
  property_count: 16
  slug: optum-attachment-file
- name: AttachmentRequest
  property_count: 2
  slug: optum-attachment-request
- name: AttachmentResponse
  property_count: 5
  slug: optum-attachment-response
- name: Attachment
  property_count: 51
  slug: optum-attachment
- name: AuthorizationNoaJSON
  property_count: 9
  slug: optum-authorization-noa-json
- name: AuthorizationResponse
  property_count: 3
  slug: optum-authorization-response
- name: AuthorizationSubmissionJSON
  property_count: 9
  slug: optum-authorization-submission-json
- name: AuthorizationX12Request
  property_count: 3
  slug: optum-authorization-x12-request
- name: BulkMemberMatchRequest
  property_count: 4
  slug: optum-bulk-member-match-request
- name: BulkMemberMatchResponse
  property_count: 4
  slug: optum-bulk-member-match-response
- name: BulkMemberMatchStatusResponse
  property_count: 5
  slug: optum-bulk-member-match-status-response
- name: Cci
  property_count: 2
  slug: optum-cci
- name: Cdi
  property_count: 1
  slug: optum-cdi
- name: CheckJob_Request
  property_count: 1
  slug: optum-check-job-request
- name: CheckJob_Response_Success
  property_count: 9
  slug: optum-check-job-response-success
- name: ClaimPaymentAdviceTransactionResponse
  property_count: 2
  slug: optum-claim-payment-advice-transaction-response
- name: ClaimPreCheckRequest
  property_count: 2
  slug: optum-claim-pre-check-request
- name: ClaimPreCheckResponseWrapper
  property_count: 1
  slug: optum-claim-pre-check-response-wrapper
- name: ClaimResponses
  property_count: 1
  slug: optum-claim-responses
- name: ClaimStatusTransactionResponse
  property_count: 2
  slug: optum-claim-status-transaction-response
- name: ClaimSubmissionInput
  property_count: 2
  slug: optum-claim-submission-input
- name: ClaimSubmissionRequest
  property_count: 18
  slug: optum-claim-submission-request
- name: ClaimSubmissionResponse
  property_count: 4
  slug: optum-claim-submission-response
- name: clientOrderRequest
  property_count: 12
  slug: optum-client-order-request
- name: CMSTransmittal
  property_count: 18
  slug: optum-cmstransmittal
- name: CodeProperties
  property_count: 8
  slug: optum-code-properties
- name: CodeRange
  property_count: 4
  slug: optum-code-range
- name: Code
  property_count: 26
  slug: optum-code
- name: CodingSupportResources
  property_count: 1
  slug: optum-coding-support-resources
- name: ColorCodes
  property_count: 57
  slug: optum-color-codes
- name: CompleteCodeHistory
  property_count: 1
  slug: optum-complete-code-history
- name: ContractorList
  property_count: 1
  slug: optum-contractor-list
- name: ContractorPolicies
  property_count: 1
  slug: optum-contractor-policies
- name: ContractorPolicyDetails
  property_count: 3
  slug: optum-contractor-policy-details
- name: ContractorValue
  property_count: 2
  slug: optum-contractor-value
- name: Contractors
  property_count: 5
  slug: optum-contractors
- name: CoverageDiscoveryTask
  property_count: 11
  slug: optum-coverage-discovery-task
- name: CreateAttachmentResponse
  property_count: 6
  slug: optum-create-attachment-response
- name: CrossCodesRequest
  property_count: 5
  slug: optum-cross-codes-request
- name: DecisionSupportRecord
  property_count: 8
  slug: optum-decision-support-record
- name: DetailedResponse
  property_count: 2
  slug: optum-detailed-response
- name: DeterminationResponse
  property_count: 1
  slug: optum-determination-response
- name: DeterminationX12Request
  property_count: 3
  slug: optum-determination-x12-request
- name: DiagnosisCodeList
  property_count: 6
  slug: optum-diagnosis-code-list
- name: DiscoveryResponse
  property_count: 1
  slug: optum-discovery-response
- name: documentCountRespObj
  property_count: 2
  slug: optum-document-count-resp-obj
- name: DocumentInfo
  property_count: 12
  slug: optum-document-info
- name: DocumentReferenceResponse
  property_count: 6
  slug: optum-document-reference-response
- name: DocumentRetrievalRequest
  property_count: 3
  slug: optum-document-retrieval-request
- name: documentStatusRespObj
  property_count: 2
  slug: optum-document-status-resp-obj
- name: DrgCalculatorRequest
  property_count: 4
  slug: optum-drg-calculator-request
- name: DrgCodeDesc
  property_count: 9
  slug: optum-drg-code-desc
- name: DtrCapabilityStatementResponse
  property_count: 14
  slug: optum-dtr-capability-statement-response
- name: EligibilityPreCheckRequest
  property_count: 2
  slug: optum-eligibility-pre-check-request
- name: EligibilityPreCheckResponseWrapper
  property_count: 1
  slug: optum-eligibility-pre-check-response-wrapper
- name: EligibilityRequest
  property_count: 2
  slug: optum-eligibility-request
- name: EligibilityResponse_2
  property_count: 1
  slug: optum-eligibility-response-2
- name: EligibilityResponse
  property_count: 1
  slug: optum-eligibility-response
- name: EnrollmentRoot
  property_count: 20
  slug: optum-enrollment-root
- name: ExtendedClaimStatusResponse
  property_count: 2
  slug: optum-extended-claim-status-response
- name: FacilityClaimDiag
  property_count: 18
  slug: optum-facility-claim-diag
- name: FacilityClaimLine
  property_count: 9
  slug: optum-facility-claim-line
- name: FacilityClaimResponse
  property_count: 4
  slug: optum-facility-claim-response
- name: FacilityClaim
  property_count: 28
  slug: optum-facility-claim
- name: FacilityClaimUpdate
  property_count: 4
  slug: optum-facility-claim-update
- name: FederalRegAddBHistoryRequest
  property_count: 3
  slug: optum-federal-reg-add-bhistory-request
- name: FieldsResponse
  property_count: 0
  slug: optum-fields-response
- name: fileStatusRespObj
  property_count: 2
  slug: optum-file-status-resp-obj
- name: GetClaimFormatRequest
  property_count: 12
  slug: optum-get-claim-format-request
- name: GetClaimFormatResponse
  property_count: 1
  slug: optum-get-claim-format-response
- name: GraphQLClaimStatusRequest
  property_count: 3
  slug: optum-graph-qlclaim-status-request
- name: GraphQLClaimStatusResponse
  property_count: 2
  slug: optum-graph-qlclaim-status-response
- name: GraphQLRequest
  property_count: 2
  slug: optum-graph-qlrequest
- name: Hcc
  property_count: 6
  slug: optum-hcc
- name: HealthCheck_2
  property_count: 2
  slug: optum-health-check-2
- name: HealthCheckResponse_2
  property_count: 1
  slug: optum-health-check-response-2
- name: HealthCheckResponse
  property_count: 2
  slug: optum-health-check-response
- name: Icd10CmColorCodes
  property_count: 24
  slug: optum-icd10-cm-color-codes
- name: Icd10Mapping
  property_count: 1
  slug: optum-icd10-mapping
- name: Icd10pcsCodeSpecificGuidelines
  property_count: 1
  slug: optum-icd10pcs-code-specific-guidelines
- name: Icd10pcsColorCodes
  property_count: 9
  slug: optum-icd10pcs-color-codes
- name: Icd9Mapping
  property_count: 1
  slug: optum-icd9-mapping
- name: ImageIntelligenceMetadata
  property_count: 5
  slug: optum-image-intelligence-metadata
- name: IncludesExcludesNotes
  property_count: 4
  slug: optum-includes-excludes-notes
- name: IndexSearchResults
  property_count: 1
  slug: optum-index-search-results
- name: InquireRequest
  property_count: 4
  slug: optum-inquire-request
- name: InquireResponse
  property_count: 2
  slug: optum-inquire-response
- name: InquiryJSONRequest
  property_count: 9
  slug: optum-inquiry-jsonrequest
- name: InquiryJSONRequestWithDetermination
  property_count: 11
  slug: optum-inquiry-jsonrequest-with-determination
- name: InquiryResponse
  property_count: 2
  slug: optum-inquiry-response
- name: InquiryX12Request
  property_count: 1
  slug: optum-inquiry-x12-request
- name: InstitutionalClaimsRequest
  property_count: 19
  slug: optum-institutional-claims-request
- name: InstructionalNotes
  property_count: 1
  slug: optum-instructional-notes
- name: Items
  property_count: 1
  slug: optum-items
- name: JobSubmission_Response_Success
  property_count: 4
  slug: optum-job-submission-response-success
- name: JobSummission_Request
  property_count: 1
  slug: optum-job-summission-request
- name: Link
  property_count: 2
  slug: optum-link
- name: MedicalEligibility
  property_count: 11
  slug: optum-medical-eligibility
- name: MetadataResponses
  property_count: 0
  slug: optum-metadata-responses
- name: ModifierDesc
  property_count: 3
  slug: optum-modifier-desc
- name: ModifierProperty
  property_count: 11
  slug: optum-modifier-property
- name: Modifier51Exempt
  property_count: 2
  slug: optum-modifier51-exempt
- name: Modifiers
  property_count: 7
  slug: optum-modifiers
- name: NcpdpFormatRequestData
  property_count: 4
  slug: optum-ncpdp-format-request-data
- name: NCPDPRequestConverterV1Response
  property_count: 2
  slug: optum-ncpdprequest-converter-v1-response
- name: NCPDPResponseConverterV1Response
  property_count: 6
  slug: optum-ncpdpresponse-converter-v1-response
- name: NextQuestionRequest
  property_count: 9
  slug: optum-next-question-request
- name: NextQuestionResponse
  property_count: 8
  slug: optum-next-question-response
- name: NoaResponse
  property_count: 2
  slug: optum-noa-response
- name: NoaX12Request
  property_count: 1
  slug: optum-noa-x12-request
- name: Notification
  property_count: 3
  slug: optum-notification
- name: OperationDefinitionResponse
  property_count: 12
  slug: optum-operation-definition-response
- name: OperationOutcome
  property_count: 2
  slug: optum-operation-outcome
- name: OPPSCrossCode
  property_count: 4
  slug: optum-oppscross-code
- name: OptumPageImplCode
  property_count: 2
  slug: optum-optum-page-impl-code
- name: OptumPageImplColorCodes
  property_count: 2
  slug: optum-optum-page-impl-color-codes
- name: OptumPageImplModifiersPopUpValue
  property_count: 2
  slug: optum-optum-page-impl-modifiers-pop-up-value
- name: OptumSpecialtyArticles
  property_count: 1
  slug: optum-optum-specialty-articles
- name: OrderSignRequest
  property_count: 6
  slug: optum-order-sign-request
- name: OrderSignResponseWrapper
  property_count: 2
  slug: optum-order-sign-response-wrapper
- name: OutageListResponse
  property_count: 4
  slug: optum-outage-list-response
- name: PackageInfo
  property_count: 7
  slug: optum-package-info
- name: PasCapabilityStatementResponse
  property_count: 14
  slug: optum-pas-capability-statement-response
- name: PatientInput
  property_count: 7
  slug: optum-patient-input
- name: Patient
  property_count: 7
  slug: optum-patient
- name: PayerListResponse
  property_count: 4
  slug: optum-payer-list-response
- name: PDFDocument
  property_count: 3
  slug: optum-pdfdocument
- name: PhysicianClaimSourceRationale
  property_count: 8
  slug: optum-physician-claim-source-rationale
- name: PhysicianDocs
  property_count: 1
  slug: optum-physician-docs
- name: PlaceOfServiceValue
  property_count: 2
  slug: optum-place-of-service-value
- name: PlaceOrderRequest
  property_count: 11
  slug: optum-place-order-request
- name: Policies
  property_count: 2
  slug: optum-policies
- name: PolicySearchRequest
  property_count: 7
  slug: optum-policy-search-request
- name: PolicyValue
  property_count: 22
  slug: optum-policy-value
- name: PriorAuthSearchProviderInput
  property_count: 3
  slug: optum-prior-auth-search-provider-input
- name: ProviderInput
  property_count: 9
  slug: optum-provider-input
- name: QPPMipsValue
  property_count: 8
  slug: optum-qppmips-value
- name: QuestionnairePackageRequest
  property_count: 2
  slug: optum-questionnaire-package-request
- name: QuestionnairePackageResponse
  property_count: 2
  slug: optum-questionnaire-package-response
- name: RawX12RequestExtension
  property_count: 2
  slug: optum-raw-x12-request-extension
- name: RawX12Request
  property_count: 1
  slug: optum-raw-x12-request
- name: ReferralSubmitProviderInput
  property_count: 13
  slug: optum-referral-submit-provider-input
- name: ReferralSubmitResponse
  property_count: 9
  slug: optum-referral-submit-response
- name: Regions
  property_count: 1
  slug: optum-regions
- name: ReportContent
  property_count: 2
  slug: optum-report-content
- name: ReportDeleted
  property_count: 2
  slug: optum-report-deleted
- name: Reports
  property_count: 2
  slug: optum-reports
- name: Request
  property_count: 8
  slug: optum-request
- name: Response
  property_count: 4
  slug: optum-response
- name: ResultSummary
  property_count: 6
  slug: optum-result-summary
- name: RevCodeDesc
  property_count: 4
  slug: optum-rev-code-desc
- name: RevenueCodeToProcedure
  property_count: 2
  slug: optum-revenue-code-to-procedure
- name: ServiceInput
  property_count: 5
  slug: optum-service-input
- name: SubmissionResponse
  property_count: 1
  slug: optum-submission-response
- name: SubmissionX12Request
  property_count: 1
  slug: optum-submission-x12-request
- name: SubmitRequest
  property_count: 4
  slug: optum-submit-request
- name: SubmitResponse
  property_count: 2
  slug: optum-submit-response
- name: SubmitterRequest
  property_count: 2
  slug: optum-submitter-request
- name: SubmitterResponse
  property_count: 8
  slug: optum-submitter-response
- name: SupportingDocument
  property_count: 6
  slug: optum-supporting-document
- name: TelecomRequestV1
  property_count: 8
  slug: optum-telecom-request-v1
- name: TermSearchGroups
  property_count: 1
  slug: optum-term-search-groups
- name: TermSearchResults
  property_count: 2
  slug: optum-term-search-results
- name: Transaction
  property_count: 13
  slug: optum-transaction
jsonld:
- class_count: 120
  name: Optum Context
  property_count: 520
  slug: optum-context
layout: provider
modified: '2026-09-16'
name: Optum
nav: Providers
network: true
overview: 'Optum publishes 59 API contracts, indexed on the [APIs.io](https://apis.io/) network as 163 APIs, including Real (Medical) API, Anesthesia Fee APIs API, APC Calculator APIs API, and 160 more. Tagged areas include Company, Healthcare, Health Insurance, Claims, and Eligibility.


  The Optum catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Optum''s developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, sandbox, and 48 more developer resources.'
plans:
- name: Optum Plans Pricing
  plan_count: 0
  slug: optum-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Optum Rate Limits
  slug: optum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Optum API Rules
  rule_count: 58
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 25
  slug: optum-rules
scopes:
- name: Optum Scopes
  scope_count: 7
  slug: optum-scopes
  summary_line: 7 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 69.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.79
      facet: regulatory
      mean: 12.1
      score: 50.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.46
  coverage:
    artifact_dirs: 48
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 73.1
    developer_ergonomics: 65.7
    discoverability: 89.3
    operational_transparency: 57.1
  previous_composite: 69.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 56.6
      derived: 0
      marker_coverage: 0.0
      total: 166
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 50.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/optum/optum-2026-08-07T190817.png
security:
- kind: authentication
  name: Optum Authentication
  slug: optum-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Optum Domain Security
  slug: optum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Optum Vulnerability Disclosure
  slug: optum-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: run-a-dental-pre-care-estimate-and-submit-a-dental-claim
  slug: optum-dental-pre-care-and-claims
  url: https://artifacts.apis.io/optum/skills/optum-dental-pre-care-and-claims.md
- name: run-a-fhir-da-vinci-prior-authorization
  slug: optum-fhir-prior-authorization
  url: https://artifacts.apis.io/optum/skills/optum-fhir-prior-authorization.md
- name: resolve-payers-and-check-connectivity-outages
  slug: optum-resolve-payers-and-outages
  url: https://artifacts.apis.io/optum/skills/optum-resolve-payers-and-outages.md
- name: validate-and-submit-a-professional-or-institutional-claim
  slug: optum-validate-and-submit-a-claim
  url: https://artifacts.apis.io/optum/skills/optum-validate-and-submit-a-claim.md
- name: verify-patient-eligibility-and-benefits
  slug: optum-verify-patient-eligibility
  url: https://artifacts.apis.io/optum/skills/optum-verify-patient-eligibility.md
slug: optum
tags:
- Company
- Healthcare
- Health Insurance
- Claims
- Eligibility
- FHIR
- Interoperability
- Pharmacy
- EDI
- X12
- Payments
- Prior Authorization
- Clearinghouse
- Revenue Cycle
- Dental
- Da Vinci
- Patient Access
- Attachments
- Payer Directory
website: https://www.optum.com/
---
