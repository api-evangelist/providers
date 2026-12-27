---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: negotiable
    cli: false
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 206
  human_in_the_loop: 17
  name: InfoCert Agentic Access
  operation_count: 399
  slug: infocert-agentic-access
  summary_line: 399 operations · 206 acting · 17 human-in-the-loop
api_count: 42
apis:
- baseURL: https://corporate-be.infocertsign.com/provadmin/admin/api/v1
  baseurl_source: contract
  description: Admin management APIs
  name: InfoCert Admin API
  phrasing_intents:
  - id: searchRequests
    intent: Search provisioning requests
    question: Which provisioning requests has a customer submitted?
  - id: getRequestDetails
    intent: Get a provisioning request
    question: What are the details of one provisioning request?
  phrasing_ops: 2
  slug: infocert-admin-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: APIs for user assertions
  name: InfoCert Assertions API
  phrasing_intents:
  - id: getSignedIdentityAssertion
    intent: Get a signed identity assertion for a user
    question: How do I get a signed identity assertion for a user?
  phrasing_ops: 1
  slug: infocert-assertions-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Attachment Download API from InfoCert — 1 operation(s) for attachment download.
  name: InfoCert Attachment Download API
  phrasing_intents:
  - id: downloadRequest
    intent: Get a pre-signed URL to download an attachment
    question: How do I download a file attached to a notice?
  phrasing_ops: 1
  slug: infocert-attachment-download-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Attachment Management API from InfoCert — 1 operation(s) for attachment management.
  name: InfoCert Attachment Management API
  phrasing_intents:
  - id: extractTemplatePlaceholders
    intent: Extract placeholders from a DOCX template
    question: Which placeholder fields are in my DOCX template?
  phrasing_ops: 1
  slug: infocert-attachment-management-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Attachment Upload API from InfoCert — 1 operation(s) for attachment upload.
  name: InfoCert Attachment Upload API
  phrasing_intents:
  - id: uploadRequest
    intent: Get upload parameters for temporary files
    question: How do I get the upload parameters for temporary files before uploading them?
  phrasing_ops: 1
  slug: infocert-attachment-upload-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The auth API from InfoCert — 6 operation(s) for auth.
  name: InfoCert Auth API
  phrasing_intents:
  - id: authLogin
    intent: Log in and get an access token
    question: How do I get an access token for the Infocert service?
  - id: authRevoke
    intent: Revoke an access or refresh token
    question: How do I revoke a refresh token I no longer need?
  - id: getOpenIdConnectTokenUsingPOST
    intent: Get an OpenID Connect token
    question: How do I get an OpenID Connect token for a client?
  - id: generate
    intent: Generate a 2FA code
    question: How do I generate a one-time 2FA code for a user?
  - id: validate
    intent: Validate a 2FA code
    question: How do I check a 2FA code a user entered?
  - id: options
    intent: Check 2FA sub-resources
    question: What does the 2FA endpoint support for a sub-resource?
  phrasing_ops: 6
  slug: infocert-auth-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The authenticators API from InfoCert — 3 operation(s) for authenticators.
  name: InfoCert Authenticators API
  phrasing_intents:
  - id: getAuthenticators
    intent: List active authenticators for a certificate
    question: Which authentication methods are active for my certificate?
  - id: postAuthenticatorsByAuthTypeChallenge
    intent: Request a transaction ID for a signature
    question: How do I get a transaction ID before signing a document?
  - id: postAuthenticatorsByCertificateIdByAuthTypeAuthorize
    intent: Authorize a signature call with a code
    question: How do I confirm a one-time code to sign a document?
  phrasing_ops: 3
  slug: infocert-authenticators-api
- baseURL: https://eid-gateway.infocert.it
  baseurl_source: contract
  description: Authorization Controller
  name: InfoCert Authorization Controller API
  phrasing_intents:
  - id: authorizeUsingGET
    intent: Start an eID authentication flow
    question: How does a client app start authenticating a user with eIDGateway?
  phrasing_ops: 1
  slug: infocert-authorization-controller-api
- baseURL: https://api.infocert.digital/einvoicing/sdigate/v1
  baseurl_source: contract
  description: The bulk API from InfoCert — 1 operation(s) for bulk.
  name: InfoCert Bulk API
  phrasing_intents:
  - id: postCompaniesBulk
    intent: Add many companies in bulk
    question: How do I import a batch of companies at once?
  phrasing_ops: 1
  slug: infocert-bulk-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The cadessign API from InfoCert — 1 operation(s) for cadessign.
  name: InfoCert Cadessign API
  phrasing_intents:
  - id: postNomtomTopServicesOnboardingService
    intent: Sign a document with a CAdES signature
    question: How do I sign a document with a CAdES signature?
  phrasing_ops: 1
  slug: infocert-cadessign-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Callback API from InfoCert — 1 operation(s) for callback.
  name: InfoCert Callback API
  phrasing_intents:
  - id: callback
    intent: Receive a dispatch status update
    question: How does a dispatch status fact reach my system?
  phrasing_ops: 1
  slug: infocert-callback-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Campaigns API from InfoCert — 1 operation(s) for campaigns.
  name: InfoCert Campaigns API
  phrasing_intents:
  - id: createCampaign
    intent: Create a campaign for a process type
    question: How do I create a campaign for a process type?
  phrasing_ops: 1
  slug: infocert-campaigns-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Certificate Api API from InfoCert — 1 operation(s) for certificate api.
  name: InfoCert Certificate API
  phrasing_intents:
  - id: putStatus
    intent: Replace the status of a certificate
    question: How do I change the status of a certificate?
  phrasing_ops: 1
  slug: infocert-certificate-api-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Certificate Api V 2 API from InfoCert — 1 operation(s) for certificate api v 2.
  name: InfoCert Certificate Api V 2 API
  phrasing_intents:
  - id: postAtumV2CertificateValidationContact
    intent: Check a contact for duplicate email or phone
    question: Is there already a certificate holder with this email address?
  phrasing_ops: 1
  slug: infocert-certificate-api-v-2-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Certificate Management Api API from InfoCert — 1 operation(s) for certificate management api.
  name: InfoCert Certificate Management API
  phrasing_intents:
  - id: putByCertificateIdStatus
    intent: Replace a certificate's status
    question: How do I change the status of a certificate by its ID?
  phrasing_ops: 1
  slug: infocert-certificate-management-api-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The certificates API from InfoCert — 4 operation(s) for certificates.
  name: InfoCert Certificates API
  phrasing_intents:
  - id: getCertificates
    intent: List certificates for a signer
    question: Which certificates are linked to my signer identity?
  - id: getCertificatesByCertificateId
    intent: Get one certificate by id
    question: How do I look up a single certificate by its id?
  - id: putCertificatesByCertificateIdPin
    intent: Change a certificate's PIN
    question: How do I change the PIN on a certificate?
  - id: getCertificatesByCertificateIdChain
    intent: Get a certificate's full chain
    question: Where can I get the full certification chain for a certificate?
  phrasing_ops: 4
  slug: infocert-certificates-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Certified Dispatches API from InfoCert — 4 operation(s) for certified dispatches.
  name: InfoCert Certified Dispatches API
  phrasing_intents:
  - id: getCertifiedDispatches
    intent: Find certified dispatches
    question: Which certified dispatches were sent to a given recipient email?
  - id: getCertifiedDispatch
    intent: Get a certified dispatch
    question: How do I look up one certified dispatch by its ID?
  - id: disableCertifiedDispatch
    intent: Check a certified dispatch's status
    question: Is a certified dispatch still active or has it been disabled?
  - id: getCertifiedDispatchHistory
    intent: Get certified dispatch event history
    question: What events have happened on a certified dispatch over time?
  phrasing_ops: 4
  slug: infocert-certified-dispatches-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Clauses API from InfoCert — 3 operation(s) for clauses.
  name: InfoCert Clauses API
  phrasing_intents:
  - id: acceptconditions
    intent: Accept the conditions of a clause
    question: How do I accept the terms of a clause I was sent?
  - id: start
    intent: Start a clause
    question: How do I begin a clause I was sent?
  - id: options_1
    intent: Check allowed methods for a clause sub-resource
    question: Which HTTP methods are allowed on a clause sub-resource?
  phrasing_ops: 3
  slug: infocert-clauses-api
