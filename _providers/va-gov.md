---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: na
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Department of Veterans Affairs (VA Lighthouse) Agentic Access
  operation_count: 107
  slug: va-gov-agentic-access
  summary_line: 107 operations · 41 acting
api_count: 22
apis:
- description: Composite of the three AMA decision-review filing endpoints — Higher-Level Review (HLR), Supplemental Claim (SC), and Notice of Disagreement (Board Appeal / NOD) — for submitting and tracking decision
  name: Decision Reviews API
  slug: decision-reviews-api
- description: School Certifying Officials (SCOs) and education benefit administrators read and submit GI Bill / Post-9/11 education benefit enrollment data — VA Form 22-1999 enrollment certifications — on behalf of
  name: Education Benefits API
  slug: education-benefits-api
- description: Provides lenders and servicers the digital surface for the VA Home Loan Guaranty program — eligibility, appraisals, loan setup, and certificate-of-eligibility (COE) operations. Companion APIs handle L
  name: Loan Guaranty API
  slug: loan-guaranty-api
- description: Lets VA Loan Guaranty servicers remit funding-fee, late, and other Loan Guaranty payments to VA electronically instead of through legacy paper-based remittance. Client credentials only; sandbox availa
  name: Guaranty Remittance API
  slug: guaranty-remittance-api
