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
  - '{''url'': ''https://yousign.com'', ''status'': 301, ''note'': ''declared website redirects to https://youtrust.com/ — a different registrable domain (yousign.com -> youtrust.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 0
  name: YouSign Agentic Access
  operation_count: 166
  slug: yousign-agentic-access
  summary_line: 166 operations · 89 acting
api_count: 1
apis:
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: An applicant associated with a Workflow Session.
  name: YouSign Applicant API
  phrasing_intents:
  - id: get-workflow_sessions-id-applicants
    intent: List applicants on a workflow session
    question: Who are the applicants on a workflow session?
  - id: post-workflow_sessions-id-applicants
    intent: Add an applicant to a workflow session
    question: How do I add a new person to a workflow session?
  - id: get-workflow_sessions-id-applicants-id
    intent: Get an applicant on a workflow session
    question: What details are stored for one applicant on a workflow session?
  - id: patch-workflow_sessions-id-applicants-id
    intent: Update an applicant on a workflow session
    question: How do I change an applicant's label or reference ID?
  phrasing_ops: 4
  slug: yousign-applicant-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Person responsible for validating a Signature Request.
  name: YouSign Approver API
  phrasing_intents:
  - id: post-signature_requests-signatureRequestId-approvers
    intent: Add an approver to a signature request
    question: How do I add an extra person to sign a document request?
  - id: delete-signature_requests-signatureRequestId-approvers-approverId
    intent: Remove an approver from a signature request
    question: How do I take an approver off a signature request?
  - id: get-signature_requests-signatureRequestId-approvers-approverId
    intent: Get an approver on a signature request
    question: What status is a specific approver in a signature request?
  - id: patch-signature_requests-signatureRequestId-approvers-approverId
    intent: Update an approver on a signature request
    question: Can I change the custom text shown to an approver?
  - id: post-signature_requests-signatureRequestId-approvers-approverId-send_reminder
    intent: Remind an approver to review
    question: How do I nudge an approver who hasn't reviewed yet?
  phrasing_ops: 5
  slug: yousign-approver-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: A feature allowing to store and retrieve documents on Arkhineo for some customers migrated from v2
  name: YouSign Archive API
  phrasing_intents:
  - id: post-archives
    intent: Archive a file for 10 years
    question: How do I archive a document so it stays in a secure digital safe for ten years?
  - id: get-archives-archivedFileId-download
    intent: Download an archived file
    question: How do I download a file I archived?
  phrasing_ops: 2
  slug: yousign-archive-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Set of documents generated once a Signature Request is completed.
  name: YouSign Audit Trail API
  phrasing_intents:
  - id: get-signature_requests-signatureRequestId-audit_trails-download
    intent: Download all audit trails of a signature request
    question: Can I download every signer's audit trail of a signature request as one PDF?
  - id: get-signature_requests-signatureRequestId-signers-signerId-audit_trails
    intent: Get a signer's audit trail as JSON
    question: What did a specific signer do on a signature request?
  - id: get-signers-signerId-audit_trails-download
    intent: Download a signer's audit trail as PDF
    question: Can I download one signer's audit trail as a PDF?
  phrasing_ops: 3
  slug: yousign-audit-trail-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: KYC Process of verifying a person’s or company’s banking information via the Sepamail DIAMOND network.
  name: YouSign Bank Account Lookup Verification API
  phrasing_intents:
  - id: get-verifications-bank_account_lookups
    intent: List bank account lookup verifications
    question: Which bank account lookups have I run to verify IBANs?
  - id: post-verifications-bank_account_lookups
    intent: Verify a bank account belongs to a person
    question: How do I check whether a bank account actually belongs to the person I have on file?
  - id: get-verifications-bank_account_lookups-id
    intent: Get a bank account lookup verification
    question: What is the result of a specific bank account lookup?
  phrasing_ops: 3
  slug: yousign-bank-account-lookup-verification-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: KYC Process of verifying the identity associated with a bank account document.
  name: YouSign Bank Account Verification API
  phrasing_intents:
  - id: get-verifications-bank_accounts
    intent: List bank account verifications
    question: Which bank account verifications have been run in my organization?
  - id: post-verifications-bank_accounts
    intent: Start a bank account verification
    question: How do I verify a customer's bank account by sending the bank details file?
  - id: get-verifications-bank_accounts-id
    intent: Get a bank account verification result
    question: What was the outcome of a specific bank account verification?
  phrasing_ops: 3
  slug: yousign-bank-account-verification-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Retrieve structured and official data about a company.
  name: YouSign Company Verification API
  phrasing_intents:
  - id: get-verifications-companies
    intent: List company verifications
    question: Which companies have been verified in my organization?
  - id: post-verifications-companies
    intent: Verify a company's registration
    question: How do I verify a company's registration number?
  - id: get-verifications-companies-id
    intent: Get a company verification result
    question: What were the results of a company verification?
  phrasing_ops: 3
  slug: yousign-company-verification-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: This resource provides tracking of the API usage.
  name: YouSign Consumption API
  phrasing_intents:
  - id: get-consumptions
    intent: Get signature consumption by source
    question: How many signatures has each source consumed?
  - id: get-consumption-addon
    intent: Get detailed addon consumption
    question: How much have I used each addon this period?
  - id: get-consumption-detail
    intent: Get detailed signature consumption by workspace
    question: How many signatures did each workspace use?
  - id: get-consumptions-export
    intent: Export signature consumption as CSV
    question: Can I download all signature consumption as a CSV?
  - id: get-consumptions-records-electronic_seals
    intent: List electronic seal consumption records
    question: How many electronic seals have I used?
  - id: get-consumptions-records-identifications
    intent: List identification consumption records
    question: How many identity verifications have I used?
  - id: get-consumptions-records-invited_signers
    intent: List invited signer consumption records
    question: How many invited signers have I used?
  phrasing_ops: 7
  slug: yousign-consumption-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: A saved profile containing some information (name, language, email address, etc.) that can be re-used to create a Signer, Approver, or Follower.
  name: YouSign Contact API
  phrasing_intents:
  - id: get-contacts
    intent: List contacts
    question: Who are the people in my organization's contact list?
  - id: post-contact
    intent: Create a contact
    question: How do I add a new person to my contact list?
  - id: delete-contacts-contactId
    intent: Delete a contact
    question: How do I remove someone from my contact list?
  - id: get-contacts-contactId
    intent: Get a contact
    question: What details are stored for one contact?
  - id: patch-contacts-contactId
    intent: Update a contact
    question: Can I change an existing contact's email or phone number?
  phrasing_ops: 5
  slug: yousign-contact-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Allows to customize the look and feel of the signature experience.
  name: YouSign Custom Experience API
  phrasing_intents:
  - id: get-custom_experiences
    intent: List custom signing experiences
    question: Which branded signing experiences have I created for my organization?
  - id: post-custom-experience
    intent: Create a custom signing experience
    question: How do I brand the signing page with my own colors and logo?
  - id: delete-custom_experience
    intent: Delete a custom signing experience
    question: How do I remove a custom experience I no longer use?
  - id: get-custom_experiences-customExperienceId
    intent: Get a custom signing experience
    question: What colors and settings does one of my custom experiences use?
  - id: patch-custom_experiences-customExperienceId
    intent: Update a custom signing experience
    question: Can I change the colors of an existing custom experience?
  - id: delete-custom_experience-logo
    intent: Remove a custom experience's logo
    question: How do I remove the logo from a custom signing experience?
  - id: patch-custom-experience-logo
    intent: Upload a logo to a custom experience
    question: How do I upload my company logo to a custom signing experience?
  phrasing_ops: 7
  slug: yousign-custom-experience-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: A configurable field (list or text) allowing to tag Signature Requests with structured values.
  name: YouSign Custom Property API
  phrasing_intents:
  - id: get-custom_properties
    intent: List custom properties
    question: Which custom properties has my organization defined?
  - id: post-custom_properties
    intent: Create a custom property
    question: How do I add a custom text field to my forms?
  - id: delete-custom_properties-id
    intent: Delete a custom property
    question: How do I remove a custom property I no longer use?
  - id: get-custom_properties-id
    intent: Get a custom property
    question: What type and options does a given custom property have?
  - id: patch-custom_properties-id
    intent: Update a custom property
    question: How do I rename a custom property?
  phrasing_ops: 5
  slug: yousign-custom-property-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Operations that are no longer recommended for use.
  name: YouSign Deprecated API
  phrasing_intents:
  - id: post-documents
    intent: Upload a document to a signature workflow
    question: How do I upload a PDF to a signature workflow?
  phrasing_ops: 1
  slug: yousign-deprecated-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Analyze a document and extract structured data.
  name: YouSign Document Analysis API
  phrasing_intents:
  - id: get-document_analyses
    intent: List document analyses
    question: Which documents have been analyzed in my organization?
  - id: post-document_analyses
    intent: Analyze a document for data extraction
    question: How do I extract data from a driver's license or bank statement?
  - id: get-document_analyses-id
    intent: Get a document analysis result
    question: What data was extracted from a specific document analysis?
  phrasing_ops: 3
  slug: yousign-document-analysis-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Document that is attached to the Signature Request.
  name: YouSign Document API
  phrasing_intents:
  - id: get-signature_requests-signatureRequestId-documents
    intent: List documents in a signature request
    question: Which documents are attached to a signature request?
  - id: post-signature_requests-signatureRequestId-documents
    intent: Add a document to a signature request
    question: How do I upload a PDF or Word file to a signature request?
  - id: get-signature_requests-signatureRequestId-documents-download
    intent: Download all documents of a signature request
    question: How do I download the signed PDF of a completed signature request?
  - id: delete-signature_requests-signatureRequestId-documents-documentId
    intent: Remove a document from a signature request
    question: How do I remove a document from a signature request?
  - id: get-signature_requests-signatureRequestId-documents-documentId
    intent: Get one document in a signature request
    question: What are the details of a single document in a signature request?
  - id: patch-signature_requests-signatureRequestId-documents-documentId
    intent: Rename or reposition a document
    question: Can I change the name of a document in a signature request?
  - id: get-signature_requests-signatureRequestId-documents-documents-id-download
    intent: Download one document of a signature request
    question: How do I download a single document from a signature request?
  - id: post-signature_requests-signatureRequestId-documents-documentId-replace
    intent: Replace a document's file
    question: How do I swap the file of a document in a signature request?
  phrasing_ops: 8
  slug: yousign-document-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: This resource is the digital version of the company stamp.
  name: YouSign Electronic Seal API
  phrasing_intents:
  - id: list-electronic_seal-images
    intent: List electronic seal images
    question: Which seal images can I use for electronic seals?
  - id: post-electronic-seals
    intent: Create an electronic seal
    question: How do I add an electronic seal to a document?
  - id: get-electronic-seal
    intent: Get an electronic seal
    question: What are the details of one electronic seal?
  phrasing_ops: 3
  slug: yousign-electronic-seal-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Set of documents generated once a Electronic Seal is completed.
  name: YouSign Electronic Seal Audit Trail API
  phrasing_intents:
  - id: get-electronic_seal-audit_trail
    intent: Get an electronic seal's audit trail
    question: What happened during the signing of an electronic seal?
  - id: download-electronic_seal-audit_trail
    intent: Download an electronic seal's audit trail
    question: Can I download the audit trail of an electronic seal?
  phrasing_ops: 2
  slug: yousign-electronic-seal-audit-trail-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Document that is attached to the Electronic Seal.
  name: YouSign Electronic Seal Document API
  phrasing_intents:
  - id: upload-electronic_seal-document
    intent: Create an electronic seal document
    question: How do I attach an electronic seal to a document?
  - id: delete-electronic_seal_documents-id
    intent: Delete an electronic seal document
    question: Can I delete an eSeal document?
  - id: download-electronic-seal-document
    intent: Download an electronic seal document
    question: How do I download a sealed document?
  phrasing_ops: 3
  slug: yousign-electronic-seal-document-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Set of Image which can be used in Electronic Seal.
  name: YouSign Electronic Seal Image API
  phrasing_intents:
  - id: upload-electronic_seal-image
    intent: Upload an image for an electronic seal
    question: How do I upload a logo image so it can be used on electronic seals?
  - id: post-electronic_seal_images-preview
    intent: Preview how an electronic seal image will render
    question: Can I see how a seal image will look on a document before creating a seal?
  - id: delete-electronic-seal-image
    intent: Delete an electronic seal image
    question: How do I remove an electronic seal image I no longer use?
  - id: download-electronic-seal-image
    intent: Download an electronic seal image
    question: Can I download an electronic seal image to keep a copy?
  phrasing_ops: 4
  slug: yousign-electronic-seal-image-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Dynamic content that will appear on a Document.
  name: YouSign Field API
  phrasing_intents:
  - id: get-signature_requests-signatureRequestId-documents-documentId-fields
    intent: List fields on a document
    question: What signature fields are on a document in a signature request?
  - id: post-signature_requests-signatureRequestId-documents-documentId-fields
    intent: Add a field to a document
    question: How do I add a signature field to a document in a signature request?
  - id: delete-signature_requests-signatureRequestId-documents-documentId-fields-fieldId
    intent: Delete a field from a document
    question: How do I remove a field from a document?
  - id: update-signature_requests-signatureRequestId-documents-documentId-fields-fieldId
    intent: Update a field on a document
    question: How do I move or resize an existing field on a document?
  - id: signature_requests-id-documents-id-fields-id-answer
    intent: Answer a field on a document
    question: How do I fill a text field on a document from my own signing interface?
  phrasing_ops: 5
  slug: yousign-field-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Person who is kept informed about the progress of the signing process without being an Approver or a Signer.
  name: YouSign Follower API
  phrasing_intents:
  - id: get-signature_requests-signatureRequestId-followers
    intent: List followers on a signature request
    question: Who is following a signature request?
  - id: post-signature_requests-signatureRequestId-followers
    intent: Add followers to a signature request
    question: How do I add someone as a follower on a signature request?
  phrasing_ops: 2
  slug: yousign-follower-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: KYC Process of verifying the identity associated with an identity document.
  name: YouSign Identity Document Verification API
  phrasing_intents:
  - id: get-verifications-identity_documents
    intent: List identity document verifications
    question: Which identity document verifications have been run in my organization?
  - id: post-verifications-identity_documents
    intent: Verify an identity document
    question: How do I verify a person's passport or ID card?
  - id: get-verifications-identity_documents-id
    intent: Get an identity document verification result
    question: What were the results of an identity document verification?
  phrasing_ops: 3
  slug: yousign-identity-document-verification-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: KYC Process of verifying the identity associated with a document.
  name: YouSign Identity Video Verification API
  phrasing_intents:
  - id: get-verifications-identity_videos
    intent: List identity video verifications
    question: Which identity video verifications have I run?
  - id: post-verifications-identity_videos
    intent: Start an identity video verification
    question: How do I verify a person's identity by video?
  - id: get-verifications-identity_videos-id
    intent: Get an identity video verification
    question: What were the results of a specific video verification?
  phrasing_ops: 3
  slug: yousign-identity-video-verification-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Categorization tag that can be added to a Signature Request.
  name: YouSign Label API
  phrasing_intents:
  - id: get-labels
    intent: List labels in the organization
    question: What labels have been created in my organization?
  - id: post-labels
    intent: Create a label
    question: How do I create a new label for organizing documents?
  - id: delete-labels-id
    intent: Delete a label
    question: How do I delete a label that is no longer used?
  - id: get-labels-id
    intent: Get a label
    question: What is the name of a specific label?
  - id: patch-label-id
    intent: Rename a label
    question: Can I rename an existing label?
  - id: get-signature_requests-id-labels
    intent: List labels on a signature request
    question: Which labels are attached to a signature request?
  - id: delete-signature_requests-id-labels-id
    intent: Remove a label from a signature request
    question: Can I take a label off a signature request?
  - id: put-signature_requests-id-labels-id
    intent: Tag a signature request with a label
    question: How do I tag a signature request with a label?
  phrasing_ops: 8
  slug: yousign-label-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Extra information attached to a Signature Request.
  name: YouSign Metadata API
  phrasing_intents:
  - id: delete-signature_requests-signatureRequestId-metadata
    intent: Delete a signature request's metadata
    question: How do I remove the metadata from a signature request?
  - id: get-signature_requests-signatureRequestId-metadata
    intent: Get a signature request's metadata
    question: What metadata is attached to a signature request?
  - id: post-signature_requests-signatureRequestId-metadata
    intent: Attach metadata to a signature request
    question: How do I add custom metadata to a signature request?
  - id: put-signature_requests-signatureRequestId-metadata
    intent: Update a signature request's metadata
    question: How do I change the metadata on a signature request?
  phrasing_ops: 4
  slug: yousign-metadata-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: KYC Process of verifying a proof of address document.
  name: YouSign Proof of Address Verification API
  phrasing_intents:
  - id: get-verifications-proofs_of_address
    intent: List proof of address verifications
    question: Which proof of address verifications has my organization completed?
  - id: post-verifications-proofs_of_address
    intent: Start a proof of address verification
    question: How do I ask a customer to prove their address with a utility bill?
  - id: get-verifications-proofs_of_address-id
    intent: Get a proof of address verification
    question: What were the results of a proof of address verification?
  phrasing_ops: 3
  slug: yousign-proof-of-address-verification-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Process of inviting Signers to sign a Document.
  name: YouSign Signature Request API
  phrasing_intents:
  - id: get-signature_requests
    intent: List signature requests
    question: Which signature requests have been sent out in my workspace?
  - id: post-signature_requests
    intent: Start a new signature request
    question: How do I send a new document out for signature?
  - id: delete-signature_requests-signatureRequestId
    intent: Delete a signature request
    question: Can I delete a signature request that's still in approval?
  - id: get-signature_requests-signatureRequestId
    intent: Get a signature request
    question: What's the status of a specific signature request?
  - id: patch-signature_requests-signatureRequestId
    intent: Update a signature request
    question: Can I change the expiration date of a signature request?
  - id: post-signature_requests-signatureRequestId-activate
    intent: Activate a signature request
    question: How do I send out a signature request that's still a draft?
  - id: post-signature_requests-signatureRequestId-cancel
    intent: Cancel a signature request
    question: Can I cancel a signature request that's still in approval?
  - id: post-signature_requests-signatureRequestId-reactivate
    intent: Reactivate an expired signature request
    question: Can I bring back a signature request that expired?
  phrasing_ops: 8
  slug: yousign-signature-request-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Person who will sign a Signature Request.
  name: YouSign Signer API
  phrasing_intents:
  - id: get-signature_requests-signatureRequestId-signers
    intent: List signers on a signature request
    question: Who are the signers on a signature request?
  - id: post-signature_requests-signatureRequestId-signers
    intent: Add a signer to a signature request
    question: How do I add another person to sign a document?
  - id: delete-signature_requests-signatureRequestId-signers-signerId
    intent: Remove a signer from a signature request
    question: How do I take a signer off a document they haven't signed yet?
  - id: get-signers-signersId
    intent: Get one signer on a signature request
    question: What are the details of a specific signer on a signature request?
  - id: patch-signature_requests-signatureRequestId-signers-signerId
    intent: Update a signer on a signature request
    question: How do I change the email or signature level of a signer?
  - id: post-signature_requests-id-signers-id-identity_verification
    intent: Pre-verify a signer's ID document
    question: How do I check a signer's ID document before they sign with an advanced electronic signature?
  - id: post-signature_requests-signatureRequestId-signers-signerId-send_otp
    intent: Send an OTP to a signer
    question: How do I send a one-time password to a signer who is signing outside the Yousign flow?
  - id: post-signature_requests-signatureRequestId-signers-signerId-send_reminder
    intent: Remind a signer to sign
    question: How do I nudge a signer who hasn't acted on a signature request?
  phrasing_ops: 11
  slug: yousign-signer-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Process of asking signers to consent to specific needs during the signature process.
  name: YouSign Signer Consent Request API
  phrasing_intents:
  - id: get-signature_requests-signatureRequestId-signer_consent_requests
    intent: List consent requests on a signature request
    question: Which signers have been asked to consent on a signature request?
  - id: post-signature_requests-signatureRequestId-consent_requests
    intent: Add a consent request to a signature request
    question: How do I ask a signer to consent before signing a document?
  - id: delete-signature_requests-signatureRequestId-consent_requests-consentRequestId
    intent: Delete a signer consent request
    question: How do I remove a signer's consent request from a draft signature request?
  - id: patch-signature_requests-signatureRequestId-consent_requests-consentRequestId
    intent: Update a consent request on a signature request
    question: Can I change the settings of an existing consent request?
  - id: delete-signature_requests-signatureRequestId-consent_requests-consentRequestId-signers-signerId
    intent: Remove a signer from a consent request
    question: Can I take a signer off a consent request?
  - id: put-signature_requests-signatureRequestId-consent_requests-consentRequestId-signers-signerId
    intent: Add a signer to a consent request
    question: How do I add another signer to an existing consent request?
  phrasing_ops: 6
  slug: yousign-signer-consent-request-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Process of asking signers to upload specific documents during the signature process.
  name: YouSign Signer Document Request API
  phrasing_intents:
  - id: get-signature_requests-signatureRequestId-signer_document_requests
    intent: List the documents requested of each signer
    question: Which documents are each signer being asked to sign?
  - id: post-signature_requests-signatureRequestId-document_requests
    intent: Request a document from specific signers
    question: How do I ask a particular signer to sign a document?
  - id: delete-signature_requests-signatureRequestId-document_requests-documentRequestId
    intent: Remove a signer document request
    question: Can I remove one signed document request from a signature request?
  - id: patch-signature_requests-id-document_requests-id
    intent: Update a signer document request
    question: Can I rename a document request or make it optional?
  - id: delete-signature_requests-signatureRequestId-document_requests-documentRequestId-signers-signerId
    intent: Remove a signer from a signer document request
    question: Can I take a signer off a document request before the signature request is sent?
  - id: put-signature_requests-signatureRequestId-document_requests-documentRequestId-signers-signerId
    intent: Add a signer to a signer document request
    question: Can I add a signer to a document request in a signature request?
  - id: delete-signature_requests-signatureRequestId-signers-signerId-documents
    intent: Delete a signer's uploaded documents
    question: Can I delete the documents a signer uploaded?
  - id: get-signature_requests-signatureRequestId-signers-signerId-documents
    intent: List documents a signer uploaded
    question: Which documents has a signer uploaded for a signature request?
  phrasing_ops: 9
  slug: yousign-signer-document-request-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Pre-configuration of all elements of a Signature Request, such as Documents, Signers, Approvers, Fields, and settings.
  name: YouSign Template API
  phrasing_intents:
  - id: get-templates
    intent: List my organization's templates
    question: Which templates have I created in Yousign?
  phrasing_ops: 1
  slug: yousign-template-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: A person who can access the Yousign web app of your organization.
  name: YouSign User API
  phrasing_intents:
  - id: get-users
    intent: List users in the organization
    question: Who are the users in my Yousign organization?
  - id: post-users
    intent: Invite a new user to the organization
    question: How do I invite a new person to my organization?
  - id: delete-users-userId
    intent: Delete an invited user
    question: Can I delete a user who hasn't accepted their invitation yet?
  - id: get-users-userId
    intent: Get a user
    question: What role and status does a particular user have?
  - id: patch-users-userId
    intent: Change a user's role or status
    question: How do I make an existing user an admin?
  - id: delete-workspace-workspaceId-users-userId
    intent: Remove a user from a workspace
    question: How do I revoke a user's access to a workspace?
  - id: put-workspaces-workspaceId-Users
    intent: Add a user to a workspace
    question: How do I give a user access to a workspace?
  phrasing_ops: 7
  slug: yousign-user-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: The Invitation of a new User to join the Yousign organization.
  name: YouSign User Invitation API
  phrasing_intents:
  - id: get-invitations
    intent: List user invitations
    question: Who has been invited to sign documents in my organization?
  - id: get-users-invitation-invitationId
    intent: Get one user invitation
    question: What are the details of a specific user invitation?
  - id: get-users-userId-invitation
    intent: Get a user's invitation
    question: Is the user still waiting on an invitation to sign?
  phrasing_ops: 3
  slug: yousign-user-invitation-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Set of documents generated once a Verification is completed.
  name: YouSign Verification Audit Trail API
  phrasing_intents:
  - id: get-verifications-type-id-audit_trail
    intent: Download a verification's audit trail
    question: Can I get the audit trail of a verification that failed?
  phrasing_ops: 1
  slug: yousign-verification-audit-trail-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Check if individuals appear on international sanctions lists or as politically exposed persons (PEPs).
  name: YouSign Watchlist Verification API
  phrasing_intents:
  - id: get-verifications-watchlists
    intent: List watchlist verification attempts
    question: Which sanctions and PEP checks has my organization run?
  - id: post-verifications-watchlists
    intent: Check a person against sanctions and PEP lists
    question: How do I check if someone is on a sanctions list or a PEP?
  - id: get-verifications-watchlists-id
    intent: Get a watchlist verification
    question: What was the result of a specific watchlist verification?
  phrasing_ops: 3
  slug: yousign-watchlist-verification-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Webhook subscription; enables real-time notifications about events that happen in your Yousign organization.
  name: YouSign Webhook API
  phrasing_intents:
  - id: get-webhooks
    intent: List webhook subscriptions
    question: Which webhooks are subscribed to in my organization?
  - id: post-webhooks-subscriptions
    intent: Subscribe a webhook to events
    question: How do I get notified by webhook when a document is signed?
  - id: delete-webhooks-webhookId
    intent: Delete a webhook subscription
    question: How do I stop a webhook from receiving events?
  - id: get-webhooks-webhookId
    intent: Get a webhook subscription
    question: What URL and events does a specific webhook subscribe to?
  - id: patch-webhooks-webhookId
    intent: Update a webhook subscription
    question: How do I change the endpoint of an existing webhook?
  phrasing_ops: 5
  slug: yousign-webhook-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Instance of a workflow created each time a customer goes through it.
  name: YouSign Workflow Session API
  phrasing_intents:
  - id: get-workflow_sessions
    intent: List workflow sessions
    question: Which workflow sessions exist in my organization?
  - id: post-workflow_sessions
    intent: Create a workflow session from a template
    question: How do I start a new workflow session from a template?
  - id: get-workflow_sessions-id
    intent: Get a workflow session
    question: What are the details of one workflow session?
  - id: get-workflow_sessions-id-links
    intent: Generate applicant portal links
    question: How do I get a signing link for each applicant in a workflow session?
  - id: post-workflow_sessions-id-resolve_action
    intent: Resolve an action in a workflow session
    question: How do I mark an action in a workflow session as resolved?
  phrasing_ops: 5
  slug: yousign-workflow-session-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: Structure of a workflow defined by the type of Actions a customer must complete.
  name: YouSign Workflow Template API
  phrasing_intents:
  - id: get-workflow_templates
    intent: List workflow templates
    question: Which workflow templates exist in my organization?
  phrasing_ops: 1
  slug: yousign-workflow-template-api