- baseURL: https://api.infocert.digital/einvoicing/sdigate/v1
  baseurl_source: contract
  description: The company API from InfoCert — 7 operation(s) for company.
  name: InfoCert Company API
  phrasing_intents:
  - id: postCompaniesBulk
    intent: Add several companies in one request
    question: Can I add many companies to Infocert in a single bulk request?
  - id: postCompanies
    intent: Create a company
    question: How do I register a new company with its VAT number?
  - id: getCompanies
    intent: List companies
    question: Which companies are registered in Infocert?
  - id: getCompaniesByCompanyId
    intent: Get a company's details
    question: What are the details of a company by its company ID?
  - id: deleteCompaniesByCompanyId
    intent: Delete a company
    question: How do I delete a company I no longer need?
  - id: getCompaniesByCodeByVatOrVies
    intent: Look up a company by VAT or VIES
    question: Can I find a company using its VAT number?
  - id: postCompaniesByCodeByVatOrViesRevoca
    intent: Revoke a company's products
    question: How do I revoke all products issued for a VAT number?
  - id: getCompaniesByCompanyIdDetails
    intent: Get a company's product details
    question: What product details are available for a company?
  phrasing_ops: 9
  slug: infocert-company-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Compare API from InfoCert — 1 operation(s) for compare.
  name: InfoCert Compare API
  phrasing_intents:
  - id: compare
    intent: Compare two faces for a match
    question: How do I detect and compare faces in two images?
  phrasing_ops: 1
  slug: infocert-compare-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Contact API from InfoCert — 2 operation(s) for contact.
  name: InfoCert Contact API
  phrasing_intents:
  - id: validate_1
    intent: Validate a contact
    question: How do I check whether a contact is valid before sending it?
  - id: options_2
    intent: Check allowed methods for a contact resource
    question: Which HTTP methods does the contact resource accept?
  phrasing_ops: 2
  slug: infocert-contact-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Contact Resource API from InfoCert — 1 operation(s) for contact resource.
  name: InfoCert Contact Resource API
  phrasing_intents:
  - id: putCertificatesCertificateContact
    intent: Change a certificate contact's email or phone
    question: Can I update the email or mobile number on a certificate contact?
  phrasing_ops: 1
  slug: infocert-contact-resource-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Content API from InfoCert — 4 operation(s) for content.
  name: InfoCert Content API
  phrasing_intents:
  - id: getDefaultContent
    intent: Get a default content template
    question: How do I fetch the default content template by id?
  - id: getContent
    intent: Get content by document token
    question: How do I retrieve the content of a document by its token?
  - id: getContent_1
    intent: Get content by id
    question: How do I fetch content by its id?
  - id: options_3
    intent: Check allowed sub-resources for content
    question: Which sub-resources does the content endpoint accept?
  phrasing_ops: 4
  slug: infocert-content-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The createDossier API from InfoCert — 1 operation(s) for createdossier.
  name: InfoCert Create Dossier API
  phrasing_intents:
  - id: postNomtomTopServicesOnboardingService
    intent: Create a dossier for onboarding
    question: How do I start a new dossier for a TOP onboarding?
  phrasing_ops: 1
  slug: infocert-createdossier-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The credentials API from InfoCert — 5 operation(s) for credentials.
  name: InfoCert Credentials API
  phrasing_intents:
  - id: credentialsList
    intent: List credentials on a user
    question: Which digital credentials are linked to my user ID?
  - id: credentialsInfo
    intent: Get a credential's identity and certificate info
    question: What identity and certificate details does a credential hold?
  - id: credentialsAuthorize
    intent: Authorize a credential for remote signing
    question: How do I let a credential sign a hash remotely?
  - id: credentialsExtendTransaction
    intent: Extend a multi-signature transaction
    question: Can I extend the validity of a multi-signature transaction?
  - id: credentialsSendOTP
    intent: Start the OTP generation for a credential
    question: How do I start the online OTP generation for a credential?
  phrasing_ops: 5
  slug: infocert-credentials-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Dataset API from InfoCert — 9 operation(s) for dataset.
  name: InfoCert Dataset API
  phrasing_intents:
  - id: getDocumentCountryCardEmittersMapping
    intent: Map document card emitters for a country
    question: Which card emitter codes apply to a country's documents?
  - id: getDocumentCountryDocumentTypesMapping
    intent: Map document types for a country
    question: What document types are valid for a given country?
  - id: getDocumentCountrySerialTypesMapping
    intent: Map serial types for a country
    question: Which serial types are allowed for a country's documents?
  - id: getDocumentTypesMapping
    intent: Map all document types
    question: What are the allowed document types across all countries?
  - id: getSerialTypesMapping
    intent: Map all serial types
    question: Which serial type codes apply to all countries?
  - id: getPlaceCountryMapping
    intent: Get the place country mapping
    question: Which country codes are used for places in a dataset?
  - id: getPlaceCountryRegistrationMapping
    intent: Map VAT country registration codes
    question: Which country has which VAT registration code?
  - id: getPlaceSubdivision
    intent: Get the subdivisions of a country
    question: What are the administrative subdivisions of a country?
  phrasing_ops: 9
  slug: infocert-dataset-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Devisu API from InfoCert — 8 operation(s) for devisu.
  name: InfoCert Devisu API
  phrasing_intents:
  - id: complete
    intent: Mark a Devisu as complete
    question: How do I mark a Devisu as completed?
  - id: reject
    intent: Reject a Devisu
    question: How do I reject a Devisu?
  - id: sendotp
    intent: Send an OTP for a Devisu
    question: How do I send a one-time password to a signer of a Devisu?
  - id: sign
    intent: Sign a Devisu
    question: How do I sign a Devisu?
  - id: start_1
    intent: Start a Devisu
    question: How do I start a Devisu?
  - id: update
    intent: Update a Devisu
    question: How do I update a Devisu?
  - id: upload
    intent: Upload a file to a Devisu
    question: How do I upload a file to a Devisu?
  - id: options_5
    intent: Get CORS preflight for Devisu resources
    question: What CORS headers does the Devisu resource endpoint accept?
  phrasing_ops: 8
  slug: infocert-devisu-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: Endpoint to validate a certificate
  name: InfoCert Document Validation Controller API
  phrasing_intents:
  - id: validateCertificateCustom
    intent: Validate a single certificate document
    question: How do I check whether a single certificate file is valid?
  phrasing_ops: 1
  slug: infocert-documentvalidationcontroller-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: Dossier misc methods
  name: InfoCert Dossier API
  phrasing_intents:
  - id: getEvidenceContentUsingGET
    intent: Download an evidence file
    question: How do I download the actual file behind an evidence in a dossier?
  - id: getEvidenceUsingGET
    intent: Get an evidence record
    question: What type and side is a specific evidence in a dossier?
  - id: updateEvidenceMetadataUsingPUT
    intent: Update an evidence's metadata
    question: Can I change the category or side of an evidence I already added?
  - id: createEvidenceUsingPOST
    intent: Add an evidence to a dossier
    question: How do I upload a document as evidence in a dossier?
  - id: getAllEvidencesUsingGET
    intent: List all evidence in a dossier
    question: Which documents have been added as evidence to a dossier?
  - id: getPersonUsingGET
    intent: Get the person record in a dossier
    question: Who is the person behind a dossier?
  - id: getReportContentUsingGET
    intent: Download a report file
    question: How do I download the actual file of a report in a dossier?
  - id: getReportUsingGET
    intent: Get a report record
    question: What is the status of a specific report in a dossier?
  phrasing_ops: 11
  slug: infocert-dossier-api
- baseURL: https://api.infocert.digital/gosign/v5
  baseurl_source: contract
  description: GoSign OAuth2-accessed APIs for Dossiers
  name: InfoCert Dossiers API
  phrasing_intents:
  - id: createDossier
    intent: Create a dossier
    question: How do I create a new dossier in GoSign?
  - id: getDossierUsingGET
    intent: Get a dossier's content
    question: How do I read the content of a dossier without its documents?
  - id: deleteDossier
    intent: Delete a dossier
    question: How do I delete a dossier?
  - id: getDossierStatusUsingGET
    intent: Get a dossier's status
    question: What is the current status of a dossier?
  phrasing_ops: 4
  slug: infocert-dossiers-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Dsext API from InfoCert — 4 operation(s) for dsext.
  name: InfoCert Dsext API
  phrasing_intents:
  - id: issueAndSign
    intent: Issue and sign a digital service extension
    question: How do I issue and sign a digital service extension?
  - id: options_6
    intent: Check allowed sub-resources of a DSEXT
    question: Which sub-resources does a digital service extension support?
  - id: register
    intent: Register a digital service extension
    question: How do I register a digital service extension?
  - id: start_2
    intent: Start a digital service extension task
    question: How do I start a digital service extension task?
  phrasing_ops: 4
  slug: infocert-dsext-api
- baseURL: https://api.infocert.digital
  baseurl_source: contract
  description: The Enduser Activities - Preservation Process API from InfoCert — 2 operation(s) for enduser activities - preservation process.
  name: InfoCert Enduser Activities - Preservation Process API
  phrasing_intents:
  - id: preflightPreservation
    intent: Check a document for preservation ingestion
    question: Can I check a document's metadata and attachments before sending it for preservation?
  - id: preservation
    intent: Send a document for preservation as a SIP
    question: How do I send a document to SAFE LTA for preservation?
  phrasing_ops: 2
  slug: infocert-enduser-activities-preservation-process-api
- baseURL: https://api.infocert.digital
  baseurl_source: contract
  description: The Enduser Activities - Preservation Process Info API from InfoCert — 6 operation(s) for enduser activities - preservation process info.
  name: InfoCert Enduser Activities - Preservation Process Info API
  phrasing_intents:
  - id: getPreservationProcessByExternalRefIdDeprecated
    intent: Look up a preservation job by external reference
    question: How do I find a preservation or rectification job using my own reference ID?
  - id: getPreservationProcessByExternalRefId
    intent: Look up a preservation process by external ID
    question: Which preservation process was ingested under my external reference ID?
  - id: getPreservationProcess
    intent: Get a preservation job
    question: What is the status of a preservation job?
  - id: getDepositAttestation
    intent: Get a deposit slip attestation
    question: Where do I get the deposit slip attestation for a preservation job?
  - id: getAipSummaryId
    intent: Get an AIP summary and ID
    question: What is the AIP summary for a preservation job?
  - id: getDocumentInfo
    intent: Get document preservation info
    question: What is the preservation status of a document?
  phrasing_ops: 6
  slug: infocert-enduser-activities-preservation-process-info-api
- baseURL: https://api.infocert.digital
  baseurl_source: contract
  description: The Enduser/Auditor Activities - Archive Searching API from InfoCert — 1 operation(s) for enduser/auditor activities - archive searching.
  name: InfoCert Enduser/Auditor Activities - Archive Searching API
  phrasing_intents:
  - id: searchArchiveAips
    intent: Search archived AIPs
    question: How do I search the archive for AIPs matching certain clauses?
  phrasing_ops: 1
  slug: infocert-enduser-auditor-activities-archive-searching-api
- baseURL: https://api.infocert.digital
  baseurl_source: contract
  description: The Enduser/Auditor Activities - Get History Rectified AIP Integrity API from InfoCert — 3 operation(s) for enduser/auditor activities - get history rectified aip integrity.
  name: InfoCert Enduser/Auditor Activities - Get History Rectified AIP Integrity API
  phrasing_intents:
  - id: getAncestorArchivingEvidencePackageDescriptor
    intent: Get the archiving evidence package descriptor
    question: Where can I get the archiving evidence package descriptor for an ancestor AIP?
  - id: getAncestorSignaturesEvidencePreservedDocument
    intent: Get the signature evidence for a preserved document
    question: Can I validate the signature and timestamp of a preserved document's archiving evidence?
  - id: getAncestorChecksum
    intent: Check a preserved document's integrity
    question: Is the preserved document's checksum valid?
  phrasing_ops: 3
  slug: infocert-enduser-auditor-activities-get-history-rectified-aip-integrity-api