- description: Insurance-coordination API for VA's Consolidated Patient Account Center (CPAC) — submit and update third-party health insurance coverage on a Veteran's record so VA can correctly bill private insurers
  name: Health Care Costs Coverage API
  slug: health-care-costs-coverage-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: Allows authenticated and authorized users to file a 5103 Notice Response on a claim.
  name: VA Lighthouse 5103 Waiver API
  phrasing_intents:
  - id: POST:/veterans/{veteranId}/claims/{id}/5103
    intent: Submit an evidence waiver 5103
    question: How do I waive the need to submit certain evidence for a claim?
  phrasing_ops: 1
  slug: va-gov-5103-waiver-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The ACA Coverage API from VA Lighthouse — 1 operation(s) for aca coverage.
  name: VA Lighthouse ACA Coverage API
  phrasing_intents:
  - id: POST:/restricted/aca_coverage
    intent: Check a Veteran's ACA minimum essential coverage
    question: Is a Veteran enrolled in minimum essential coverage for a date range?
  phrasing_ops: 1
  slug: va-gov-aca-coverage-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: Address Standardization and Validation endpoints
  name: VA Lighthouse AddressValidation-v3 API
  phrasing_intents:
  - id: POST:/validate
    intent: Validate and standardize a US address
    question: Is this US address valid and deliverable?
  - id: POST:/candidate
    intent: Find possible matches for a fuzzy address
    question: What if the address I entered isn't found?
  - id: GET:/locality
    intent: Look up the city and state for a zip code
    question: Which city and state does a zip code belong to?
  phrasing_ops: 3
  slug: va-gov-addressvalidation-v3-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Appealable Issues API from VA Lighthouse — 1 operation(s) for appealable issues.
  name: VA Lighthouse Appealable Issues API
  phrasing_intents:
  - id: GET:/appealable-issues/{decisionReviewType}
    intent: List appealable issues for a claimant
    question: Which issues on a claim can still be appealed?
  phrasing_ops: 1
  slug: va-gov-appealable-issues-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: Caseflow appeals status API
  name: VA Lighthouse Appeals Status API
  phrasing_intents:
  - id: GET:/appeals
    intent: Get a Veteran's appeal statuses
    question: What is the status of every appeal a Veteran has filed?
  phrasing_ops: 1
  slug: va-gov-appeals-status-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: Allows authenticated and authorized users to access claims data for a single claim by ID, or for all claims based on claimant data. No data is returned if the user is not authenticated and authorized.
  name: VA Lighthouse Claims API
  phrasing_intents:
  - id: GET:/claims
    intent: List all claims for a veteran
    question: What benefits claims does a veteran have on file?
  - id: GET:/claims/{id}
    intent: Get one benefits claim
    question: What is the status of a specific claim?
  - id: GET:/veterans/{veteranId}/claims
    intent: List a veteran's claims
    question: Which claims does a particular veteran have?
  - id: GET:/veterans/{veteranId}/claims/{id}
    intent: Get a veteran's claim
    question: Can I fetch one claim for a veteran by veteran ID?
  phrasing_ops: 4
  slug: va-gov-claims-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Used for 526 claims.
  name: VA Lighthouse Disability API
  phrasing_intents:
  - id: GET:/forms/526
    intent: Get the 526 form schema
    question: What validations does the VA 526 form submission require?
  - id: POST:/forms/526
    intent: Submit a 526 disability compensation claim
    question: How do I file a VA disability compensation claim online?
  - id: PUT:/forms/526/{id}
    intent: Upload a signed 526 PDF
    question: How do I upload a signed 526 PDF to establish an original claim?
  - id: POST:/forms/526/validate
    intent: Validate a 526 submission
    question: Can I test a 526 submission against the schema before sending it?
  - id: POST:/forms/526/{id}/attachments
    intent: Attach supporting documents to a 526 claim
    question: How do I attach medical records to a 526 claim?
  phrasing_ops: 5
  slug: va-gov-disability-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: Allows authenticated and authorized users to automatically establish a Disability Compensation Claim (21-526EZ) in VBMS
  name: VA Lighthouse Disability Compensation Claims API
  phrasing_intents:
  - id: POST:/veterans/{veteranId}/526/synchronous
    intent: File a disability compensation claim in VBMS
    question: How do I file a VA Form 21-526EZ disability compensation claim and get a VBMS claim number right away?
  - id: POST:/veterans/{veteranId}/526/validate
    intent: Validate a 526 claim submission
    question: Can I check a 526EZ submission for errors before filing it?
  - id: POST:/veterans/{veteranId}/526/generatePDF/minimum-validations
    intent: Generate a 526EZ PDF with minimum validations
    question: Can I get a filled 526EZ form as a PDF without auto-establishing the claim?
  phrasing_ops: 3
  slug: va-gov-disability-compensation-claims-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Disability Rating API from VA Lighthouse — 4 operation(s) for disability rating.
  name: VA Lighthouse Disability Rating API
  phrasing_intents:
  - id: GET:/disability_rating
    intent: Get a Veteran's VA disability ratings
    question: What disability ratings does the VA have on file for a Veteran?
  - id: POST:/disability_rating
    intent: Search VA disability ratings by name and address
    question: How do I find a Veteran's VA disability ratings using their name, address and DOB?
  - id: POST:/restricted/disability_rating
    intent: Search VA disability ratings by SSN
    question: How do I find a Veteran's VA disability ratings using their Social Security number?
  - id: GET:/summary/disability_rating
    intent: Get a Veteran's VA disability ratings summary
    question: Can I get a quick summary of a Veteran's VA disability ratings?
  - id: POST:/summary/disability_rating
    intent: Search VA disability ratings summary by name and address
    question: How do I get a summary of a Veteran's VA disability ratings using their name and address?
  - id: POST:/restricted/summary/disability_rating
    intent: Search VA disability ratings summary by SSN
    question: How do I get a summary of a Veteran's VA disability ratings using their SSN?
  phrasing_ops: 6
  slug: va-gov-disability-rating-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Documents Service API from VA Lighthouse — 9 operation(s) for documents service.
  name: VA Lighthouse Documents Service API
  phrasing_intents:
  - id: POST:/uploads/status
    intent: Check upload status of several claim documents
    question: How do I check the processing status of multiple disability claim document uploads at once?
  - id: POST:/participant/documents/search
    intent: List documents in a participant's VBMS eFolder
    question: What documents are in a Veteran's VBMS eFolder?
  - id: POST:/participant/documents/download
    intent: Download a VBMS document by ID
    question: How do I download the full content of a VBMS document?
  - id: POST:/documents
    intent: Upload a file to a Veteran's VBMS eFolder
    question: How do I upload a supporting document to a Veteran's VBMS eFolder?
  - id: POST:/documents/validate/claimant
    intent: Validate a claimant's upload rights
    question: Can I check whether a claimant is allowed to upload a document before I send it?
  - id: POST:/documents/search
    intent: List evidence documents for a claim
    question: Which evidence documents are on file for a claim?
  - id: POST:/claim-letters/search
    intent: Find claim letters to download
    question: Which claims evidence letters can I download?
  - id: POST:/claim-letters/download
    intent: Download a claim letter
    question: How do I download a claims evidence letter as a PDF?
  phrasing_ops: 9
  slug: va-gov-documents-service-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Enrolled Benefits API from VA Lighthouse — 1 operation(s) for enrolled benefits.
  name: VA Lighthouse Enrolled Benefits API
  phrasing_intents:
  - id: GET:/enrolled_benefits
    intent: List a Veteran's enrolled benefits
    question: Which VA benefits is a Veteran currently enrolled in?
  - id: POST:/enrolled_benefits
    intent: Find a Veteran's enrolled benefits by demographics
    question: How do I find a Veteran's enrolled benefits when I only have their name, DOB and address?
  phrasing_ops: 2
  slug: va-gov-enrolled-benefits-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: VA Facilities API
  name: VA Lighthouse Facilities API
  phrasing_intents:
  - id: GET:/facilities/all
    intent: Download all VA facilities as GeoJSON or CSV
    question: How do I get every VA facility in one GeoJSON file?
  - id: GET:/facilities
    intent: Find VA facilities near a location
    question: Which VA facilities are closest to a zip code?
  - id: GET:/facilities/{id}
    intent: Get one VA facility by ID
    question: How do I look up a single VA facility by its ID?
  - id: GET:/ids
    intent: List all VA facility IDs
    question: How do I get just the IDs of all VA facilities?
  - id: GET:/nearby
    intent: Find VA facilities within a drive time
    question: How far are VA hospitals from my ZIP code by car?
  - id: GET:/facilities/{facilityId}
    intent: Get a VA facility by ID
    question: What are the details of a particular VA facility?
  - id: GET:/facilities/{facilityId}/services/{serviceId}
    intent: Get one service at a VA facility
    question: How do I check whether a VA facility offers a specific service?
  - id: GET:/facilities/{facilityId}/services
    intent: List services at a VA facility
    question: Which services does a VA facility offer?
  phrasing_ops: 8
  slug: va-gov-facilities-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Flashes API from VA Lighthouse — 1 operation(s) for flashes.
  name: VA Lighthouse Flashes API
  phrasing_intents:
  - id: GET:/flashes
    intent: Get a Veteran's benefit flashes
    question: Does this Veteran have Agent Orange exposure or Gulf War PACT eligibility flashes?
  - id: POST:/flashes
    intent: Find a Veteran by demographics and get their flashes
    question: Can I find a Veteran by name, birth date and address and see their flashes?
  phrasing_ops: 2
  slug: va-gov-flashes-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Forms API from VA Lighthouse — 2 operation(s) for forms.
  name: VA Lighthouse Forms API
  phrasing_intents:
  - id: GET:/forms
    intent: List VA forms
    question: Which VA forms are available?
  - id: GET:/forms/{form_name}
    intent: Get a VA form and its revision history
    question: What is the revision history of a VA form?
  phrasing_ops: 2
  slug: va-gov-forms-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Used for 0966 submissions.
  name: VA Lighthouse Intent to File API
  phrasing_intents:
  - id: GET:/forms/0966
    intent: Get the 0966 form schema
    question: What does the 0966 form schema look like?
  - id: POST:/forms/0966
    intent: Submit an intent to file Form 0966
    question: How do I file an intent to claim disability compensation with Form 0966?
  - id: GET:/forms/0966/active
    intent: Get the last active 0966 submission
    question: What was the last active 0966 submission for a veteran?
  - id: POST:/forms/0966/validate
    intent: Validate a 0966 intent to file submission
    question: Can I test a Form 0966 submission before actually filing it?
  - id: GET:/veterans/{veteranId}/intent-to-file/{type}
    intent: Get a veteran's active intent to file
    question: Has a veteran already filed an intent to file for a benefit type?
  - id: POST:/veterans/{veteranId}/intent-to-file
    intent: Submit a veteran's intent to file
    question: How do I file an intent to claim disability compensation for a veteran?
  - id: POST:/veterans/{veteranId}/intent-to-file/validate
    intent: Validate a veteran's intent to file
    question: Can I check a veteran's intent to file submission for errors before filing?
  phrasing_ops: 7
  slug: va-gov-intent-to-file-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The JWS Validation API from VA Lighthouse — 1 operation(s) for jws validation.
  name: VA Lighthouse JWS Validation API
  phrasing_intents:
  - id: GET:/keys
    intent: Get public keys for token signature verification
    question: Where do I get the public keys to verify Veteran Verification API tokens?
  phrasing_ops: 1
  slug: va-gov-jws-validation-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Legacy Appeals API from VA Lighthouse — 1 operation(s) for legacy appeals.
  name: VA Lighthouse Legacy Appeals API
  phrasing_intents:
  - id: GET:/legacy-appeals
    intent: List a claimant's legacy appeals
    question: What legacy appeals does a veteran have under the old appeals process?
  phrasing_ops: 1
  slug: va-gov-legacy-appeals-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Letters API from VA Lighthouse — 3 operation(s) for letters.
  name: VA Lighthouse Letters API
  phrasing_intents:
  - id: GET:/eligible-letters
    intent: List letters a Veteran is eligible for
    question: Which VA letters can I generate, like service verification or commissary access?
  - id: GET:/letter-contents/{letterType}
    intent: Get the JSON content for a letter
    question: Can I get the text content of a service verification letter as JSON?
  - id: GET:/letters/{letterType}/letter
    intent: Generate a PDF letter with watermark
    question: How do I download a PDF service verification letter with the VA logo and watermark?
  phrasing_ops: 3
  slug: va-gov-letters-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: Loan Review Public Resource
  name: VA Lighthouse Loan Review Public API
  phrasing_intents:
  - id: POST:/transmit-documents
    intent: Submit a loan review package
    question: How do I send the post-close loan review package for a VA loan?
  - id: POST:/additional-documents
    intent: Submit additional loan review documents
    question: Can I send more loan review documents after the initial package?
  phrasing_ops: 2
  slug: va-gov-loanreviewpublic-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Path API from VA Lighthouse — 1 operation(s) for path.
  name: VA Lighthouse Path API
  phrasing_intents:
  - id: PUT:/path
    intent: Upload claim documents to the pre-signed intake URL
    question: How do I send the document and attachments for a VA benefits claim once I have my upload URL?
  phrasing_ops: 1
  slug: va-gov-path-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Permanent And Total Disability API from VA Lighthouse — 2 operation(s) for permanent and total disability.
  name: VA Lighthouse Permanent And Total Disability API
  phrasing_intents:
  - id: GET:/permanent_and_total_disability
    intent: Get a Veteran's P&T and IU disability status
    question: Is a Veteran permanently and totally disabled, and when does it start?
  - id: POST:/permanent_and_total_disability
    intent: Search a Veteran's P&T and IU status by name and address
    question: Can I look up a Veteran's P&T disability status by name and address?
  - id: POST:/restricted/permanent_and_total_disability
    intent: Search for a Veteran's P&T and IU disability status
    question: Is a veteran rated permanently and totally disabled due to a service injury?
  phrasing_ops: 3
  slug: va-gov-permanent-and-total-disability-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Used for 21-22 and 21-22a form submissions.
  name: VA Lighthouse Power of Attorney API
  phrasing_intents:
  - id: GET:/forms/2122
    intent: Get the VA Form 21-22 schema
    question: Can I get the schema for VA Form 21-22 to build a POA form?
  - id: POST:/forms/2122
    intent: Submit VA Form 21-22 for a representative
    question: How do I submit VA Form 21-22 for an organization representative?
  - id: PUT:/forms/2122/{id}
    intent: Upload a signed VA Form 21-22
    question: How do I submit the signed VA Form 21-22 after a representative signs it?
  - id: GET:/forms/2122/{id}
    intent: Check the status of a VA Form 21-22
    question: Is the VA Form 21-22 already signed?
  - id: GET:/forms/2122/active
    intent: Get the active VA Form 21-22
    question: Which VA Form 21-22 is my veteran's current representative on?
  - id: POST:/forms/2122/validate
    intent: Test a VA Form 21-22 submission
    question: Can I test VA Form 21-22 submission parameters before submitting?
  - id: GET:/veterans/{veteranId}/power-of-attorney
    intent: Get a veteran's appointed representative
    question: Who is my veteran's current accredited representative?
  - id: POST:/veterans/{veteranId}/power-of-attorney-request
    intent: Request an accredited representative
    question: How do I request an accredited representative for a veteran?
  phrasing_ops: 16
  slug: va-gov-power-of-attorney-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Reference Data API from VA Lighthouse — 9 operation(s) for reference data.
  name: VA Lighthouse Reference Data API
  phrasing_intents:
  - id: GET:/contention-types
    intent: List VA contention types
    question: What contention types can a Veteran choose from when filing a claim?
  - id: GET:/countries
    intent: List countries for VA profiles
    question: Which countries are accepted on VA benefits forms?
  - id: GET:/disabilities
    intent: List VA disability types
    question: What disability types exist for VA claims?
  - id: GET:/intake-sites
    intent: List military separation intake sites
    question: Where does a Veteran's separation process take place?
  - id: GET:/military-pay-types
    intent: List military pay types
    question: What military pay types are used on VA forms?
  - id: GET:/service-branches
    intent: List US military service branches
    question: Which US military service branches are standardized for VA forms?
  - id: GET:/special-circumstances
    intent: List VA special circumstance codes
    question: What special circumstances are considered on VA claims?
  - id: GET:/states
    intent: List states and territories for VA profiles
    question: Which states and territories are accepted on VA forms?
  phrasing_ops: 9
  slug: va-gov-reference-data-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Search API from VA Lighthouse — 1 operation(s) for search.
  name: VA Lighthouse Search API
  phrasing_intents:
  - id: GET:/search
    intent: Check a patient's community care eligibility
    question: Is a particular veteran likely to qualify for community care?
  phrasing_ops: 1
  slug: va-gov-search-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Service History API from VA Lighthouse — 1 operation(s) for service history.
  name: VA Lighthouse Service History API
  phrasing_intents:
  - id: GET:/service_history
    intent: Get a Veteran's service history
    question: What branch, dates and discharge status did a Veteran serve in?
  - id: POST:/service_history
    intent: Find a Veteran's service history by demographics
    question: How do I find a Veteran's service history when I only have their name and address?
  phrasing_ops: 2
  slug: va-gov-service-history-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Status API from VA Lighthouse — 2 operation(s) for status.
  name: VA Lighthouse Status API
  phrasing_intents:
  - id: GET:/status
    intent: Confirm Title 38 Veteran status by SSN
    question: Is this person a confirmed Title 38 Veteran?
  - id: POST:/status
    intent: Confirm Veteran status with demographics
    question: How do I confirm someone is a Veteran using their birth date and address?
  - id: POST:/restricted/status
    intent: Confirm Veteran status with SSN
    question: Can I confirm Veteran status using a Social Security number?
  phrasing_ops: 3
  slug: va-gov-status-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Uploads API from VA Lighthouse — 5 operation(s) for uploads.
  name: VA Lighthouse Uploads API
  phrasing_intents:
  - id: POST:/uploads
    intent: Get a location to upload a benefits document
    question: How do I get a place to upload a document for a VA benefits claim?
  - id: GET:/uploads/{id}
    intent: Check the status of a document upload
    question: Has my benefits document upload finished processing?
  - id: GET:/uploads/{id}/download
    intent: Download the server's view of a submitted document
    question: Can I see exactly what the server saw when I submitted a document?
  - id: POST:/uploads/report
    intent: Get bulk status for several document uploads
    question: Can I check the status of many document uploads at once?
  - id: POST:/uploads/validate_document
    intent: Validate a document before uploading it
    question: Can I check that a PDF meets the VA's file size and page size limits before I submit it?
  phrasing_ops: 5
  slug: va-gov-uploads-api
