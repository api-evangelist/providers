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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-11-28'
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
  slug: optum-real-medical-api
- description: Optum's payer-side CMS Interoperability and Patient Access (CMS-9115-F) surface — Patient Access, Provider Directory and Payer-to-Payer exchange for the Optum behavioral and physical health plans. The
  name: Optum Interoperability APIs (CMS Patient Access)
  slug: optum-interoperability-apis-cms-patient-access
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Anesthesia Fee APIs API from Optum — 1 operation(s) for anesthesia fee apis.
  name: Optum Anesthesia Fee APIs API
  slug: optum-anesthesia-fee-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The APC Calculator APIs API from Optum — 1 operation(s) for apc calculator apis.
  name: Optum APC Calculator APIs API
  slug: optum-apc-calculator-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The APC Cross Codes APIs API from Optum — 3 operation(s) for apc cross codes apis.
  name: Optum APC Cross Codes APIs API
  slug: optum-apc-cross-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Application.wadl API from Optum — 2 operation(s) for application.wadl.
  name: Optum Application.wadl API
  slug: optum-application-wadl-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Attachment API from Optum — 11 operation(s) for attachment.
  name: Optum Attachment API
  slug: optum-attachment-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Attachment Document API from Optum — 2 operation(s) for attachment document.
  name: Optum Attachment Document API
  slug: optum-attachment-document-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Attachment Status API from Optum — 2 operation(s) for attachment status.
  name: Optum Attachment Status API
  slug: optum-attachment-status-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Attachment Submission
  name: Optum Attachment Submission API
  slug: optum-attachment-submission-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Authentication API from Optum — 1 operation(s) for authentication.
  name: Optum Authentication API
  slug: optum-authentication-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Authorization (Orchestration) API from Optum — 2 operation(s) for authorization (orchestration).
  name: Optum Authorization (Orchestration) API
  slug: optum-authorization-orchestration-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The CC/MCC Code and Excludes List for I10CM and I9V1 APIs API from Optum — 2 operation(s) for cc/mcc code and excludes list for i10cm and i9v1 apis.
  name: Optum CC/MCC Code and Excludes List for I10CM and I9V1 APIs API
  slug: optum-cc-mcc-code-and-excludes-list-for-i10cm-and-i9v1-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The CDI and Coding Support PDF Information API from Optum — 1 operation(s) for cdi and coding support pdf information.
  name: Optum CDI and Coding Support PDF Information API
  slug: optum-cdi-and-coding-support-pdf-information-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The CDI Information API from Optum — 2 operation(s) for cdi information.
  name: Optum CDI Information API
  slug: optum-cdi-information-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Check Enhanced Dental Eligibility API from Optum — 1 operation(s) for check enhanced dental eligibility.
  name: Optum Check Enhanced Dental Eligibility API
  slug: optum-check-enhanced-dental-eligibility-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim Adjustment Reasons Codes APIs API from Optum — 1 operation(s) for claim adjustment reasons codes apis.
  name: Optum Claim Adjustment Reasons Codes APIs API
  slug: optum-claim-adjustment-reasons-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim API from Optum — 2 operation(s) for claim.
  name: Optum Claim API
  slug: optum-claim-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim Review API from Optum — 1 operation(s) for claim review.
  name: Optum Claim Review API
  slug: optum-claim-review-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Claim Status API
  name: Optum Claim Status API
  slug: optum-claim-status-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim Status API from Optum — 1 operation(s) for claim status.
  name: Optum Claim Status API
  slug: optum-claim-status-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim Status Category Code APIs API from Optum — 1 operation(s) for claim status category code apis.
  name: Optum Claim Status Category Code APIs API
  slug: optum-claim-status-category-code-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Claim Status Code APIs API from Optum — 1 operation(s) for claim status code apis.
  name: Optum Claim Status Code APIs API
  slug: optum-claim-status-code-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ClaimPreCheck API from Optum — 1 operation(s) for claimprecheck.
  name: Optum Claim Pre Check API
  slug: optum-claimprecheck-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Book APIs API from Optum — 2 operation(s) for code book apis.
  name: Optum Code Book APIs API
  slug: optum-code-book-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Fee API from Optum — 4 operation(s) for code fee.
  name: Optum Code Fee API
  slug: optum-code-fee-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code History APIs API from Optum — 1 operation(s) for code history apis.
  name: Optum Code History APIs API
  slug: optum-code-history-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Image APIs API from Optum — 3 operation(s) for code image apis.
  name: Optum Code Image APIs API
  slug: optum-code-image-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Information API from Optum — 15 operation(s) for code information.
  name: Optum Code Information API
  slug: optum-code-information-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Information APIs API from Optum — 9 operation(s) for code information apis.
  name: Optum Code Information APIs API
  slug: optum-code-information-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Code Specific Guidelines API from Optum — 2 operation(s) for code specific guidelines.
  name: Optum Code Specific Guidelines API
  slug: optum-code-specific-guidelines-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Coding Documentation Guideline APIs API from Optum — 2 operation(s) for coding documentation guideline apis.
  name: Optum Coding Documentation Guideline APIs API
  slug: optum-coding-documentation-guideline-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Coding Support API from Optum — 1 operation(s) for coding support.
  name: Optum Coding Support API
  slug: optum-coding-support-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Coding Tips API API from Optum — 2 operation(s) for coding tips api.
  name: Optum Coding Tips API
  slug: optum-coding-tips-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Color Codes API from Optum — 5 operation(s) for color codes.
  name: Optum Color Codes API
  slug: optum-color-codes-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Color codes APIs API from Optum — 23 operation(s) for color codes apis.
  name: Optum Color codes APIs API
  slug: optum-color-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Create and retrieve asynchronous Coverage Discovery tasks. Coverage Discovery paths and add-ons are enabled per customer and are not included automatically. These endpoints support direct submission u
  name: Optum Coverage Discovery API
  slug: optum-coverage-discovery-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Operations for creating and uploading attachments.
  name: Optum Create Attachments API
  slug: optum-create-attachments-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Data File API from Optum — 2 operation(s) for data file.
  name: Optum Data File API
  slug: optum-data-file-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The DecisionSupportRecordService API from Optum — 2 operation(s) for decisionsupportrecordservice.
  name: Optum Decision Support Record Service API
  slug: optum-decisionsupportrecordservice-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Dental Claim Actions API from Optum — 1 operation(s) for dental claim actions.
  name: Optum Dental Claim Actions API
  slug: optum-dental-claim-actions-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Determination API from Optum — 2 operation(s) for determination.
  name: Optum Determination API
  slug: optum-determination-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Device Codes APIs API from Optum — 3 operation(s) for device codes apis.
  name: Optum Device Codes APIs API
  slug: optum-device-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Device Offset Codes Pair APIs API from Optum — 1 operation(s) for device offset codes pair apis.
  name: Optum Device Offset Codes Pair APIs API
  slug: optum-device-offset-codes-pair-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Diagnostic Related Groups (DRG) Indicators APIs API from Optum — 1 operation(s) for diagnostic related groups (drg) indicators apis.
  name: Optum Diagnostic Related Groups (DRG) Indicators APIs API
  slug: optum-diagnostic-related-groups-drg-indicators-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Discovery API from Optum — 1 operation(s) for discovery.
  name: Optum Discovery API
  slug: optum-discovery-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The documentRetrieve API from Optum — 1 operation(s) for documentretrieve.
  name: Optum Document Retrieve API
  slug: optum-documentretrieve-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The DRG Calculator APIs API from Optum — 1 operation(s) for drg calculator apis.
  name: Optum DRG Calculator APIs API
  slug: optum-drg-calculator-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The DRG Codes API from Optum — 1 operation(s) for drg codes.
  name: Optum DRG Codes API
  slug: optum-drg-codes-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The DRG Information APIs API from Optum — 6 operation(s) for drg information apis.
  name: Optum DRG Information APIs API
  slug: optum-drg-information-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The DtrCapabilityStatement API from Optum — 1 operation(s) for dtrcapabilitystatement.
  name: Optum Dtr Capability Statement API
  slug: optum-dtrcapabilitystatement-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Submit new real-time eligibility transactions. These endpoints accept either a normalized JSON request or a JSON request body with `x12` set to the X12 270 payload, and return a normalized JSON eligib
  name: Optum Eligibility Requests API
  slug: optum-eligibility-requests-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Retrieve previously processed real-time eligibility transactions. Use these endpoints to list transactions, filter by status, date range, patient details, or correlation metadata, and fetch a single t
  name: Optum Eligibility Transactions API
  slug: optum-eligibility-transactions-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: ERA Enrollment API
  name: Optum ERA Enrollment API
  slug: optum-era-enrollment-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Exports API from Optum — 1 operation(s) for exports.
  name: Optum Exports API
  slug: optum-exports-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Federal Register Addendum B API API from Optum — 1 operation(s) for federal register addendum b api.
  name: Optum Federal Register Addendum B API
  slug: optum-federal-register-addendum-b-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Federal Register Addendum B History API API from Optum — 1 operation(s) for federal register addendum b history api.
  name: Optum Federal Register Addendum B History API
  slug: optum-federal-register-addendum-b-history-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Fields API from Optum — 1 operation(s) for fields.
  name: Optum Fields API
  slug: optum-fields-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Filter dictionary terms from a given string
  name: Optum Filter Dictionary Terms API
  slug: optum-filter-dictionary-terms-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Future Codes APIs API from Optum — 1 operation(s) for future codes apis.
  name: Optum Future Codes APIs API
  slug: optum-future-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The GetDocCounts API from Optum — 1 operation(s) for getdoccounts.
  name: Optum Get Doc Counts API
  slug: optum-getdoccounts-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The GetDocumentStatus API from Optum — 1 operation(s) for getdocumentstatus.
  name: Optum Get Document Status API
  slug: optum-getdocumentstatus-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The GetFileStatus API from Optum — 1 operation(s) for getfilestatus.
  name: Optum Get File Status API
  slug: optum-getfilestatus-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The GetListofDocStatus API from Optum — 1 operation(s) for getlistofdocstatus.
  name: Optum Get Listof Doc Status API
  slug: optum-getlistofdocstatus-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The GetListOfFileStatus API from Optum — 1 operation(s) for getlistoffilestatus.
  name: Optum Get List Of File Status API
  slug: optum-getlistoffilestatus-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The HCC Information API from Optum — 4 operation(s) for hcc information.
  name: Optum HCC Information API
  slug: optum-hcc-information-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The HCPCS Table of Drugs API API from Optum — 1 operation(s) for hcpcs table of drugs api.
  name: Optum HCPCS Table of Drugs API
  slug: optum-hcpcs-table-of-drugs-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Health Care Decision Reason API API from Optum — 1 operation(s) for health care decision reason api.
  name: Optum Health Care Decision Reason API
  slug: optum-health-care-decision-reason-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The I-OCE Edits APIs API from Optum — 4 operation(s) for i-oce edits apis.
  name: Optum I-OCE Edits APIs API
  slug: optum-i-oce-edits-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The I10PCS Code Builder APIs API from Optum — 3 operation(s) for i10pcs code builder apis.
  name: Optum I10PCS Code Builder APIs API
  slug: optum-i10pcs-code-builder-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ICD10 Mapping API from Optum — 1 operation(s) for icd10 mapping.
  name: Optum ICD10 Mapping API
  slug: optum-icd10-mapping-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ICD9 Mapping API from Optum — 1 operation(s) for icd9 mapping.
  name: Optum ICD9 Mapping API
  slug: optum-icd9-mapping-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Operations for enabling Image Intelligence for attachments.
  name: Optum Image Intelligence API
  slug: optum-image-intelligence-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Institutional Claims
  name: Optum Institutional Claims API
  slug: optum-institutional-claims-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The LCD API from Optum — 4 operation(s) for lcd.
  name: Optum LCD API
  slug: optum-lcd-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Mapping APIs API from Optum — 4 operation(s) for mapping apis.
  name: Optum Mapping APIs API
  slug: optum-mapping-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The MCE Associated ICD10 APIs API from Optum — 3 operation(s) for mce associated icd10 apis.
  name: Optum MCE Associated ICD10 APIs API
  slug: optum-mce-associated-icd10-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The MCE Associated ICD9 APIs API from Optum — 1 operation(s) for mce associated icd9 apis.
  name: Optum MCE Associated ICD9 APIs API
  slug: optum-mce-associated-icd9-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The MCE Edits ICD9 and ICD10 API API from Optum — 3 operation(s) for mce edits icd9 and icd10 api.
  name: Optum MCE Edits ICD9 and ICD10 API
  slug: optum-mce-edits-icd9-and-icd10-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The MDC Optimizing Tips APIs API from Optum — 2 operation(s) for mdc optimizing tips apis.
  name: Optum MDC Optimizing Tips APIs API
  slug: optum-mdc-optimizing-tips-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Medicare Policy API from Optum — 3 operation(s) for medicare policy.
  name: Optum Medicare Policy API
  slug: optum-medicare-policy-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Merck Manual API API from Optum — 2 operation(s) for merck manual api.
  name: Optum Merck Manual API
  slug: optum-merck-manual-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Modifiers API from Optum — 5 operation(s) for modifiers.
  name: Optum Modifiers API
  slug: optum-modifiers-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Modifiers APIs API from Optum — 6 operation(s) for modifiers apis.
  name: Optum Modifiers APIs API
  slug: optum-modifiers-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The MPFS National Payment Table Facility APIs API from Optum — 1 operation(s) for mpfs national payment table facility apis.
  name: Optum MPFS National Payment Table Facility APIs API
  slug: optum-mpfs-national-payment-table-facility-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The National Charge Data API API from Optum — 1 operation(s) for national charge data api.
  name: Optum National Charge Data API
  slug: optum-national-charge-data-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The NextQuestion API from Optum — 1 operation(s) for nextquestion.
  name: Optum Next Question API
  slug: optum-nextquestion-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Noa API from Optum — 2 operation(s) for noa.
  name: Optum Noa API
  slug: optum-noa-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Notes Information APIs API from Optum — 6 operation(s) for notes information apis.
  name: Optum Notes Information APIs API
  slug: optum-notes-information-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Oihub API from Optum — 1 operation(s) for oihub.
  name: Optum Oihub API
  slug: optum-oihub-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The OperationDefinition API from Optum — 1 operation(s) for operationdefinition.
  name: Optum Operation Definition API
  slug: optum-operationdefinition-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Opps Cross Codes API API from Optum — 1 operation(s) for opps cross codes api.
  name: Optum Opps Cross Codes API
  slug: optum-opps-cross-codes-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The OPPS CrossCode Code API from Optum — 1 operation(s) for opps crosscode code.
  name: Optum OPPS CrossCode Code API
  slug: optum-opps-crosscode-code-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The OPSI Codes APIs API from Optum — 3 operation(s) for opsi codes apis.
  name: Optum OPSI Codes APIs API
  slug: optum-opsi-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Optum Specialty Articles API from Optum — 1 operation(s) for optum specialty articles.
  name: Optum Specialty Articles API
  slug: optum-optum-specialty-articles-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Order Management API from Optum — 10 operation(s) for order management.
  name: Optum Order Management API
  slug: optum-order-management-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The OrderSign API from Optum — 1 operation(s) for ordersign.
  name: Optum Order Sign API
  slug: optum-ordersign-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Outages API from Optum — 1 operation(s) for outages.
  name: Optum Outages API
  slug: optum-outages-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The PasCapabilityStatement API from Optum — 1 operation(s) for pascapabilitystatement.
  name: Optum Pas Capability Statement API
  slug: optum-pascapabilitystatement-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Payers API from Optum — 1 operation(s) for payers.
  name: Optum Payers API
  slug: optum-payers-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: API to process Payersheet information
  name: Optum Payersheet API
  slug: optum-payersheet-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Payments API from Optum — 2 operation(s) for payments.
  name: Optum Payments API
  slug: optum-payments-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The prepaydme API from Optum — 1 operation(s) for prepaydme.
  name: Optum Prepaydme API
  slug: optum-prepaydme-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The prepaylab API from Optum — 1 operation(s) for prepaylab.
  name: Optum Prepaylab API
  slug: optum-prepaylab-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Print Code Detail Summary API API from Optum — 1 operation(s) for print code detail summary api.
  name: Optum Print Code Detail Summary API
  slug: optum-print-code-detail-summary-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The prior auth api API from Optum — 1 operation(s) for prior auth api.
  name: Optum prior auth API
  slug: optum-prior-auth-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Professional Claims
  name: Optum Professional Claims API
  slug: optum-professional-claims-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Provider Lookup APIs API from Optum — 1 operation(s) for provider lookup apis.
  name: Optum Provider Lookup APIs API
  slug: optum-provider-lookup-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Provider Participation List API from Optum — 1 operation(s) for provider participation list.
  name: Optum Provider Participation List API
  slug: optum-provider-participation-list-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ProviderAccessBulkMemberMatch API from Optum — 1 operation(s) for provideraccessbulkmembermatch.
  name: Optum Provider Access Bulk Member Match API
  slug: optum-provideraccessbulkmembermatch-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ProviderAccessBulkMemberMatchStatus API from Optum — 1 operation(s) for provideraccessbulkmembermatchstatus.
  name: Optum Provider Access Bulk Member Match Status API
  slug: optum-provideraccessbulkmembermatchstatus-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ProviderAccessDaVinciExport API from Optum — 1 operation(s) for provideraccessdavinciexport.
  name: Optum Provider Access Da Vinci Export API
  slug: optum-provideraccessdavinciexport-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The ProviderAccessDaVinciExportDownload API from Optum — 1 operation(s) for provideraccessdavinciexportdownload.
  name: Optum Provider Access Da Vinci Export Download API
  slug: optum-provideraccessdavinciexportdownload-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The QPP MIPS APIs API from Optum — 4 operation(s) for qpp mips apis.
  name: Optum QPP MIPS APIs API
  slug: optum-qpp-mips-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The QuestionnairePackage API from Optum — 1 operation(s) for questionnairepackage.
  name: Optum Questionnaire Package API
  slug: optum-questionnairepackage-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Reference Code API from Optum — 6 operation(s) for reference code.
  name: Optum Reference Code API
  slug: optum-reference-code-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Remittance Advice Remark Codes APIs API from Optum — 1 operation(s) for remittance advice remark codes apis.
  name: Optum Remittance Advice Remark Codes APIs API
  slug: optum-remittance-advice-remark-codes-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Report API from Optum — 3 operation(s) for report.
  name: Optum Report API
  slug: optum-report-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Reports API from Optum — 1 operation(s) for reports.
  name: Optum Reports API
  slug: optum-reports-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Revenue Code API from Optum — 4 operation(s) for revenue code.
  name: Optum Revenue Code API
  slug: optum-revenue-code-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Revenue Codes API API from Optum — 4 operation(s) for revenue codes api.
  name: Optum Revenue Codes API
  slug: optum-revenue-codes-api-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: Operations for retrieving attachments for review.
  name: Optum Review Attachments API
  slug: optum-review-attachments-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Roster Management API from Optum — 1 operation(s) for roster management.
  name: Optum Roster Management API
  slug: optum-roster-management-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Submission API from Optum — 2 operation(s) for submission.
  name: Optum Submission API
  slug: optum-submission-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Submit API from Optum — 1 operation(s) for submit.
  name: Optum Submit API
  slug: optum-submit-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The SubmitAttachment API from Optum — 1 operation(s) for submitattachment.
  name: Optum Submit Attachment API
  slug: optum-submitattachment-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The submitter-api-request-http-controller API from Optum — 1 operation(s) for submitter-api-request-http-controller.
  name: Optum Submitter API Request HTTP Controller API
  slug: optum-submitter-api-request-http-controller-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Supporting Documentation APIs API from Optum — 2 operation(s) for supporting documentation apis.
  name: Optum Supporting Documentation APIs API
  slug: optum-supporting-documentation-apis-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: API to format details received in a request
  name: Optum Telecom Format API
  slug: optum-telecom-format-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Type of Bill I/OCE Edit OPPS API from Optum — 2 operation(s) for type of bill i/oce edit opps.
  name: Optum Type of Bill I/OCE Edit OPPS API
  slug: optum-type-of-bill-i-oce-edit-opps-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The UB04 Code Lists API from Optum — 1 operation(s) for ub04 code lists.
  name: Optum UB04 Code Lists API
  slug: optum-ub04-code-lists-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: ODX V3 Ingestion Service API for processing XDR Request in P&R request with HL7 V3 payload
  name: Optum V3 Ingestion API
  slug: optum-v3-ingestion-api