- baseURL: https://api.yousign.com/v3
  baseurl_source: declared
  description: A way to partition your Yousign organization into separate entities.
  name: YouSign Workspace API
  phrasing_intents:
  - id: get-workspaces
    intent: List workspaces in the organization
    question: Which workspaces exist in my organization?
  - id: post-workspace
    intent: Create a workspace
    question: How do I create a new workspace for a customer?
  - id: get-workspaces-default
    intent: Get the default workspace
    question: Which workspace is my organization's default?
  - id: markWorkspaceAsDefault
    intent: Make a workspace the default
    question: How do I make a particular workspace the default?
  - id: deleteWorkspace
    intent: Delete a workspace and move its contents
    question: How do I delete a workspace and move its documents to another?
  - id: get-workspaces-workspaceId
    intent: Get a workspace
    question: What are the details of one workspace?
  - id: patch-workspaces-workspaceId
    intent: Rename a workspace
    question: Can I rename an existing workspace?
  phrasing_ops: 7
  slug: yousign-workspace-api
artifact_total: 86
collections:
- collection_type: open
  name: Public Api v3 Applicant API
  slug: open-yousign-applicant-api
- collection_type: open
  name: Public Api v3 Applicant Approver API
  slug: open-yousign-approver-api
- collection_type: open
  name: Public Api v3 Applicant Archive API
  slug: open-yousign-archive-api