- baseURL: https://api.va.gov/services/va_facilities/v1
  baseurl_source: declared
  description: The Veteran Verification API from VA Lighthouse — 3 operation(s) for veteran verification.
  name: VA Lighthouse Veteran Verification API
  phrasing_intents:
  - id: GET:/status
    intent: Confirm someone is a Veteran
    question: Is this person confirmed as a Veteran by the VA?
  - id: GET:/disability_rating
    intent: Get a Veteran's disability rating
    question: What is a Veteran's VA disability rating?
  - id: GET:/service_history
    intent: Get a Veteran's service history
    question: What service history does a Veteran have?
  phrasing_ops: 3
  slug: va-gov-veteran-verification-api
- description: Determine whether a Veteran is eligible for community-care services under VA referral programs.
  name: VA Community Care Eligibility API
  slug: va-community-care-eligibility-api
- description: Allows Veterans and authorized third parties to access patient health data using the HL7 FHIR R4 standard, including records, medications, conditions, immunizations, and appointments from VA facilitie
  name: Patient Health API (FHIR)
  slug: patient-health-api-fhir
- baseURL: https://api.va.gov/services/appeals/v2
  baseurl_source: declared
  description: The Direct Deposit API from Department of Veterans Affairs (VA Lighthouse), for direct deposit.
  name: Department of Veterans Affairs (VA Lighthouse) Direct Deposit API
  phrasing_intents:
  - id: GET:/direct-deposit
    intent: Get direct deposit eligibility and account info
    question: Is this Veteran eligible for direct deposit?
  - id: PUT:/direct-deposit
    intent: Create or update a direct deposit account
    question: How do I set up direct deposit for a Veteran?
  phrasing_ops: 2
  slug: va-gov-direct-deposit-api