- baseURL: https://api.infocert.digital
  baseurl_source: contract
  description: The Enduser/Auditor Activities - Get Rectified AIP & Documents Info API from InfoCert — 4 operation(s) for enduser/auditor activities - get rectified aip & documents info.
  name: InfoCert Enduser/Auditor Activities - Get Rectified AIP & Documents Info API
  phrasing_intents:
  - id: getAipHistoryInfo
    intent: Get the preservation chain of an AIP
    question: How do I see the preservation history of an AIP?
  - id: getAncestorAipDetails
    intent: Get details of an ancestor AIP
    question: What are the details of an ancestor AIP?
  - id: downloadAncestorAip
    intent: Download an ancestor AIP
    question: How do I download an ancestor AIP?
  - id: downloadAncestorDocument
    intent: Download the document of an ancestor AIP
    question: How do I download the document behind an ancestor AIP?
  phrasing_ops: 4
  slug: infocert-enduser-auditor-activities-get-rectified-aip-documents-info-api
- baseURL: https://api.infocert.digital
  baseurl_source: contract
  description: The Enduser/Auditor Activities - Get Standard AIP & Documents Info API from InfoCert — 3 operation(s) for enduser/auditor activities - get standard aip & documents info.
  name: InfoCert Enduser/Auditor Activities - Get Standard AIP & Documents Info API
  phrasing_intents:
  - id: getAipDetails
    intent: Get details of a preservation or rectification document
    question: What details are stored for a SIP submission?
  - id: downloadAip
    intent: Download the AIP of a document
    question: How do I download the archival information package for a SIP?
  - id: downloadDocument
    intent: Download a document's representation
    question: Can I download the actual file behind a SIP submission?
  phrasing_ops: 3
  slug: infocert-enduser-auditor-activities-get-standard-aip-documents-info-api
- baseURL: https://api.infocert.digital
  baseurl_source: contract
  description: The Enduser/Auditor Activities - Get Standard AIP Integrity API from InfoCert — 3 operation(s) for enduser/auditor activities - get standard aip integrity.
  name: InfoCert Enduser/Auditor Activities - Get Standard AIP Integrity API
  phrasing_intents:
  - id: getArchivingEvidencePackageDescriptor
    intent: Get the archiving evidence package descriptor
    question: What does the archiving evidence package descriptor contain for an AIP?
  - id: getSignaturesEvidencePreservedDocument
    intent: Get signature evidence for a preserved document
    question: How do I validate the signature and timestamp of a signed preserved document?
  - id: getChecksum
    intent: Check a preserved document's integrity
    question: Is the preserved document's checksum valid?
  phrasing_ops: 3
  slug: infocert-enduser-auditor-activities-get-standard-aip-integrity-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Enrollment Api API from InfoCert — 2 operation(s) for enrollment api.
  name: InfoCert Enrollment API
  phrasing_intents:
  - id: postEnrollment
    intent: Enroll a signer with a PKCS#10 certificate request
    question: How do I enroll a signer using a PKCS#10 certificate request?
  - id: postEnrollmentDnq
    intent: Get a unique DN qualifier for enrollment
    question: What DN qualifier value do I need to enroll a signer?
  phrasing_ops: 2
  slug: infocert-enrollment-api-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Enrollment API from InfoCert — 7 operation(s) for enrollment.
  name: InfoCert Enrollment API
  phrasing_intents:
  - id: acceptconditions_1
    intent: Accept the enrollment terms
    question: How do I accept the terms of the enrollment process?
  - id: createcertificate
    intent: Create a certificate for an enrollment
    question: How do I generate a certificate for an enrollment?
  - id: preparesignature
    intent: Prepare a signature for an enrollment
    question: How do I prepare a signature for an enrollment?
  - id: sendotp_1
    intent: Send an OTP for an enrollment
    question: How do I send a one-time password for an enrollment?
  - id: signcontracts
    intent: Sign contracts for an enrollment
    question: How do I sign the contracts for an enrollment?
  - id: start_3
    intent: Start an enrollment
    question: How do I kick off an enrollment process?
  - id: options_7
    intent: Check allowed sub-resources for an enrollment
    question: Which sub-resources can I use on an enrollment?
  phrasing_ops: 7
  slug: infocert-enrollment-api
- baseURL: https://gosign-be.infocert.it/gosign/api/v5r1
  baseurl_source: contract
  description: The Envelopes API from InfoCert — 13 operation(s) for envelopes.
  name: InfoCert Envelopes API
  phrasing_intents:
  - id: insertEnvelope
    intent: Create a GoSign envelope
    question: How do I create a new envelope in GoSign?
  - id: cancelEnvelope
    intent: Stop a GoSign envelope
    question: How do I stop a GoSign envelope so no one can sign it?
  - id: postEnvelopesByEnveExtIdNotify
    intent: Notify a GoSign envelope's work status
    question: How do I send a working notification for a GoSign envelope?
  - id: postEnvelopesByEnveExtIdNotifyStatusChanged
    intent: Notify a GoSign envelope status change
    question: How do I tell GoSign that an envelope's status changed?
  - id: getEnvelopesByEnveExtIdManagersByUserExtIdStatus
    intent: Check if a user can work on an envelope
    question: Is a given user allowed to work on an envelope?
  - id: getEnvelopesByEnveExtIdManagersByUserExtIdForByOriginalUserExtIdStatus
    intent: Check whether a substituted user can work the envelope
    question: Is the envelope still available to a user who substituted for the original user?
  - id: postEnvelopes
    intent: Create an Infocert Sign envelope
    question: How do I create an envelope in Infocert Sign?
  - id: putEnvelopesByExternalIdCancel
    intent: Stop an Infocert Sign envelope
    question: How do I stop an Infocert Sign envelope so no one can sign it?
  phrasing_ops: 13
  slug: infocert-envelopes-api
- baseURL: https://api.infocert.digital/einvoicing/sdigate/v1
  baseurl_source: contract
  description: The exhibition API from InfoCert — 2 operation(s) for exhibition.
  name: InfoCert Exhibition API
  phrasing_intents:
  - id: getDocumentsByDocumentIdExhibition
    intent: Download a preserved package as a zip
    question: How do I download the preserved package of an exhibition document?
  - id: getDocumentsByDocumentIdExhibitionweb
    intent: Get parameters to retrieve an exhibition web page
    question: What POST parameters do I need to retrieve an exhibition web page?
  phrasing_ops: 2
  slug: infocert-exhibition-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Fgenrollment API from InfoCert — 4 operation(s) for fgenrollment.
  name: InfoCert Fgenrollment API
  phrasing_intents:
  - id: acceptconditions_2
    intent: Accept the enrollment terms
    question: How do I accept the terms for a pending enrollment?
  - id: enroll
    intent: Enroll a customer in the program
    question: How do I enroll a customer in the enrollment program?
  - id: start_4
    intent: Start a family enrollment
    question: How do I kick off the family enrollment process for a parent?
  - id: options_8
    intent: Get allowed methods for family enrollment
    question: Which HTTP methods does the family enrollment sub-resource accept?
  phrasing_ops: 4
  slug: infocert-fgenrollment-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Fgsign API from InfoCert — 7 operation(s) for fgsign.
  name: InfoCert Fgsign API
  phrasing_intents:
  - id: authenticate
    intent: Authenticate a fgsign session
    question: How do I authenticate a fgsign session for a user?
  - id: enroll_1
    intent: Enroll a user in fgsign
    question: How do I enroll a user in fgsign?
  - id: prepareenrollment
    intent: Prepare fgsign enrollment
    question: How do I prepare a user for fgsign enrollment?
  - id: sendotp_2
    intent: Send an OTP for fgsign
    question: How do I send an OTP to a user for fgsign?
  - id: signcontracts_1
    intent: Sign contracts with fgsign
    question: How do I sign contracts using fgsign?
  - id: start_5
    intent: Start an fgsign session
    question: How do I start an fgsign session for a user?
  - id: options_9
    intent: Check fgsign sub-resources
    question: What sub-resources does fgsign support for a user?
  phrasing_ops: 7
  slug: infocert-fgsign-api
- baseURL: https://mtlsapi.infocert.digital/api/v2/mailboxes
  baseurl_source: contract
  description: The Folder API from InfoCert — 6 operation(s) for folder.
  name: InfoCert Folder API
  phrasing_intents:
  - id: listFolders
    intent: List folders in a mailbox
    question: What folders exist in a mailbox?
  - id: createFolder
    intent: Create a folder in a mailbox
    question: How do I create a folder inside a mailbox?
  - id: getFolder
    intent: Get a folder's details
    question: What are the details of a folder in a mailbox?
  - id: deleteFolder
    intent: Delete a folder and its contents
    question: How do I delete a folder and everything in it?
  - id: renameFolder
    intent: Rename or move a folder
    question: How do I rename a folder in a mailbox?
  - id: listMessages
    intent: List messages in a legal mailbox folder
    question: Which PEC messages are already received in a LegalMail mailbox folder?
  - id: deleteMessages
    intent: Delete messages in a folder
    question: How do I delete several messages from a folder at once?
  - id: listMessagesMIME
    intent: List messages in a folder with MIME data
    question: How do I list messages in a folder with their MIME data?
  phrasing_ops: 10
  slug: infocert-folder-api