- collection_type: open
  name: Public Api v3 Applicant Audit Trail API
  slug: open-yousign-audit-trail-api
- collection_type: open
  name: Public Api v3 Applicant Bank Account Lookup Verification API
  slug: open-yousign-bank-account-lookup-verification-api
- collection_type: open
  name: Public Api v3 Applicant Bank Account Verification API
  slug: open-yousign-bank-account-verification-api
- collection_type: open
  name: Public Api v3 Applicant Company Verification API
  slug: open-yousign-company-verification-api
- collection_type: open
  name: Public Api v3 Applicant Consumption API
  slug: open-yousign-consumption-api
- collection_type: open
  name: Public Api v3 Applicant Contact API
  slug: open-yousign-contact-api
- collection_type: open
  name: Public Api v3 Applicant Custom Experience API
  slug: open-yousign-custom-experience-api
- collection_type: open
  name: Public Api v3 Applicant Custom Property API
  slug: open-yousign-custom-property-api
- collection_type: open
  name: Public Api v3 Applicant Deprecated API
  slug: open-yousign-deprecated-api
- collection_type: open
  name: Public Api v3 Applicant Document Analysis API
  slug: open-yousign-document-analysis-api
- collection_type: open
  name: Public Api v3 Applicant Document API
  slug: open-yousign-document-api