artifact_total: 174
collections:
- collection_type: open
  name: Address Validation 5103 Waiver API
  slug: open-va-gov-5103-waiver-api
- collection_type: open
  name: Address Validation 5103 Waiver ACA Coverage API
  slug: open-va-gov-aca-coverage-api
- collection_type: open
  name: Address Validation
  slug: open-va-gov-address-validation-v3
- collection_type: open
  name: Address Validation 5103 Waiver AddressValidation-v3 API
  slug: open-va-gov-addressvalidation-v3-api
- collection_type: open
  name: Address Validation 5103 Waiver Appealable Issues API
  slug: open-va-gov-appealable-issues-api
- collection_type: open
  name: Appealable Issues
  slug: open-va-gov-appealable-issues-v0
- collection_type: open
  name: Address Validation 5103 Waiver Appeals Status API
  slug: open-va-gov-appeals-status-api
- collection_type: open
  name: Appeals
  slug: open-va-gov-appeals-status-v0
- collection_type: open
  name: Appeals Status
  slug: open-va-gov-appeals-status-v1
- collection_type: open
  name: Benefits Claims
  slug: open-va-gov-benefits-claims-v1
- collection_type: open
  name: Benefits Claims
  slug: open-va-gov-benefits-claims-v2
- collection_type: open
  name: Benefits Documents Service API
  slug: open-va-gov-benefits-documents-v1