- baseURL: https://mtlsapi.infocert.digital/api/v1
  baseurl_source: contract
  description: Generic resources
  name: InfoCert Generic API
  phrasing_intents:
  - id: welcome
    intent: Welcome the provisioning service
    question: Is the legalmail provisioning service up?
  - id: retrieveOperationStatus
    intent: List pending provisioning operations
    question: Which legalmail provisioning operations are still pending?
  - id: retrieveOperation
    intent: Check the status of a provisioning operation
    question: Has my legalmail provisioning operation finished?
  phrasing_ops: 3
  slug: infocert-generic-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Grsign API from InfoCert — 4 operation(s) for grsign.
  name: InfoCert Grsign API
  phrasing_intents:
  - id: getDocument
    intent: Download a signed document
    question: How do I download the signed document for a GR-SIGN transaction?
  - id: updateDocument
    intent: Update a signed document
    question: Can I update the signed document of a GR-SIGN transaction?
  - id: start_6
    intent: Start GR-SIGN signing
    question: How do I kick off the GR-SIGN signing process for a document?
  - id: update_1
    intent: Update a GR-SIGN transaction
    question: Can I update a GR-SIGN transaction after it starts?
  - id: options_10
    intent: Check supported methods for a grsign resource
    question: What HTTP methods does the grsign endpoint accept for a certificate?
  phrasing_ops: 5
  slug: infocert-grsign-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The info API from InfoCert — 1 operation(s) for info.
  name: InfoCert Info API
  phrasing_intents:
  - id: info
    intent: Get service and API information
    question: What does the remote service report about itself and its APIs?
  - id: getInfo
    intent: Get build information
    question: Which version and build of the service am I connected to?
  phrasing_ops: 2
  slug: infocert-info-api
- baseURL: https://api.infocert.digital/einvoicing/sdigate/v1
  baseurl_source: contract
  description: The invoice API from InfoCert — 16 operation(s) for invoice.
  name: InfoCert Invoice API
  phrasing_intents:
  - id: postDocumentsInvoices
    intent: Create and start an invoice
    question: How do I create a new invoice and kick off its processing right away?
  - id: postDocumentsInvoicesPassiveByInvoiceIdAutofattura
    intent: Create an autofattura for an invoice
    question: How do I generate an autofattura from an invoice I already received?
  - id: postDocumentsLongtermArchive
    intent: Archive an invoice or notice
    question: How do I archive an invoice for long-term storage?
  - id: getDocumentsInvoicesActive
    intent: List invoices in the active flow
    question: Which invoices are in the active flow right now?
  - id: getDocumentsInvoicesPassive
    intent: List invoices in the passive flow
    question: Which invoices have been received in the passive flow?
  - id: getDocumentsInvoicesByInvoiceIdAttachments
    intent: List attachments of an invoice
    question: What attachments are attached to a specific invoice?
  - id: postDocumentsInvoicesByInvoiceIdAttachments
    intent: Add an attachment to an invoice
    question: How do I attach a file to an invoice that is already in progress?
  - id: postDocumentsInvoicesByInvoiceIdProcess
    intent: Start processing an invoice
    question: How do I kick off processing for an invoice that was created but not processed?
  phrasing_ops: 17
  slug: infocert-invoice-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Liveid API from InfoCert — 7 operation(s) for liveid.
  name: InfoCert Liveid API
  phrasing_intents:
  - id: getBranch
    intent: Get a branch of a LiveID
    question: How do I fetch one branch of a LiveID?
  - id: searchBranches
    intent: Search branches of a LiveID
    question: Can I search a LiveID's branches by criteria?
  - id: dequeue
    intent: Dequeue a LiveID
    question: How do I dequeue a LiveID?
  - id: getDossier
    intent: Get a LiveID dossier
    question: What is in a LiveID dossier?
  - id: queue
    intent: Queue a LiveID
    question: How do I queue a LiveID?
  - id: start_7
    intent: Start a LiveID
    question: How do I start a LiveID?
  - id: options_11
    intent: Check allowed sub-resources for a LiveID
    question: Which sub-resources are allowed for a LiveID?
  phrasing_ops: 7
  slug: infocert-liveid-api
- baseURL: https://eid-gateway.infocert.it
  baseurl_source: contract
  description: Logout Controller
  name: InfoCert Logout Controller API
  phrasing_intents:
  - id: logoutUsingDELETE
    intent: Invalidate an access token and its refresh token
    question: How do I revoke a user's access and refresh tokens?
  - id: logoutUsingGET
    intent: Invalidate an id token and access token
    question: How do I sign a user out of the OAuth2 session with a logout URL?
  phrasing_ops: 2
  slug: infocert-logout-controller-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Longterm API from InfoCert — 6 operation(s) for longterm.
  name: InfoCert Longterm API
  phrasing_intents:
  - id: hashSign
    intent: Hash a long-term signature
    question: How do I create a hash for a long-term signature?
  - id: issueandsign
    intent: Issue and sign a longterm certificate
    question: How do I issue and sign a long-term certificate from an issuer?
  - id: register_1
    intent: Register a long-term document
    question: How do I register a long-term document?
  - id: sendotp_3
    intent: Send an OTP for long-term signing
    question: How do I send a one-time password for long-term signing?
  - id: start_8
    intent: Start long-term signing
    question: How do I start the long-term signing process?
  - id: options_12
    intent: Check allowed sub-resources for a longterm certificate
    question: What sub-resources can I call on a longterm certificate?
  phrasing_ops: 6
  slug: infocert-longterm-api
- baseURL: https://mtlsapi.infocert.digital/api/v2/mailboxes
  baseurl_source: contract
  description: The Mailbox API from InfoCert — 4 operation(s) for mailbox.
  name: InfoCert Mailbox API
  phrasing_intents:
  - id: listMailboxes
    intent: List mailboxes I can access
    question: Which mailboxes can I read?
  - id: getMailbox
    intent: Get a mailbox's details
    question: What are the details of one mailbox?
  - id: getMailboxQuota
    intent: Get a mailbox's quota
    question: How much storage does a mailbox have?
  - id: getMailboxes
    intent: List all readable mailboxes
    question: Can I list every mailbox I can read?
  phrasing_ops: 4
  slug: infocert-mailbox-api
- baseURL: https://mtlsapi.infocert.digital/api/v1
  baseurl_source: contract
  description: Mailbox configuration related resources
  name: InfoCert Mailboxes Configuration API
  phrasing_intents:
  - id: getMailboxConfiguration
    intent: Get a mailbox's configuration
    question: What settings does a specific mailbox have?
  - id: putConfigurationMailbox
    intent: Set mailbox configuration
    question: How do I change the settings of a mailbox?
  phrasing_ops: 2
  slug: infocert-mailboxes-configuration-api
- baseURL: https://api.infocert.digital
  baseurl_source: contract
  description: The Manager Activities - Provisioning - Company & Document Class API from InfoCert — 6 operation(s) for manager activities - provisioning - company & document class.
  name: InfoCert Manager Activities - Provisioning - Company & Document Class API
  phrasing_intents:
  - id: createCompany
    intent: Create a company in a company group
    question: How do I create a new company under a company group?
  - id: createDocumentClass
    intent: Create a document class for a company
    question: How do I define a new document class for a company?
  - id: getDocumentClassListByCompanyInternational
    intent: List a company's document classes (international)
    question: What document classes are defined for a company in the international provisioning?
  - id: getDocumentClassListByCompanyItaly
    intent: List a company's document classes in Italy
    question: Which document classes are provisioned for a company in the Italian SAFE LTA provisioning?
  - id: getDocumentClassMimeTypeList
    intent: List allowed document MIME types
    question: Which MIME types can I use for document classes?
  - id: deleteDocumentClass
    intent: Delete a document class from a company
    question: How do I remove a document class from a company?
  phrasing_ops: 6
  slug: infocert-manager-activities-provisioning-company-document-class-api
- baseURL: https://api.infocert.digital
  baseurl_source: contract
  description: The Manager Activities - Provisioning - Users API from InfoCert — 4 operation(s) for manager activities - provisioning - users.
  name: InfoCert Manager Activities - Provisioning - Users API
  phrasing_intents:
  - id: getCompanyGroupUserList
    intent: List users in a company group
    question: Who are the users in a company group?
  - id: createCompanyGroupUserWillBeDeprecated
    intent: Create a user in a company group (legacy)
    question: Can I still create a user in a company group with the older endpoint?
  - id: createCompanyGroupUser
    intent: Create a company group user (recommended)
    question: What is the strongly recommended way to add a user to a company group?
  - id: getCompanyUserList
    intent: List users of a company
    question: Who is registered as a user at my company?
  - id: createCompanyUserWillBeDeprecated
    intent: Create a user in a company (legacy)
    question: Can I still create a user for a single company with the older endpoint?
  - id: createCompanyUser
    intent: Add a user to a company
    question: How do I register a new employee user at my company?
  phrasing_ops: 6
  slug: infocert-manager-activities-provisioning-users-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Meeting API from InfoCert — 1 operation(s) for meeting.
  name: InfoCert Meeting API
  phrasing_intents:
  - id: downloadRecordsUsingGET
    intent: Download meeting recordings
    question: How do I download the recordings of a meeting?
  phrasing_ops: 1
  slug: infocert-meeting-api
- baseURL: https://mtlsapi.infocert.digital/api/v1
  baseurl_source: contract
  description: The Message API from InfoCert — 5 operation(s) for message.
  name: InfoCert Message API
  phrasing_intents:
  - id: listMessagesInFolder
    intent: List messages in a mailbox folder
    question: Which messages are in a particular folder of my mailbox?
  - id: fullyExplodedMessage
    intent: Download a message as exploded JSON
    question: Can I get a message's full JSON structure with all parts?
  - id: rawMessageDownload
    intent: Download a message as raw EML
    question: How do I download a legalmail message as its raw eml file?
  - id: sendMessage
    intent: Send a legalmail message from JSON
    question: How do I send a legalmail message from a JSON body and attachments?
  - id: sendRawMessage
    intent: Send a raw EML legalmail message
    question: Can I send an existing eml file as a legalmail message?
  phrasing_ops: 5
  slug: infocert-message-api
- baseURL: https://mtlsapi.infocert.digital/api/v2/mailboxes
  baseurl_source: contract
  description: The Message Reading API from InfoCert — 2 operation(s) for message reading.
  name: InfoCert Message Reading API
  phrasing_intents:
  - id: getMessage
    intent: Get a message in REM-ready format
    question: How do I get a PEC or REM-ready version of a message in one of my mailboxes?
  - id: deleteMessage
    intent: Delete a message from a mailbox
    question: How do I delete a message from one of my mailboxes?
  - id: updateMessage
    intent: Mark a message seen or unread
    question: How do I mark a specific message in a mailbox as seen?
  - id: getMessageMIME
    intent: Download a message as raw EML
    question: Can I download a legal email as a full .eml with attachments?
  phrasing_ops: 4
  slug: infocert-message-reading-api