- collection_type: open
  name: Public Api v3 Applicant Electronic Seal API
  slug: open-yousign-electronic-seal-api
- collection_type: open
  name: Public Api v3 Applicant Electronic Seal Audit Trail API
  slug: open-yousign-electronic-seal-audit-trail-api
- collection_type: open
  name: Public Api v3 Applicant Electronic Seal Document API
  slug: open-yousign-electronic-seal-document-api
- collection_type: open
  name: Public Api v3 Applicant Electronic Seal Image API
  slug: open-yousign-electronic-seal-image-api
- collection_type: open
  name: Public Api v3 Applicant Field API
  slug: open-yousign-field-api
- collection_type: open
  name: Public Api v3 Applicant Follower API
  slug: open-yousign-follower-api
- collection_type: open
  name: Public Api v3 Applicant Identity Document Verification API
  slug: open-yousign-identity-document-verification-api
- collection_type: open
  name: Public Api v3 Applicant Identity Video Verification API
  slug: open-yousign-identity-video-verification-api
- collection_type: open
  name: Public Api v3 Applicant Label API
  slug: open-yousign-label-api
- collection_type: open
  name: Public Api v3 Applicant Metadata API
  slug: open-yousign-metadata-api
- collection_type: open
  name: Public Api v3 Applicant Proof of Address Verification API
  slug: open-yousign-proof-of-address-verification-api