- collection_type: open
  name: Benefits Intake
  slug: open-va-gov-benefits-intake-v1
- collection_type: open
  name: Benefits Data Lookup API
  slug: open-va-gov-benefits-reference-data-v1
- collection_type: open
  name: Address Validation 5103 Waiver Claims API
  slug: open-va-gov-claims-api
- collection_type: open
  name: Community Care Eligibility
  slug: open-va-gov-community-care-eligibility-v0
- collection_type: open
  name: Direct Deposit Management API
  slug: open-va-gov-direct-deposit-management-v1
- collection_type: open
  name: Address Validation 5103 Waiver DirectDeposit API
  slug: open-va-gov-directdeposit-api
- collection_type: open
  name: Address Validation 5103 Waiver Disability API
  slug: open-va-gov-disability-api
- collection_type: open
  name: Address Validation 5103 Waiver Disability Compensation Claims API
  slug: open-va-gov-disability-compensation-claims-api
- collection_type: open
  name: Address Validation 5103 Waiver Disability Rating API
  slug: open-va-gov-disability-rating-api
- collection_type: open
  name: Address Validation 5103 Waiver Documents Service API
  slug: open-va-gov-documents-service-api
- collection_type: open
  name: Address Validation 5103 Waiver Enrolled Benefits API
  slug: open-va-gov-enrolled-benefits-api
- collection_type: open
  name: Address Validation 5103 Waiver facilities API
  slug: open-va-gov-facilities-api
- collection_type: open
  name: VA Facilities
  slug: open-va-gov-facilities-v0
- collection_type: open
  name: VA Facilities
  slug: open-va-gov-facilities-v1
- collection_type: open
  name: Address Validation 5103 Waiver Flashes API
  slug: open-va-gov-flashes-api
- collection_type: open
  name: Address Validation 5103 Waiver Forms API
  slug: open-va-gov-forms-api
- collection_type: open
  name: VA Forms
  slug: open-va-gov-forms-v0
- collection_type: open
  name: Address Validation 5103 Waiver Intent to File API
  slug: open-va-gov-intent-to-file-api
- collection_type: open
  name: Address Validation 5103 Waiver JWS Validation API
  slug: open-va-gov-jws-validation-api
- collection_type: open
  name: Address Validation 5103 Waiver Legacy Appeals API
  slug: open-va-gov-legacy-appeals-api
- collection_type: open
  name: Legacy Appeals
  slug: open-va-gov-legacy-appeals-v0
- collection_type: open
  name: Address Validation 5103 Waiver Letters API
  slug: open-va-gov-letters-api
- collection_type: open
  name: VA Loan Guaranty - Loan Review REST API
  slug: open-va-gov-loan-review-v1
- collection_type: open
  name: Address Validation 5103 Waiver Path API
  slug: open-va-gov-path-api
- collection_type: open
  name: API Collection
  slug: open-va-gov-patient-health-fhir-r4-capability
- collection_type: open
  name: Address Validation 5103 Waiver Permanent And Total Disability API
  slug: open-va-gov-permanent-and-total-disability-api
- collection_type: open
  name: Address Validation 5103 Waiver Power of Attorney API
  slug: open-va-gov-power-of-attorney-api
- collection_type: open
  name: Address Validation 5103 Waiver Reference Data API
  slug: open-va-gov-reference-data-api
- collection_type: open
  name: Address Validation 5103 Waiver Search API
  slug: open-va-gov-search-api
- collection_type: open
  name: Address Validation 5103 Waiver Service History API
  slug: open-va-gov-service-history-api
- collection_type: open
  name: Address Validation 5103 Waiver Status API
  slug: open-va-gov-status-api
- collection_type: open
  name: Address Validation 5103 Waiver Uploads API
  slug: open-va-gov-uploads-api
- collection_type: open
  name: VA Letter Generator API
  slug: open-va-gov-va-letter-generator-v1
- collection_type: open
  name: Address Validation 5103 Waiver veteran_confirmation_status API
  slug: open-va-gov-veteran-confirmation-status-api