- baseURL: https://mtlsapi.infocert.digital/api/v2/mailboxes
  baseurl_source: contract
  description: The Message Sending API from InfoCert — 3 operation(s) for message sending.
  name: InfoCert Message Sending API
  phrasing_intents:
  - id: sendMessage
    intent: Send a registered PEC message (deprecated)
    question: How do I send a registered PEC message from a JSON representation?
  - id: createSubmission
    intent: Submit a registered PEC message
    question: How do I submit a registered message to send?
  - id: sendMessageMIME
    intent: Send a PEC message from MIME content
    question: How do I send a PEC message from MIME content?
  phrasing_ops: 3
  slug: infocert-message-sending-api
- baseURL: https://mtlsapi.infocert.digital/api/v1
  baseurl_source: contract
  description: Resources to handling the association between users (secondary or identities) to mailbox
  name: InfoCert Multi-accessed mailbox API
  phrasing_intents:
  - id: getMultiAccessedByUserid
    intent: List mailboxes a user can access
    question: Which multi-accessed mailboxes can a given user open?
  - id: getMultiAccessedByMailbox
    intent: List who has access to a mailbox
    question: Who has access to a particular multi-accessed mailbox?
  - id: addMultiAccessToMailbox
    intent: Add a user to a mailbox
    question: How do I give someone access to a multi-accessed mailbox?
  - id: removeMultiAccessToMailbox
    intent: Remove a user from a mailbox
    question: How do I revoke someone's access to a mailbox?
  phrasing_ops: 4
  slug: infocert-multi-accessed-mailbox-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Multiple Dispatches API from InfoCert — 1 operation(s) for multiple dispatches.
  name: InfoCert Multiple Dispatches API
  phrasing_intents:
  - id: createMultipleDispatches
    intent: Send a campaign to many recipients at once
    question: How do I send a campaign to a large list of recipients in one request?
  phrasing_ops: 1
  slug: infocert-multiple-dispatches-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Neades API from InfoCert — 5 operation(s) for neades.
  name: InfoCert Neades API
  phrasing_intents:
  - id: preparesignature_1
    intent: Prepare a document for signature
    question: How do I prepare a Neades document for signature?
  - id: sendotp_4
    intent: Send an OTP for a Neades document
    question: How do I send a one-time code to a signer for a Neades document?
  - id: signcontracts_2
    intent: Sign a Neades document
    question: How do I sign a contract through Neades?
  - id: start_9
    intent: Start a Neades signing session
    question: How do I kick off a Neades signing session?
  - id: options_13
    intent: Check allowed sub-resources on a Neades document
    question: Which sub-resources does a Neades document support?
  phrasing_ops: 5
  slug: infocert-neades-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: Set of Endpoints to perform a simple (non-qualified) validation of a signed document
  name: InfoCert Non Qualified Document Validation Controller API
  phrasing_intents:
  - id: validateDocumentCustom
    intent: Validate a signed document
    question: How do I check whether a signed PDF document is valid?
  phrasing_ops: 1
  slug: infocert-nonqualifieddocumentvalidationcontroller-api
- baseURL: https://api.infocert.digital/einvoicing/sdigate/v1
  baseurl_source: contract
  description: The notice API from InfoCert — 3 operation(s) for notice.
  name: InfoCert Notice API
  phrasing_intents:
  - id: getDocumentsNoticesByNoticeId
    intent: Get a notice
    question: What are the details of a specific notice?
  - id: getDocumentsNoticesByNoticeIdContent
    intent: Get the content of a notice
    question: Can I download the content of a notice?
  - id: getDocumentsNotices
    intent: List notices
    question: Which notices have I received in a given period?
  phrasing_ops: 3
  slug: infocert-notice-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Oneshot API from InfoCert — 6 operation(s) for oneshot.
  name: InfoCert Oneshot API
  phrasing_intents:
  - id: hashSign_1
    intent: Hash-sign an oneshot document
    question: How do I hash-sign a document in an oneshot session?
  - id: issueandsign_1
    intent: Issue and sign an oneshot document
    question: How do I issue a certificate and sign it in one oneshot step?
  - id: register_2
    intent: Register an oneshot session
    question: How do I register a new oneshot session?
  - id: sendotp_5
    intent: Send an OTP for an oneshot session
    question: How do I send a one-time password to a user in an oneshot session?
  - id: start_10
    intent: Start an oneshot session
    question: How do I kick off an oneshot session?
  - id: options_14
    intent: Check allowed methods for an oneshot sub-resource
    question: Which HTTP methods does an oneshot sub-resource accept?
  phrasing_ops: 6
  slug: infocert-oneshot-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Order API from InfoCert — 2 operation(s) for order.
  name: InfoCert Order API
  phrasing_intents:
  - id: create
    intent: Create an order
    question: How do I create a new order?
  - id: options_15
    intent: Check allowed sub-resources on an order
    question: Which sub-resources can I use on an order?
  phrasing_ops: 2
  slug: infocert-order-api
- baseURL: https://mtlsapi.infocert.digital/api/v2/mailboxes
  baseurl_source: contract
  description: These endpoints let the messages be organised in folders and subfolders. They require a premium subscription to be accessed. Access to these endpoints requires the "busapiv2-mailboxes:org-msg" token s
  name: InfoCert Organise Messages API
  phrasing_intents:
  - id: addMessageMIME
    intent: Add a MIME message to a folder
    question: How do I add an email message to a folder in my mailbox?
  - id: addLocationToMessage
    intent: Move or copy a message to a folder
    question: Can I move a message from one folder to another in the same mailbox?
  phrasing_ops: 2
  slug: infocert-organise-messages-api
- baseURL: https://api.infocert.digital/einvoicing/sdigate/v1
  baseurl_source: contract
  description: The paginated API from InfoCert — 4 operation(s) for paginated.
  name: InfoCert Paginated API
  phrasing_intents:
  - id: getCompanies
    intent: List companies
    question: Which companies are registered in Infocert?
  - id: getDocumentsInvoicesActive
    intent: List invoices in the active flow
    question: What invoices have I sent out in the active flow?
  - id: getDocumentsInvoicesPassive
    intent: List invoices in the passive flow
    question: Which invoices have been received in the passive flow?
  - id: getDocumentsNotices
    intent: List notices
    question: What notices have been received in the active or passive flow?
  phrasing_ops: 4
  slug: infocert-paginated-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Persondata API from InfoCert — 5 operation(s) for persondata.
  name: InfoCert Persondata API
  phrasing_intents:
  - id: end
    intent: End a person data record
    question: How do I end a person data record?
  - id: start_11
    intent: Start a person data record
    question: How do I start a person data record?
  - id: update_2
    intent: Update a person data record
    question: How do I update a person data record?
  - id: upload_1
    intent: Upload data for a person data record
    question: How do I upload data for a person data record?
  - id: options_16
    intent: Check CORS preflight for person data
    question: Can my browser safely request person data sub-resources on a customer?
  phrasing_ops: 5
  slug: infocert-persondata-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: Endpoints to preserve and retrieve information about preservation profiles, ETSI TS 119 512 compliant
  name: InfoCert Preservation API
  phrasing_intents:
  - id: postQpresV1PreservePO
    intent: Preserve a purchase order
    question: How do I preserve a purchase order for qualified preservation?
  - id: postQpresV1RetrieveInfo
    intent: Retrieve information about a preservation request
    question: Can I look up the details of a qualified preservation request by its preservation ID?
  phrasing_ops: 2
  slug: infocert-preservation-api-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Process API from InfoCert — 15 operation(s) for process.
  name: InfoCert Process API
  phrasing_intents:
  - id: getActionModelUsingGET
    intent: Get the data model for a process action
    question: What does the data model look like for a specific action in a process instance?
  - id: performActionUsingPUT
    intent: Execute a process action
    question: How do I trigger a specific action on a process instance?
  - id: getAvailableActionsUsingGET
    intent: List ready actions on a process instance
    question: Which actions are available and ready to run on a process instance?
  - id: getDataStoragesUsingGET
    intent: List data storages on a process instance
    question: What data storages are attached to a process instance?
  - id: getProcessStatusUsingGET
    intent: Get the status of a process instance
    question: Is my process instance running, paused or finished?
  - id: getProcessInstanceUsingGET
    intent: Get a process instance
    question: What are the details of a process instance?
  - id: startProcessUsingPOST
    intent: Start a new process instance
    question: How do I start a new instance of a process?
  - id: postTopRest10ByTaskName{taskId}issueandsign
    intent: Issue and sign an OTP for a TOP task
    question: How do I send the OTP received on my phone to sign a TOP document?
  phrasing_ops: 17
  slug: infocert-process-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Process Types API from InfoCert — 7 operation(s) for process types.
  name: InfoCert Process Types API
  phrasing_intents:
  - id: createProcessType
    intent: Create a process type
    question: How do I define a new process type for sending notices?
  - id: getProcessType
    intent: Get a process type's details
    question: What channels and settings does a process type have?
  - id: updateProcessType
    intent: Update a process type
    question: Can I change the channels on a process type that already has campaigns?
  - id: deleteProcessType
    intent: Delete a process type
    question: How do I delete a process type that has no dispatches?
  - id: disableProcessType
    intent: Disable a process type
    question: Can I make a process type unusable without deleting it?
  - id: enableProcessType
    intent: Enable a disabled process type
    question: Can I turn a disabled process type back on?
  - id: draftProcessType
    intent: Set a process type to draft
    question: How do I put a process type back into draft if it was never used?
  - id: getTemplatePlaceholders
    intent: List placeholders in a process type's templates
    question: Which placeholders are used in the message templates of a process type?
  phrasing_ops: 10
  slug: infocert-process-types-api