- collection_type: open
  name: Public Api v3 Applicant Signature Request API
  slug: open-yousign-signature-request-api
- collection_type: open
  name: Public Api v3 Applicant Signer API
  slug: open-yousign-signer-api
- collection_type: open
  name: Public Api v3 Applicant Signer Consent Request API
  slug: open-yousign-signer-consent-request-api
- collection_type: open
  name: Public Api v3 Applicant Signer Document Request API
  slug: open-yousign-signer-document-request-api
- collection_type: open
  name: Public Api v3 Applicant Template API
  slug: open-yousign-template-api
- collection_type: open
  name: Public Api v3 Applicant User API
  slug: open-yousign-user-api
- collection_type: open
  name: Public Api v3 Applicant User Invitation API
  slug: open-yousign-user-invitation-api
- collection_type: open
  name: Public Api v3 Applicant Verification Audit Trail API
  slug: open-yousign-verification-audit-trail-api
- collection_type: open
  name: Public Api v3 Applicant Watchlist Verification API
  slug: open-yousign-watchlist-verification-api
- collection_type: open
  name: Public Api v3 Applicant Webhook API
  slug: open-yousign-webhook-api
- collection_type: open
  name: Public Api v3 Applicant Workflow Session API
  slug: open-yousign-workflow-session-api