- collection_type: open
  name: Veteran Confirmation
  slug: open-va-gov-veteran-confirmation-v0
- collection_type: open
  name: Veteran Confirmation
  slug: open-va-gov-veteran-confirmation-v1
- collection_type: open
  name: Address Validation 5103 Waiver Veteran Verification API
  slug: open-va-gov-veteran-verification-api
- collection_type: open
  name: Veteran Verification
  slug: open-va-gov-veteran-verification-v0
- collection_type: open
  name: Veteran Verification
  slug: open-va-gov-veteran-verification-v1
- collection_type: open
  name: Veteran Service History and Eligibility API
  slug: open-va-gov-veteran-verification-v2
common:
- group: design
  href: https://artifacts.apis.io/va-gov/rules/va-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/va-gov-rules.yml
- group: design
  href: https://artifacts.apis.io/va-gov/json-ld/va-gov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/va-gov-context.jsonld
- group: design
  href: https://artifacts.apis.io/va-gov/vocabulary/va-gov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/va-gov-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/va-gov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/va-gov/data-model/va-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/va-gov-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://digital.va.gov/vulnerability-disclosure-policy/
- group: design
  href: https://artifacts.apis.io/va-gov/errors/va-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/va-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/va-gov/conformance/va-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/va-gov-conformance.yml
- group: agent
  href: https://artifacts.apis.io/va-gov/llms/va-gov-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/va-gov-llms.txt
- group: auth
  href: https://artifacts.apis.io/va-gov/well-known/va-gov-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/va-gov-security.txt
- group: auth
  href: https://artifacts.apis.io/va-gov/well-known/va-gov-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/va-gov-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/va-gov/well-known/va-gov-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/va-gov-well-known.yml
- group: other
  href: https://artifacts.apis.io/va-gov/hosts/va-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/va-gov-hosts.yml
- group: other
  href: https://artifacts.apis.io/va-gov/vendors/va-gov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/va-gov-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.va.gov/sign-in/
- group: other
  title: ''
  type: Leadership
  url: https://www.va.gov/boise-health-care/about-us/leadership/
- group: company
  title: ''
  type: Website
  url: https://www.va.gov/
- group: other
  href: https://artifacts.apis.io/va-gov/capabilities/va-gov-capability-edges.yml
  title: VA Lighthouse Business Capability Map
  type: CapabilityMap
  url: capabilities/va-gov-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/va-gov/agentic-access/va-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/va-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/va-gov/security/va-gov-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/va-gov-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/va-gov/security/va-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/va-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/va-gov/authentication/va-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/va-gov-authentication.yml
- group: auth
  href: https://artifacts.apis.io/va-gov/scopes/va-gov-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/va-gov-scopes.yml
- group: start
  title: VA API Platform (Lighthouse)
  type: Portal
  url: https://developer.va.gov
- group: start
  title: api.va.gov
  type: Portal
  url: https://api.va.gov
- group: docs
  title: Explore VA APIs
  type: Documentation
  url: https://developer.va.gov/explore
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.va.gov/onboarding
- group: start
  title: Request Sandbox Access
  type: Signup
  url: https://developer.va.gov/onboarding/request-sandbox-access
- group: auth
  title: Authorization Code Grant (OAuth)
  type: Authentication
  url: https://developer.va.gov/explore/api/authorization-code
- group: auth
  title: Client Credentials Grant (OAuth)
  type: Authentication
  url: https://developer.va.gov/explore/api/client-credentials
- group: docs
  title: Path to Production
  type: Documentation
  url: https://developer.va.gov/onboarding/request-production-access
- group: docs
  title: API Publishing (for VA teams)
  type: Documentation
  url: https://developer.va.gov/api-publishing
- group: operate
  title: Developer Support
  type: Support
  url: https://developer.va.gov/support
- group: operate
  title: API Support — api@va.gov
  type: ContactEmail
  url: mailto:api@va.gov
- group: operate
  title: VA Lighthouse Status
  type: StatusPage
  url: https://valighthouse.statuspage.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.va.gov/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.va.gov/privacy-policy/
- group: company
  title: VA News
  type: Blog
  url: https://news.va.gov/
- group: build
  title: Department of Veterans Affairs on GitHub
  type: GitHubOrganization
  url: https://github.com/department-of-veterans-affairs
- group: docs
  title: API Publishing — Getting Started (internal API teams)
  type: Documentation
  url: https://developer.va.gov/api-publishing/getting-started
- group: docs
  title: Working with Lighthouse APIs
  type: Documentation
  url: https://developer.va.gov/onboarding/working-with-lighthouse-apis
- group: start
  title: Lighthouse Sandbox (sandbox-api.va.gov)
  type: Sandbox
  url: https://sandbox-api.va.gov
- group: auth
  title: OAuth2 Authorize endpoint
  type: Authentication
  url: https://api.va.gov/oauth2/authorization
- group: docs
  title: SMART-on-FHIR (used by Patient Health and Clinical Health APIs)
  type: Documentation
  url: http://docs.smarthealthit.org/
- group: docs
  title: HL7 FHIR US Core profiles
  type: Documentation
  url: https://hl7.org/fhir/us/core/