- baseURL: https://api.infocert.digital/einvoicing/sdigate/v1
  baseurl_source: contract
  description: The provisioning API from InfoCert — 6 operation(s) for provisioning.
  name: InfoCert Provisioning API
  phrasing_intents:
  - id: getCompaniesByCompanyIdProvisioning
    intent: Get a company's full provisioning
    question: What is provisioned for a company overall?
  - id: getCompaniesByCompanyIdProvisioningPecInbound
    intent: Get a company's PEC inbox provisioning
    question: What PEC inbox is set up for a company?
  - id: postCompaniesByCompanyIdProvisioningPecInbound
    intent: Set a company's PEC inbox provisioning
    question: How do I set the incoming PEC email for a company?
  - id: getCompaniesByCompanyIdProvisioningPecOutbound
    intent: Get a company's PEC outbox provisioning
    question: What PEC outbox is provisioned for a company?
  - id: postCompaniesByCompanyIdProvisioningPecOutbound
    intent: Set a company's PEC outbox provisioning
    question: How do I set the outgoing PEC email for a company?
  - id: getCompaniesByCompanyIdProvisioningLegalarchiving
    intent: Get a company's legal archiving provisioning
    question: What legal archiving is provisioned for a company?
  - id: postCompaniesByCompanyIdProvisioningLegalarchiving
    intent: Create a legal archiving bucket
    question: How do I create a storage bucket for legal archiving?
  - id: getCompaniesByCompanyIdProvisioningFirma
    intent: Get a company's digital signature provisioning
    question: What digital signature assets are provisioned for a company?
  phrasing_ops: 10
  slug: infocert-provisioning-api
- baseURL: https://mtlsapi.infocert.digital/api/v1
  baseurl_source: contract
  description: Provisioning Mailboxes-related resources
  name: InfoCert Provisioning Mailbox API
  phrasing_intents:
  - id: listMailboxes
    intent: List legal mailboxes
    question: Which legal mailboxes does my account have?
  - id: createMailboxes
    intent: Create legal mailboxes
    question: How do I provision a new legal mailbox?
  - id: changeMailboxesLifeCycle
    intent: Revoke or reactivate mailboxes
    question: How do I revoke a legal mailbox?
  - id: getMailbox
    intent: Get a legal mailbox
    question: What are the details of one legal mailbox?
  - id: transformMailbox
    intent: Change a mailbox's type
    question: How do I change a mailbox's type?
  phrasing_ops: 5
  slug: infocert-provisioning-mailbox-api
- baseURL: https://mtlsapi.infocert.digital/api/v1
  baseurl_source: contract
  description: Provisioning Mailbox Services-related resources
  name: InfoCert Provisioning Mailbox Services API
  phrasing_intents:
  - id: getMailboxServices
    intent: List services on a mailbox
    question: Which services are provisioned on a mailbox?
  - id: createMailboxServices
    intent: Add services to a mailbox
    question: How do I provision new services on a mailbox?
  - id: editOrDeleteMailboxServices
    intent: Edit or delete mailbox services
    question: How do I change or remove services provisioned on a mailbox?
  phrasing_ops: 3
  slug: infocert-provisioning-mailbox-services-api
- baseURL: https://mtlsapi.infocert.digital/api/v1
  baseurl_source: contract
  description: Resources to change passwords for mailboxes and users (secondary or identities)
  name: InfoCert Provisioning Password handling API
  phrasing_intents:
  - id: changeIdentityPassword
    intent: Force or reset a user's password
    question: How do I force a new password on a user account?
  - id: changeMailboxesPassword
    intent: Force or reset a mailbox password
    question: How do I set a new password on a mailbox?
  - id: resetMailboxesPassword
    intent: Send a password reset link to a custom mailbox
    question: How do I send a password reset link to a custom mailbox?
  phrasing_ops: 3
  slug: infocert-provisioning-password-handling-api
- baseURL: https://mtlsapi.infocert.digital/api/v1
  baseurl_source: contract
  description: Provisioning Users-related resources
  name: InfoCert Provisioning Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in an account
    question: Which users are provisioned in my legalmail account?
  - id: actionOnUser
    intent: Revoke or reactivate users
    question: How do I revoke a user's access to legalmail?
  - id: getSingleUser
    intent: Get a user's information
    question: What are the details of one user?
  - id: createSecondaryUser
    intent: Create secondary users for a mailbox
    question: How do I add someone as a secondary user to a mailbox?
  - id: createIdentites
    intent: Create standalone identities
    question: How do I create a user who can access several mailboxes?
  phrasing_ops: 5
  slug: infocert-provisioning-users-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: Set of Endpoints to perform a qualified validation of a signed document
  name: InfoCert Qualified Document Validation Controller API
  phrasing_intents:
  - id: validateDocumentCustom
    intent: Validate a single signed document
    question: How do I check whether a single signed document is valid?
  phrasing_ops: 1
  slug: infocert-qualifieddocumentvalidationcontroller-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Queue API from InfoCert — 1 operation(s) for queue.
  name: InfoCert Queue API
  phrasing_intents:
  - id: getQueuePositionUsingGET
    intent: Find an item's position in the queue
    question: Where is a particular item in the queue?
  phrasing_ops: 1
  slug: infocert-queue-api
- baseURL: https://mtlsapi.infocert.digital/api/v2/mailboxes
  baseurl_source: contract
  description: These endpoints are designed to be ready for the transition to REM, with no change to the client code.
  name: InfoCert REM Ready API
  phrasing_intents:
  - id: getSubmissionStatus
    intent: Check a submission's acceptance and consignment
    question: Has my submission been accepted or consigned?
  phrasing_ops: 1
  slug: infocert-rem-ready-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Remotesign API from InfoCert — 5 operation(s) for remotesign.
  name: InfoCert Remotesign API
  phrasing_intents:
  - id: preparesignature_2
    intent: Prepare a remote signature
    question: How do I prepare a remote signature for a contract?
  - id: sendotp_6
    intent: Send an OTP for remote signing
    question: How do I send a one-time code to a signer for remote signing?
  - id: signcontracts_3
    intent: Sign contracts remotely
    question: How do I sign a contract remotely with a remote signature?
  - id: start_13
    intent: Start remote signing
    question: How do I start the remote signing process for a contract?
  - id: options_18
    intent: Get Allow headers for a remote signing resource
    question: Which HTTP methods are allowed on a remote signing sub-resource?
  phrasing_ops: 5
  slug: infocert-remotesign-api
- baseURL: https://eid-gateway.infocert.it
  baseurl_source: contract
  description: The revoke-controller API from InfoCert — 1 operation(s) for revoke-controller.
  name: InfoCert Revoke Controller API
  phrasing_intents:
  - id: revokeUsingPOST
    intent: Revoke an access or refresh token
    question: How do I invalidate a user's access token?
  phrasing_ops: 1
  slug: infocert-revoke-controller-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: apply a timestamp using protocol https://tools.ietf.org/html/rfc3161
  name: InfoCert Rfc3161 API
  phrasing_intents:
  - id: postTimestampV1Apply
    intent: Create a timestamp request file
    question: How do I create a timestamp request file for a hash?
  phrasing_ops: 1
  slug: infocert-rfc3161-api
- baseURL: https://mtlsapi.infocert.digital/api/v2/mailboxes
  baseurl_source: contract
  description: These endpoints provide operations to reconcile receipts with their submissions and know their status of acceptance and consignment. These endpoints require a premium subscription to be accessed. Acce
  name: InfoCert Riconciliazione API
  phrasing_intents:
  - id: searchSubmissions
    intent: Search a mailbox for email submissions
    question: How do I find the email submissions sent from a particular sender address?
  phrasing_ops: 1
  slug: infocert-riconciliazione-api