- collection_type: open
  name: Public Api v3 Applicant Workflow Template API
  slug: open-yousign-workflow-template-api
- collection_type: open
  name: Public Api v3 Applicant Workspace API
  slug: open-yousign-workspace-api
common:
- group: other
  href: https://artifacts.apis.io/yousign/capabilities/yousign-capability-edges.yml
  title: YouSign Business Capability Map
  type: CapabilityMap
  url: capabilities/yousign-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yousign/agentic-access/yousign-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yousign-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yousign/security/yousign-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yousign-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yousign/security/yousign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yousign-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yousign/authentication/yousign-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yousign-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://yousign.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.yousign.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Yousign
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yousign
- group: company
  title: ''
  type: Blog
  url: https://yousign.com/blog
- group: company
  title: ''
  type: EngineeringBlog
  url: https://blog.yousign.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://yousign.com/pricing-api
- group: operate
  title: ''
  type: StatusPage
  url: https://yousign.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/Yousignfr
- group: other
  title: ''
  type: Developers
  url: https://yousign.com/developers
- group: commercial
  href: https://artifacts.apis.io/yousign/plans/yousign-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yousign-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yousign/rate-limits/yousign-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yousign-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yousign/finops/yousign-finops.yml
  title: ''
  type: FinOps
  url: finops/yousign-finops.yml