- group: commercial
  href: https://artifacts.apis.io/va-gov/terms/va-gov-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/va-gov-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/va-gov/privacy/va-gov-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/va-gov-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/va-gov/eligibility/va-gov-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/va-gov-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/va-gov/data-license/va-gov-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/va-gov-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: VA Lighthouse is the US Department of Veterans Affairs' developer API platform. Published at developer.va.gov with production endpoints at api.va.gov, Lighthouse exposes 22+ APIs covering Benefits (claims, documents, reference data, intake), Health (HL7 FHIR R4 Patient Health and Clinical Health, Community Care Eligibility), Facilities, Forms, Veteran Verification and Confirmation, Appeals and Decision Reviews under the Appeals Modernization Act (AMA), Address Validation, Direct Deposit Management, VA Letter Generation, Education Benefits, and the full VA Home Loan Guaranty stack (Loan Guaranty, Loan Review, Guaranty Remittance, Health-Care-Costs Coverage). All authenticated APIs use OAuth 2.0 with both Authorization Code (Veteran consent) and Client Credentials (system) flows; the health APIs additionally support SMART-on-FHIR. The platform is operated by the VA Office of the CTO with open-source backend code in github.com/department-of-veterans-affairs/vets-api and reference
  clients in vets-api-clients.
features:
- 22+ Lighthouse APIs spanning Benefits, Health, Facilities, Verification, Forms, Appeals, and Loan Guaranty
- HL7 FHIR R4 + US Core conformant Patient Health and Clinical Health APIs with SMART-on-FHIR launch
- OAuth 2.0 with both Authorization Code (Veteran consent) and Client Credentials (system) flows
- Full sandbox at sandbox-api.va.gov with documented synthetic Veteran test accounts (vets-api-clients/test_accounts)
- Open-data facilities, forms, and reference-data APIs (no auth required for read endpoints)
- VA address canonicalization and geocoding via Address Validation API v3
- Direct integration with VBMS (Benefits Documents) and Centralized Mail Portal (Benefits Intake) for claims documentation
- AMA-era decision review filing — HLR, SC, Notice of Disagreement — plus legacy appeal status
- Programmatic VA letter generation (Benefit Summary, Service Verification, COE, etc.) as on-demand PDFs
- VA Home Loan Guaranty digital surface — Loan Guaranty, Loan Review, Guaranty Remittance, Health-Care-Costs Coverage
- Veteran Confirmation and Veteran Verification APIs for retail/lender Veteran-status checks
- GI Bill / Post-9/11 education benefit submission for School Certifying Officials
- Path-to-Production process documented in developer-portal-backend / Path-to-Production.md
- Lighthouse OAS contract testing via the public lighthouse-oas-tests repository
- Public reference implementations and sample apps in vets-api-clients (Ruby, Node, samples)
- vets-api (Ruby/Rails) — primary open-source backend powering VA.gov and many Lighthouse endpoints
- vets-website — public open-source frontend for VA.gov
- FHIR Bulk Data (Flat FHIR) endpoints via health-apis-bulk-fhir
- StatusPage at valighthouse.statuspage.io
- VA Lighthouse OAuth flow supports PKCE and SMART-on-FHIR scopes (patient/*, user/*, system/*)
- Free at point of use for accredited consumers — no per-call pricing for approved third parties
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/va-gov.png
json_schemas:
- name: AcaCoverageResponse
  property_count: 1
  slug: va-gov-aca-coverage-response
- name: AddressValidationRequest
  property_count: 1
  slug: va-gov-address-validation-request
- name: AddressValidationResponse
  property_count: 3
  slug: va-gov-address-validation-response
- name: appealableIssues
  property_count: 1
  slug: va-gov-appealable-issues
- name: Appeals
  property_count: 0
  slug: va-gov-appeals
- name: CandidateAddressRequest
  property_count: 1
  slug: va-gov-candidate-address-request
- name: CandidateAddressResponse
  property_count: 3
  slug: va-gov-candidate-address-response
- name: CityStateAddressV3Response
  property_count: 4
  slug: va-gov-city-state-address-v3-response
- name: CommunityCareEligibilityResponse
  property_count: 11
  slug: va-gov-community-care-eligibility-response
- name: ContentionTypesResponse
  property_count: 4
  slug: va-gov-contention-types-response
- name: CountriesResponse
  property_count: 4
  slug: va-gov-countries-response
- name: DetailedServicesResponse
  property_count: 3
  slug: va-gov-detailed-services-response
- name: DirectDepositResponse
  property_count: 3
  slug: va-gov-direct-deposit-response
- name: DisabilityRatingResponseV2
  property_count: 1
  slug: va-gov-disability-rating-response-v2
- name: DisabilityRating
  property_count: 3
  slug: va-gov-disability-rating
- name: DisabilityRatingSummaryResponseV2
  property_count: 1
  slug: va-gov-disability-rating-summary-response-v2
- name: DisabilityRatingToken
  property_count: 0
  slug: va-gov-disability-rating-token
- name: DocumentUploadPath
  property_count: 3
  slug: va-gov-document-upload-path
- name: DocumentUploadStatusGuidList
  property_count: 1
  slug: va-gov-document-upload-status-guid-list
- name: DocumentUploadStatusReport
  property_count: 0
  slug: va-gov-document-upload-status-report
- name: DocumentUploadStatus
  property_count: 3
  slug: va-gov-document-upload-status
- name: DownloadClaimLetterDocumentRequestV1
  property_count: 1
  slug: va-gov-download-claim-letter-document-request-v1
- name: EligibilityFlashesResponse
  property_count: 1
  slug: va-gov-eligibility-flashes-response
- name: FacilitiesIdsResponse
  property_count: 1
  slug: va-gov-facilities-ids-response
- name: FacilitiesResponse
  property_count: 3
  slug: va-gov-facilities-response
- name: FederalVeteranAttributes
  property_count: 18
  slug: va-gov-federal-veteran-attributes
- name: FindClaimLetterDocumentsRequestV1
  property_count: 1
  slug: va-gov-find-claim-letter-documents-request-v1
- name: FormShow
  property_count: 3
  slug: va-gov-form-show
- name: FormsIndex
  property_count: 3
  slug: va-gov-forms-index
- name: GeoFacilitiesResponse
  property_count: 2
  slug: va-gov-geo-facilities-response
- name: GeoFacilityReadResponse
  property_count: 3
  slug: va-gov-geo-facility-read-response
- name: JWKKeyset
  property_count: 1
  slug: va-gov-jwkkeyset
- name: legacyAppeals
  property_count: 1
  slug: va-gov-legacy-appeals
- name: LetterContentsResponse
  property_count: 2
  slug: va-gov-letter-contents-response
- name: LettersResponse
  property_count: 5
  slug: va-gov-letters-response
- name: LoanReviewAdditionalDocsRequest
  property_count: 4
  slug: va-gov-loan-review-additional-docs-request
- name: LoanReviewTransmitDocsRequest
  property_count: 5
  slug: va-gov-loan-review-transmit-docs-request
- name: LoanReviewTransmitDocsResponse
  property_count: 1
  slug: va-gov-loan-review-transmit-docs-response
- name: MilitaryPayTypesResponse
  property_count: 4
  slug: va-gov-military-pay-types-response
- name: NearbyResponse
  property_count: 2
  slug: va-gov-nearby-response
- name: PermanentAndTotalDisabilityResponseV2
  property_count: 1
  slug: va-gov-permanent-and-total-disability-response-v2
- name: ServiceHistoryEpisode
  property_count: 3
  slug: va-gov-service-history-episode
- name: ServiceHistoryResponse
  property_count: 2
  slug: va-gov-service-history-response
- name: ServiceHistoryToken
  property_count: 0
  slug: va-gov-service-history-token
- name: SpecialCircumstancesResponse
  property_count: 4
  slug: va-gov-special-circumstances-response
- name: StatesResponse
  property_count: 4
  slug: va-gov-states-response
- name: TreatmentCentersResponse
  property_count: 4
  slug: va-gov-treatment-centers-response
- name: UpdateRequest
  property_count: 1
  slug: va-gov-update-request
- name: UploadRequestAsyncProcessingStatusBulkRequestV1
  property_count: 1
  slug: va-gov-upload-request-async-processing-status-bulk-request-v1
- name: UploadRequestAsyncProcessingStatusBulkResponseV1
  property_count: 1
  slug: va-gov-upload-request-async-processing-status-bulk-response-v1
- name: VbmsSearchDocumentsRequestV1
  property_count: 2
  slug: va-gov-vbms-search-documents-request-v1
- name: VbmsSearchDocumentsResponseV1
  property_count: 2
  slug: va-gov-vbms-search-documents-response-v1
- name: VeteranAttributes
  property_count: 17
  slug: va-gov-veteran-attributes
- name: VeteranEnrolledBenefitsConfirmation
  property_count: 1
  slug: va-gov-veteran-enrolled-benefits-confirmation
- name: VeteranSsnAttributes
  property_count: 6
  slug: va-gov-veteran-ssn-attributes
- name: VeteranStatusConfirmation
  property_count: 3
  slug: va-gov-veteran-status-confirmation
- name: VeteranStatusResponseV2
  property_count: 1
  slug: va-gov-veteran-status-response-v2
jsonld:
- class_count: 2
  name: Va Gov Context
  property_count: 15
  slug: va-gov-context
layout: provider
modified: '2026-05-25'
name: Department of Veterans Affairs (VA Lighthouse)
nav: Providers
network: true
overview: 'Department of Veterans Affairs (VA Lighthouse) publishes 22 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including VA Lighthouse 5103 Waiver API, VA Lighthouse ACA Coverage API, VA Lighthouse AddressValidation-v3 API, and 33 more. Tagged areas include Government, Veterans Affairs, Veterans, Healthcare, and Benefits.


  The Department of Veterans Affairs (VA Lighthouse) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Department of Veterans Affairs (VA Lighthouse)''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, support, engineering blog, and 42 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Department of Veterans Affairs (VA Lighthouse) API Rules
  rule_count: 72
  severity_counts:
    error: 48
    hint: 0
    info: 6
    warn: 18
  slug: va-gov-rules
scopes:
- name: Department of Veterans Affairs (VA Lighthouse) Scopes
  scope_count: 35
  slug: va-gov-scopes
  summary_line: 35 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 12.1
      score: 35.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 46.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.58
  coverage:
    artifact_dirs: 37
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 32.0
    discoverability: 91.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 10.3
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/va-gov/va-gov-2026-06-20T200737.png
security:
- kind: authentication
  name: Department of Veterans Affairs (VA Lighthouse) Authentication
  slug: va-gov-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Department of Veterans Affairs (VA Lighthouse) Domain Security
  slug: va-gov-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Department of Veterans Affairs (VA Lighthouse) Vulnerability Disclosure
  slug: va-gov-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 1
skills:
- name: va-gov-service-history-retrieve
  slug: va-gov-service-history-retrieve
  url: https://artifacts.apis.io/va-gov/skills/va-gov-service-history-retrieve.md
slug: va-gov
tags:
- Government
- Veterans Affairs
- Veterans
- Healthcare
- Benefits
- FHIR
- Open Data
- Federal
- Health
- Appeals
- Federal Government
website: https://www.va.gov/
---