- baseURL: https://corporate-be.infocertsign.com/provisioning/inbound/api/v1
  baseurl_source: contract
  description: Role management APIs
  name: InfoCert Roles API
  phrasing_intents:
  - id: createManagerRole
    intent: Create a manager role
    question: How do I create a manager role for a customer?
  - id: updateManagerRole
    intent: Update a manager role
    question: How do I add or remove members from a manager role?
  - id: createSecretariatRole
    intent: Create a secretariat role
    question: How do I create a secretariat role with visibility rules?
  - id: updateSecretariatRole
    intent: Update a secretariat role's visibility rules
    question: How do I change who can see dossiers in a secretariat role?
  phrasing_ops: 4
  slug: infocert-roles-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Rsext API from InfoCert — 4 operation(s) for rsext.
  name: InfoCert Rsext API
  phrasing_intents:
  - id: hashSign_2
    intent: Hash sign an RSEXT record
    question: How do I hash sign an RSEXT record?
  - id: signcontracts_4
    intent: Sign contracts on an RSEXT record
    question: How do I sign contracts attached to an RSEXT record?
  - id: start_14
    intent: Start an RSEXT record
    question: How do I start an RSEXT record?
  - id: options_19
    intent: Check allowed methods on an RSEXT sub-resource
    question: Which HTTP methods are allowed on an RSEXT sub-resource?
  phrasing_ops: 4
  slug: infocert-rsext-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Scsign API from InfoCert — 3 operation(s) for scsign.
  name: InfoCert Scsign API
  phrasing_intents:
  - id: start_15
    intent: Start a signing session
    question: How do I kick off a signing session for a document?
  - id: upload_2
    intent: Upload attachments to a signing session
    question: How do I attach files to a signing session?
  - id: options_20
    intent: Check allowed methods for a signing session resource
    question: Which HTTP methods are allowed on a signing session sub-resource?
  phrasing_ops: 3
  slug: infocert-scsign-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Selfid API from InfoCert — 3 operation(s) for selfid.
  name: InfoCert Selfid API
  phrasing_intents:
  - id: getDossier_1
    intent: Get a SelfID dossier
    question: Can I fetch the dossier for a SelfID?
  - id: start_16
    intent: Start a SelfID
    question: How do I start a SelfID?
  - id: options_21
    intent: Check allowed sub-resources for a SelfID
    question: Which sub-resources does a SelfID support?
  phrasing_ops: 3
  slug: infocert-selfid-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The signature API from InfoCert — 3 operation(s) for signature.
  name: InfoCert Signature API
  phrasing_intents:
  - id: postOneshotSign
    intent: Apply a one-shot signature to a document
    question: How do I sign a document in one step with a signer ID?
  - id: postCertificatesByCertificateIdSign
    intent: Sign a document with a certificate
    question: How do I sign a document using a specific certificate?
  - id: postMultiSign
    intent: Apply multiple signatures to a document
    question: How do I apply several signatures to one document?
  phrasing_ops: 3
  slug: infocert-signature-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The signatures API from InfoCert — 2 operation(s) for signatures.
  name: InfoCert Signatures API
  phrasing_intents:
  - id: signaturesSignHash
    intent: Sign one or more hash values
    question: How do I get a remote digital signature for a hash value?
  - id: signaturesTimestamp
    intent: Generate a time-stamp token
    question: How do I timestamp a hash value?
  phrasing_ops: 2
  slug: infocert-signatures-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Single Dispatch API from InfoCert — 7 operation(s) for single dispatch.
  name: InfoCert Single Dispatch API
  phrasing_intents:
  - id: createSingleDispatch
    intent: Send a single communication dispatch
    question: How do I send one email or SMS to a recipient through gonotice?
  - id: GetSingleDispatch
    intent: Get a single dispatch
    question: What are the details of one dispatch?
  - id: deleteSingleDispatch
    intent: Delete a single dispatch
    question: Can I delete a single dispatch I no longer need?
  - id: GetSingleDispatchCommunicationToken
    intent: Get a single dispatch's communication token
    question: Where do I get the token a provider uses to send a single dispatch?
  - id: disableSingleDispatch
    intent: Check the status of a single dispatch
    question: Is a single dispatch still active or disabled?
  - id: cancelSingleDispatch
    intent: Cancel a single dispatch
    question: How do I cancel a single dispatch that hasn't gone out yet?
  - id: auditSingleDispatch
    intent: Audit a single dispatch
    question: Can I see the audit trail of a single dispatch?
  - id: reportCommunicationEvent
    intent: Report a delivery event for a single dispatch
    question: How do I tell gonotice when a single dispatch was delivered or opened?
  phrasing_ops: 8
  slug: infocert-single-dispatch-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Spidauth API from InfoCert — 2 operation(s) for spidauth.
  name: InfoCert Spidauth API
  phrasing_intents:
  - id: update_3
    intent: Update a SPID authentication resource
    question: Can I update a SPID authentication resource by its ID?
  - id: options_22
    intent: Check allowed methods for a SPID resource
    question: Which HTTP methods does SPID accept for a sub-resource?
  phrasing_ops: 2
  slug: infocert-spidauth-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: GoNotice APIs for Statistics
  name: InfoCert Statistics API
  phrasing_intents:
  - id: getCommunicationStats
    intent: Get communication statistics
    question: How many legal notices were sent in a date range?
  - id: getMailboxStatistics
    intent: Get mailbox statistics
    question: How many messages are in a mailbox?
  phrasing_ops: 2
  slug: infocert-statistics-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Status API from InfoCert — 1 operation(s) for status.
  name: InfoCert Status API
  phrasing_intents:
  - id: status
    intent: Check the system status
    question: Is the Infocert system up right now?
  phrasing_ops: 1
  slug: infocert-status-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Stp API from InfoCert — 5 operation(s) for stp.
  name: InfoCert Stp API
  phrasing_intents:
  - id: createuser
    intent: Create a user for a STP connection
    question: How do I create a user for a STP connection?
  - id: initializetoken
    intent: Initialize a token for a STP connection
    question: How do I initialize a token for a STP connection?
  - id: start_17
    intent: Start a STP connection
    question: How do I start a STP connection?
  - id: validate_2
    intent: Validate a STP connection
    question: How do I validate a STP connection?
  - id: options_23
    intent: Check STP sub-resource capabilities
    question: Which sub-resources does a given STP id support?
  phrasing_ops: 5
  slug: infocert-stp-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Test API from InfoCert — 5 operation(s) for test.
  name: InfoCert Test API
  phrasing_intents:
  - id: testerror
    intent: Trigger a test error
    question: How do I trigger a test error with a given status code?
  - id: testprivate
    intent: Get a private test resource
    question: Can I fetch a private test resource by id?
  - id: testpublic
    intent: Get a public test resource
    question: Can I fetch a public test resource?
  - id: upload_3
    intent: Upload test attachments
    question: How do I upload attachments for a test?
  - id: options_24
    intent: Check allowed methods on a test sub-resource
    question: Which HTTP methods are allowed on a test sub-resource?
  phrasing_ops: 5
  slug: infocert-test-api
- baseURL: https://eid-gateway.infocert.it
  baseurl_source: contract
  description: Token Controller
  name: InfoCert Token Controller API
  phrasing_intents:
  - id: tokenUsingPOST
    intent: Exchange an authorization code for tokens
    question: How do I get an access token after the user authorizes my app?
  phrasing_ops: 1
  slug: infocert-token-controller-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The Token Resource API from InfoCert — 2 operation(s) for token resource.
  name: InfoCert Token Resource API
  phrasing_intents:
  - id: getCertificatesCertificateToken
    intent: List certificate tokens
    question: Which certificate tokens have I issued?
  - id: postCertificatesCertificateToken
    intent: Create a certificate token
    question: How do I create a new certificate token?
  - id: getCertificatesCertificateTokenByTokenId
    intent: Download a certificate token
    question: How do I download a certificate token by its ID?
  - id: putCertificatesCertificateTokenByTokenId
    intent: Revoke a certificate token
    question: How do I revoke a certificate token?
  phrasing_ops: 4
  slug: infocert-token-resource-api
- baseURL: https://eid-gateway.infocert.it
  baseurl_source: contract
  description: User Info Controller
  name: InfoCert User Info Controller API
  phrasing_intents:
  - id: getUserInfoUsingGET
    intent: Get the user behind an access token
    question: Which user does this access token belong to?
  phrasing_ops: 1
  slug: infocert-user-info-controller-api
- baseURL: https://gosign-be.infocert.it/gosign/api/v5r1
  baseurl_source: contract
  description: GoSign OAuth2-accessed APIs for Users
  name: InfoCert Users API
  phrasing_intents:
  - id: getCurrentUserAvailableTaskActionTypes
    intent: List action types a user can take
    question: Which action types can the signed-in user perform?
  - id: createUser
    intent: Create a user in a customer account
    question: How do I add a new user to my Infocert Sign customer account?
  - id: updateUser
    intent: Update a user in a customer account
    question: How do I change a user's email or password in my customer account?
  phrasing_ops: 3
  slug: infocert-users-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Webid API from InfoCert — 8 operation(s) for webid.
  name: InfoCert Webid API
  phrasing_intents:
  - id: dequeue_1
    intent: Dequeue a WebID item
    question: How do I remove an item from a WebID queue?
  - id: getDossier_2
    intent: Get a WebID dossier
    question: What dossier is stored for a WebID?
  - id: poll
    intent: Poll a WebID queue
    question: How do I check a WebID queue for new items?
  - id: queue_1
    intent: Queue an item for a WebID
    question: How do I add an item to a WebID queue?
  - id: start_18
    intent: Start a WebID process
    question: How do I start a WebID process?
  - id: test
    intent: Test a WebID connection
    question: How do I test a WebID connection?
  - id: waitingtime
    intent: Get the WebID queue waiting time
    question: How long do items wait in a WebID queue?
  - id: options_26
    intent: Get allowed methods for a WebID resource
    question: Which HTTP methods are allowed for a WebID resource?
  phrasing_ops: 8
  slug: infocert-webid-api
- baseURL: https://top.infocert.it
  baseurl_source: contract
  description: The Webid Notification API from InfoCert — 2 operation(s) for webid notification.
  name: InfoCert Webid Notification API
  phrasing_intents:
  - id: options_25
    intent: Check allowed methods for a web ID notification
    question: Which HTTP methods does the web ID notification endpoint accept?
  - id: sendNotification
    intent: Send a notification for a web ID dossier
    question: How do I notify a web ID dossier of a change?
  phrasing_ops: 2
  slug: infocert-webid-notification-api
- baseURL: https://api.infocert.digital/edelivery/v1
  baseurl_source: declared
  description: The WebProcess API from InfoCert — 2 operation(s) for webprocess.
  name: InfoCert Web Process API
  phrasing_intents:
  - id: getActionModelUsingGET_1
    intent: Get the data model for a web task action
    question: What fields does a specific action in a web task expect?
  - id: performActionUsingPUT_1
    intent: Run a specific action on a web task
    question: How do I execute an action on a web task instance?
  - id: getWebProcessInstanceUsingGET
    intent: Get a web process instance
    question: What is the current state of a web process instance?
  - id: createWebProcessDefinitionUsingPOST
    intent: Create a web process definition
    question: How do I define a new web process with its sections and tasks?
  phrasing_ops: 4
  slug: infocert-webprocess-api
- baseURL: https://mtlsapi.infocert.digital/api/v2/mailboxes
  baseurl_source: contract
  description: The Welcome API from InfoCert — 1 operation(s) for welcome.
  name: InfoCert Welcome API
  phrasing_intents:
  - id: welcome
    intent: Get general info about the API
    question: What does the Welcome endpoint return about this API?
  phrasing_ops: 1
  slug: infocert-welcome-api
artifact_total: 168
common:
- group: other
  href: https://artifacts.apis.io/infocert/capabilities/infocert-capability-edges.yml
  title: InfoCert Business Capability Map
  type: CapabilityMap
  url: capabilities/infocert-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/infocert/agentic-access/infocert-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infocert-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/infocert/plans/infocert-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infocert-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/infocert/rules/infocert-rules.yml
  title: ''
  type: Spectral
  url: rules/infocert-rules.yml
- group: design
  href: https://artifacts.apis.io/infocert/json-ld/infocert-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infocert-context.jsonld
- group: design
  href: https://artifacts.apis.io/infocert/vocabulary/infocert-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infocert-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/infocert/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infocert/data-model/infocert-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infocert-data-model.yml
- group: design
  href: https://artifacts.apis.io/infocert/components/infocert-components.yml
  title: ''
  type: Components
  url: components/infocert-components.yml