created: '2026-06-13'
description: European e-signature platform compliant with eIDAS with a REST API for creating signature requests, managing signers, sending documents, and tracking signing workflows across simple, advanced, and qualified signature levels.
finops:
- has_sources: true
  method: derived
  name: YouSign Finops
  primary_unit: month, excl. vat
  service_category: ''
  slug: yousign-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yousign.png
jsonld:
- class_count: 29
  name: Yousign Context
  property_count: 24
  slug: yousign-context
layout: provider
modified: '2026-06-13'
name: YouSign
nav: Providers
network: true
overview: 'YouSign publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Applicant API, Approver API, Archive API, and 35 more. Tagged areas include E-Signature, eIDAS, Digital Signature, Europe, and REST API.


  The YouSign catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  YouSign''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: YouSign Plans Pricing
  plan_count: 4
  slug: yousign-plans-pricing
- name: YouSign Price Estimates
  plan_count: 0
  slug: yousign-price-estimates
random_paper: 22
rate_limits:
- limit_count: 5
  name: YouSign Rate Limits
  slug: yousign-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: YouSign — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: yousign-jsonschema-spectral-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 88.2
    catalog_earned_first_party: 24.0
    catalog_gap: 26.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 23.5
    contract_quality: 78.1
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 38
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yousign/yousign-2026-06-20T201749.png
security:
- kind: authentication
  name: YouSign Authentication
  slug: yousign-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: YouSign Domain Security
  slug: yousign-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: YouSign Vulnerability Disclosure
  slug: yousign-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yousign
tags:
- E-Signature
- eIDAS
- Digital Signature
- Europe
- REST API
- Signature Workflows
website: https://yousign.com
---