- baseURL: https://apigw.optum.com/medicalnetwork/
  baseurl_source: declared
  description: The Wage Index API API from Optum — 1 operation(s) for wage index api.
  name: Optum Wage Index API
  slug: optum-wage-index-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Ambulance Fee Schedule APIs API from Optum — 2 operation(s) for ambulance fee schedule apis.
  name: Optum Ambulance Fee Schedule APIs API
  slug: optum-ambulance-fee-schedule-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Average Sales Price APIs API from Optum — 1 operation(s) for average sales price apis.
  name: Optum Average Sales Price APIs API
  slug: optum-average-sales-price-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The CCI Edits APIs API from Optum — 10 operation(s) for cci edits apis.
  name: Optum CCI Edits APIs API
  slug: optum-cci-edits-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The CCI Edits Code Validator API API from Optum — 1 operation(s) for cci edits code validator api.
  name: Optum CCI Edits Code Validator API
  slug: optum-cci-edits-code-validator-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Clinical Diagnostic Laboratory APIs API from Optum — 1 operation(s) for clinical diagnostic laboratory apis.
  name: Optum Clinical Diagnostic Laboratory APIs API
  slug: optum-clinical-diagnostic-laboratory-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The CMS HCC APIs API from Optum — 3 operation(s) for cms hcc apis.
  name: Optum CMS HCC APIs API
  slug: optum-cms-hcc-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The CMS IOM's Policy APIs API from Optum — 1 operation(s) for cms iom's policy apis.
  name: Optum CMS IOM's Policy APIs API
  slug: optum-cms-iom-s-policy-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The CMS Transmittal APIs API from Optum — 3 operation(s) for cms transmittal apis.
  name: Optum CMS Transmittal APIs API
  slug: optum-cms-transmittal-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Code Specific Guidelines APIs API from Optum — 2 operation(s) for code specific guidelines apis.
  name: Optum Code Specific Guidelines APIs API
  slug: optum-code-specific-guidelines-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Compliance APIs API from Optum — 5 operation(s) for compliance apis.
  name: Optum Compliance APIs API
  slug: optum-compliance-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Consumer Code Manager API API from Optum — 1 operation(s) for consumer code manager api.
  name: Optum Consumer Code Manager API
  slug: optum-consumer-code-manager-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Cross Coder API API from Optum — 3 operation(s) for cross coder api.
  name: Optum Cross Coder API
  slug: optum-cross-coder-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The DME and PEN Fee Schedule APIs API from Optum — 3 operation(s) for dme and pen fee schedule apis.
  name: Optum DME and PEN Fee Schedule APIs API
  slug: optum-dme-and-pen-fee-schedule-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Document Reference API from Optum — 1 operation(s) for document reference.
  name: Optum Document Reference API
  slug: optum-document-reference-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: Medical Eligibility
  name: Optum Eligibility API
  slug: optum-eligibility-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Facility Compliance APIs API from Optum — 12 operation(s) for facility compliance apis.
  name: Optum Facility Compliance APIs API
  slug: optum-facility-compliance-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Health Check API from Optum — 21 operation(s) for health check.
  name: Optum Health Check API
  slug: optum-health-check-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Inquiry API from Optum — 3 operation(s) for inquiry.
  name: Optum Inquiry API
  slug: optum-inquiry-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Medically Unlikely Edits(MUEs) APIs API from Optum — 1 operation(s) for medically unlikely edits(mues) apis.
  name: Optum Medically Unlikely Edits(MUEs) APIs API
  slug: optum-medically-unlikely-edits-mues-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Medicare Carrier Localities API from Optum — 1 operation(s) for medicare carrier localities.
  name: Optum Medicare Carrier Localities API
  slug: optum-medicare-carrier-localities-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Medicare Coverage Policy for part A and Part B APIs API from Optum — 4 operation(s) for medicare coverage policy for part a and part b apis.
  name: Optum Medicare Coverage Policy for part A and Part B APIs API
  slug: optum-medicare-coverage-policy-for-part-a-and-part-b-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Medicare Fee Schedule APIs API from Optum — 10 operation(s) for medicare fee schedule apis.
  name: Optum Medicare Fee Schedule APIs API
  slug: optum-medicare-fee-schedule-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Modifier CrossWalk API API from Optum — 2 operation(s) for modifier crosswalk api.
  name: Optum Modifier CrossWalk API
  slug: optum-modifier-crosswalk-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The National Drug Code API API from Optum — 1 operation(s) for national drug code api.
  name: Optum National Drug Code API
  slug: optum-national-drug-code-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Not Otherwise Classified (NOC) Drug Pricing APIs API from Optum — 1 operation(s) for not otherwise classified (noc) drug pricing apis.
  name: Optum Not Otherwise Classified (NOC) Drug Pricing APIs API
  slug: optum-not-otherwise-classified-noc-drug-pricing-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Policy Lookup APIs API from Optum — 4 operation(s) for policy lookup apis.
  name: Optum Policy Lookup APIs API
  slug: optum-policy-lookup-apis-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Prometheus API from Optum — 2 operation(s) for prometheus.
  name: Optum Prometheus API
  slug: optum-prometheus-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Query Service API from Optum — 1 operation(s) for query service.
  name: Optum Query Service API
  slug: optum-query-service-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The Release Dates API API from Optum — 1 operation(s) for release dates api.
  name: Optum Release Dates API
  slug: optum-release-dates-api-api
- baseURL: https://apigw.optum.com/oihub/
  baseurl_source: declared
  description: The State List Fee Schedule APIs API from Optum — 1 operation(s) for state list fee schedule apis.
  name: Optum State List Fee Schedule APIs API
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
  title: ''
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
  checked: '2026-11-09'
  detail: Developer portal pages return HTML without OpenAPI or other machine-readable contracts.
  evidence:
  - status: 200
    url: https://developer.optum.com/eligibilityandclaims/reference/api-overview
  reason: no-machine-readable-spec
  state: unreadable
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
random_paper: 19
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
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.03
      facet: regulatory
      mean: 12.1
      score: 52.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.85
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
    contract_quality: 72.4
    developer_ergonomics: 67.3
    discoverability: 89.3
    operational_transparency: 57.1
  previous_composite: 69.8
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
    score: 52.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
- name: run-a-fhir-da-vinci-prior-authorization
  slug: optum-fhir-prior-authorization
- name: resolve-payers-and-check-connectivity-outages
  slug: optum-resolve-payers-and-outages
- name: validate-and-submit-a-professional-or-institutional-claim
  slug: optum-validate-and-submit-a-claim
- name: verify-patient-eligibility-and-benefits
  slug: optum-verify-patient-eligibility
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