- group: operate
  href: https://artifacts.apis.io/infocert/changelog/infocert-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infocert-changelog.yml
- group: design
  href: https://artifacts.apis.io/infocert/conventions/infocert-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infocert-conventions.yml
- group: design
  href: https://artifacts.apis.io/infocert/lifecycle/infocert-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infocert-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/infocert/errors/infocert-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infocert-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infocert/conformance/infocert-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infocert-conformance.yml
- group: other
  href: https://artifacts.apis.io/infocert/overlays/infocert-ai-face-matching-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infocert-ai-face-matching-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infocert/hosts/infocert-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infocert-hosts.yml
- group: other
  href: https://artifacts.apis.io/infocert/vendors/infocert-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infocert-vendors.yml
- group: build
  href: https://artifacts.apis.io/infocert/packages/infocert-packages.yml
  title: ''
  type: SDKs
  url: packages/infocert-packages.yml
- group: build
  href: https://artifacts.apis.io/infocert/packages/infocert-packages.yml
  title: ''
  type: Packages
  url: packages/infocert-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.infocert.digital/top-trusted-onboarding-platform/
- group: auth
  href: https://artifacts.apis.io/infocert/authentication/infocert-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infocert-authentication.yml
- group: auth
  href: https://artifacts.apis.io/infocert/scopes/infocert-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/infocert-scopes.yml
- group: auth
  href: https://artifacts.apis.io/infocert/security/infocert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infocert-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infocert.it
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.infocert.digital/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.infocert.digital/all-api-documentation/
- group: operate
  title: ''
  type: Support
  url: https://help.infocert.it
- group: company
  title: ''
  type: Blog
  url: https://infocert.digital/blog/
- group: start
  title: ''
  type: Login
  url: https://www.infocert.it/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infocert.it/informative-privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.infocert.it/trust-center
- group: company
  title: ''
  type: About
  url: https://www.infocert.it/chi-siamo
- group: operate
  title: ''
  type: Contact
  url: https://developers.infocert.digital/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tinexta-infocert
- group: other
  href: https://artifacts.apis.io/infocert/compliance/infocert-compliance.yml
  title: ''
  type: Attestations
  url: compliance/infocert-compliance.yml
created: '2026-10-18'
description: InfoCert (legal entity Tinexta Infocert S.p.A., Rome, part of the Tinexta Group) is a European Digital Trust provider and qualified trust service provider. It offers SPID digital identity, qualified digital signatures and e-sealing (GoSign, InfoCert Sign), Legalmail certified email (PEC/REM), LegalInvoice e-invoicing, LegalDoc digital preservation, timestamps, signature validation and remote identification, with APIs documented on its InfoCert Developers Portal.
finops:
- has_sources: true
  method: derived
  name: InfoCert Finops
  primary_unit: subscription
  service_category: ''
  slug: infocert-finops
  template: false
image: https://www.tinextainfocert.infocert.it/wp-content/uploads/tinexta-infocert-logos/brand/tinexta-infocert-website.svg
json_schemas:
- name: BasicAuthenticatorInfo
  property_count: 2
  slug: infocert-basic-authenticator-info
- name: Certificate
  property_count: 6
  slug: infocert-certificate
- name: CommunicationStats
  property_count: 5
  slug: infocert-communication-stats
- name: CreateProcessType
  property_count: 12
  slug: infocert-create-process-type
- name: Exploded message
  property_count: 5
  slug: infocert-exploded-message
- name: Folder
  property_count: 6
  slug: infocert-folder
- name: GetCertifiedDispatch
  property_count: 8
  slug: infocert-get-certified-dispatch
- name: input-credentials-authorize
  property_count: 7
  slug: infocert-input-credentials-authorize
- name: input-credentials-extendTransaction
  property_count: 4
  slug: infocert-input-credentials-extend-transaction
- name: input-credentials-info
  property_count: 6
  slug: infocert-input-credentials-info
- name: input-signatures-signhash
  property_count: 7
  slug: infocert-input-signatures-signhash
- name: MailboxAccessedByResult
  property_count: 4
  slug: infocert-mailbox-accessed-by-result
- name: A mailbox
  property_count: 4
  slug: infocert-mailbox
- name: Mailbox Services
  property_count: 0
  slug: infocert-mailbox-services-result
- name: A mailbox statistics
  property_count: 6
  slug: infocert-mailbox-statistics
- name: MessagePosition
  property_count: 4
  slug: infocert-message-position
- name: Message-to-send
  property_count: 9
  slug: infocert-message-to-send
- name: MultiSignRequest
  property_count: 3
  slug: infocert-multi-sign-request
- name: MultipartBody
  property_count: 4
  slug: infocert-multipart-body
- name: ns1:identity-assertion
  property_count: 0
  slug: infocert-ns1-identity-assertion
- name: OneShotSignRequest
  property_count: 8
  slug: infocert-one-shot-sign-request
- name: Operation Token
  property_count: 6
  slug: infocert-operation-token-result
- name: output-credentials-info
  property_count: 9
  slug: infocert-output-credentials-info
- name: output-info
  property_count: 8
  slug: infocert-output-info
- name: PagedFolderResult
  property_count: 5
  slug: infocert-paged-folder-result
- name: PagedMailboxResult
  property_count: 5
  slug: infocert-paged-mailbox-result
- name: PagedMessageResult
  property_count: 5
  slug: infocert-paged-message-result
- name: processType
  property_count: 13
  slug: infocert-process-type
- name: QsvsValidateDocumentResponseCustom
  property_count: 6
  slug: infocert-qsvs-validate-document-response-custom
- name: REMReadyMessageRepresentation
  property_count: 6
  slug: infocert-remready-message-representation
- name: A message which has been sent
  property_count: 3
  slug: infocert-sent-message
- name: SignatureAuthorizationRequest
  property_count: 9
  slug: infocert-signature-authorization-request
- name: SignatureRequest
  property_count: 9
  slug: infocert-signature-request
- name: SingleDispatch
  property_count: 8
  slug: infocert-single-dispatch
- name: soapenv:EnvelopeResp
  property_count: 1
  slug: infocert-soapenv-envelope-resp
- name: soapenv:Envelope
  property_count: 1
  slug: infocert-soapenv-envelope
- name: SubmissionAcknowledgement
  property_count: 4
  slug: infocert-submission-acknowledgement
- name: Submission
  property_count: 11
  slug: infocert-submission
- name: SubmissionStatus
  property_count: 5
  slug: infocert-submission-status
- name: UploadParameters
  property_count: 3
  slug: infocert-upload-parameters
- name: User Data
  property_count: 8
  slug: infocert-user-data
- name: ValidateCertificateRequestCustom
  property_count: 2
  slug: infocert-validate-certificate-request-custom
- name: ValidateCertificateResponseCustom
  property_count: 4
  slug: infocert-validate-certificate-response-custom
- name: ValidateDocumentRequestCustom
  property_count: 4
  slug: infocert-validate-document-request-custom
- name: ValidateDocumentResponseCustom
  property_count: 6
  slug: infocert-validate-document-response-custom
jsonld:
- class_count: 120
  name: Infocert Context
  property_count: 238
  slug: infocert-context
layout: provider
modified: '2026-10-18'
name: InfoCert
nav: Providers
network: true
overview: 'InfoCert publishes 42 API contracts, indexed on the [APIs.io](https://apis.io/) network as 105 APIs, including Admin API, Assertions API, Attachment Download API, and 102 more. Tagged areas include Company, Digital Trust, E-Signature, Digital Identity, and Certified Email.


  The InfoCert catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InfoCert''s developer surface includes changelog, getting-started guide, authentication, documentation, support, engineering blog, and 29 more developer resources.'
plans:
- name: InfoCert Plans Pricing
  plan_count: 3
  slug: infocert-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: InfoCert Rate Limits
  slug: infocert-rate-limits
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: InfoCert API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 3
  slug: infocert-rules
scopes:
- name: InfoCert Scopes
  scope_count: 13
  slug: infocert-scopes
  summary_line: 13 scopes · clientCredentials/authorizationCode/password
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 50.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.68
  coverage:
    artifact_dirs: 40
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 99.0
      derived: 0
      marker_coverage: 0.0
      total: 105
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/infocert/infocert-2026-11-03T133759.png
security:
- kind: authentication
  name: InfoCert Authentication
  slug: infocert-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 9 schemes
- kind: domain-security
  name: InfoCert Domain Security
  slug: infocert-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 9
skills:
- name: infocert-download-and-send-message
  slug: infocert-download-and-send-message
  url: https://artifacts.apis.io/infocert/skills/infocert-download-and-send-message.md
- name: infocert-gonotice-dispatch
  slug: infocert-gonotice-dispatch
  url: https://artifacts.apis.io/infocert/skills/infocert-gonotice-dispatch.md
- name: infocert-manage-dossier-lifecycle
  slug: infocert-manage-dossier-lifecycle
  url: https://artifacts.apis.io/infocert/skills/infocert-manage-dossier-lifecycle.md
- name: infocert-preserve-document
  slug: infocert-preserve-document
  url: https://artifacts.apis.io/infocert/skills/infocert-preserve-document.md
- name: infocert-remote-sign-hash
  slug: infocert-remote-sign-hash
  url: https://artifacts.apis.io/infocert/skills/infocert-remote-sign-hash.md
- name: infocert-send-certified-email
  slug: infocert-send-certified-email
  url: https://artifacts.apis.io/infocert/skills/infocert-send-certified-email.md
- name: infocert-send-message
  slug: infocert-send-message
  url: https://artifacts.apis.io/infocert/skills/infocert-send-message.md
- name: infocert-signing-envelope
  slug: infocert-signing-envelope
  url: https://artifacts.apis.io/infocert/skills/infocert-signing-envelope.md
- name: infocert-validate-signature
  slug: infocert-validate-signature
  url: https://artifacts.apis.io/infocert/skills/infocert-validate-signature.md
slug: infocert
tags:
- Company
- Digital Trust
- E-Signature
- Digital Identity
- Certified Email
- E-Invoicing
- Trust Services
- eIDAS
website: https://infocert.it
---
