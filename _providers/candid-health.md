---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 141
  human_in_the_loop: 0
  name: Candid Health Agentic Access
  operation_count: 251
  slug: candid-health-agentic-access
  summary_line: 251 operations · 141 acting
api_count: 1
apis:
- description: Manage patient invoicing, payments, refunds, and accounts receivable. Automates patient billing workflows and tracks outstanding balances.
  name: Candid Health Patient Collections API
  slug: candid-health-patient-collections-api
- description: Create and manage charge capture claims and bundles for batch claim processing. Enables claim creation from clinical encounters.
  name: Candid Health Charge Capture API
  slug: candid-health-charge-capture-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: Download CSV exports of claim status changes, financial data, and reporting information for revenue cycle analytics and reconciliation.
  name: Candid Health Exports API
  phrasing_intents:
  - id: get_exports
    intent: Export claim submission reports
    question: Can I still pull claim submission CSVs through the API?
  phrasing_ops: 1
  slug: candid-health-exports-api
- baseURL: https://pre-api.joincandidhealth.com
  baseurl_source: declared
  description: Core patient management and search capabilities including coverages, appointments, images, notes, lists, and tagging for pre-encounter workflows.
  name: Candid Health Patients API
  phrasing_intents:
  - id: create
    intent: Create a patient record
    question: How do I add a new patient with a birth date and address?
  - id: search
    intent: Search patients by MRN or name
    question: How do I find a patient by medical record number?
  - id: create_with_mrn
    intent: Create a patient with a pre-existing MRN
    question: Can I add a patient to my practice using an MRN from their old system?
  - id: get_multi
    intent: Look up patients by MRN
    question: Can I fetch several patients by their medical record numbers at once?
  - id: search_providers
    intent: Find referring providers
    question: How do I find a referring physician by name or NPI?
  - id: get
    intent: Get a patient record
    question: How do I retrieve one patient's full record?
  - id: get_by_mrn
    intent: Get a patient by MRN
    question: How do I find a patient when I only have their medical record number?
  - id: get_history
    intent: Get a patient's full version history
    question: How do I see every version of a patient record?
  phrasing_ops: 14
  slug: candid-health-patients-api
- description: Manage provider and facility credentialing spans, organization providers, service facilities, contracts, payers, and fee schedules.
  name: Candid Health Credentialing API
  slug: candid-health-credentialing-api
- description: OAuth 2.0 client credentials token generation for authenticating API access to all Candid Health REST endpoints.
  name: Candid Health Auth API
  slug: candid-health-auth-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The default API from Candid Health — 1 operation(s) for default.
  name: Candid Health Default API
  phrasing_intents:
  - id: get_token
    intent: Get a bearer token for API calls
    question: How do I get a bearer token to call the Candid Health API?
  phrasing_ops: 1
  slug: candid-health-default-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The diagnoses API from Candid Health — 2 operation(s) for diagnoses.
  name: Candid Health Diagnoses API
  phrasing_intents:
  - id: create
    intent: Add a diagnosis to an encounter
    question: How do I record a diagnosis for a patient encounter?
  - id: update
    intent: Update a diagnosis
    question: How do I correct a diagnosis code on an encounter?
  - id: delete
    intent: Delete a diagnosis
    question: How do I remove a diagnosis from an encounter?
  phrasing_ops: 3
  slug: candid-health-diagnoses-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Appointments API from Candid Health — 7 operation(s) for appointments.
  name: Candid Health Appointments API
  phrasing_intents:
  - id: create
    intent: Schedule a patient appointment
    question: How do I book a patient's appointment with a doctor?
  - id: get_visits
    intent: List appointments within a date range
    question: How do I list appointments that happened last month?
  - id: get_counts
    intent: Count appointments matching filters
    question: How many appointments fall within a given date range?
  - id: get
    intent: Get one appointment
    question: What are the details of a single appointment?
  - id: get_history
    intent: Get an appointment's full history
    question: How do I see every change made to an appointment over time?
  - id: update
    intent: Update an appointment
    question: How do I change an appointment's date or doctor?
  - id: deactivate
    intent: Deactivate an appointment
    question: How do I cancel an appointment so it's no longer available?
  - id: scan
    intent: Scan for appointment updates
    question: How do I find appointments that changed since a given time?
  phrasing_ops: 8
  slug: candid-health-appointments-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Billing Notes API from Candid Health — 2 operation(s) for billing notes.
  name: Candid Health Billing Notes API
  phrasing_intents:
  - id: create
    intent: Add a note to a billing encounter
    question: How do I add a note to an encounter's billing record?
  - id: delete
    intent: Delete a billing note
    question: How do I remove a note from a billing encounter?
  - id: update
    intent: Edit a billing note
    question: Can I change the text of a billing note?
  phrasing_ops: 3
  slug: candid-health-billing-notes-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Charge Capture Claim Creation API from Candid Health — 4 operation(s) for charge capture claim creation.
  name: Candid Health Charge Capture Claim Creation API
  phrasing_intents:
  - id: get
    intent: Get a charge capture claim creation
    question: How do I look up one charge capture claim creation by ID?
  - id: getSummary
    intent: Summarize charge capture claim creations
    question: How many charge capture claim creations have been processed overall?
  - id: resolveChargeCreationError
    intent: Mark a claim creation error as resolved
    question: How do I clear a claim creation error so processing can continue?
  - id: getAll
    intent: List charge capture claim creations
    question: Which charge capture claim creations failed to create a claim?
  phrasing_ops: 4
  slug: candid-health-charge-capture-claim-creation-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Charge Captures API from Candid Health — 5 operation(s) for charge captures.
  name: Candid Health Charge Captures API
  phrasing_intents:
  - id: create
    intent: Create a charge capture
    question: How do I create a charge capture for a patient encounter?
  - id: getAll
    intent: List charge captures
    question: Which charge captures were created for a patient on a given date of service?
  - id: create-from-pre-encounter-patient
    intent: Create a charge capture from a pre-encounter appointment
    question: How do I create a charge capture from a pre-encounter patient and appointment?
  - id: updatePostBilledChanges
    intent: Resolve post-bill charge capture changes
    question: How do I mark post-bill charge capture changes as resolved?
  - id: update
    intent: Update a charge capture
    question: Can I change the status of an existing charge capture?
  - id: get
    intent: Get a charge capture
    question: What is the status of a specific charge capture?
  - id: findByMetadata
    intent: Find charge captures by metadata
    question: Can I find charge captures that match a metadata schema instance?
  phrasing_ops: 7
  slug: candid-health-charge-captures-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Contracts API from Candid Health — 8 operation(s) for contracts.
  name: Candid Health Contracts API
  phrasing_intents:
  - id: get
    intent: Get a contract (V2)
    question: How do I look up a contract by ID using the V2 contracts API?
  - id: delete
    intent: Delete a contract (V2)
    question: How do I delete a contract with the V2 contracts API?
  - id: update
    intent: Update a contract (V2)
    question: How do I change the effective date of a contract with the V2 contracts API?
  - id: get_multi
    intent: List contracts (V2)
    question: Which contracts are active in my organization according to the V2 contracts API?
  - id: create
    intent: Create a contract (V2)
    question: How do I create a new contract with the V2 contracts API?
  - id: getApiContractsV3ByContractId
    intent: Get a contract (V3)
    question: How do I fetch a contract by ID with the V3 contracts API?
  - id: deleteApiContractsV3ByContractId
    intent: Delete a contract (V3)
    question: How do I delete a contract with the V3 contracts API?
  - id: patchApiContractsV3ByContractId
    intent: Update a contract
    question: How do I change an existing contract's details?
  phrasing_ops: 16
  slug: candid-health-contracts-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Coverages API from Candid Health — 9 operation(s) for coverages.
  name: Candid Health Coverages API
  phrasing_intents:
  - id: create
    intent: Create a patient insurance coverage
    question: How do I add a patient's insurance card details as a coverage?
  - id: get_multi
    intent: List coverages for a patient
    question: Which insurance coverages does a patient have on file?
  - id: update
    intent: Update a coverage version
    question: How do I change a coverage's plan or subscriber?
  - id: get_multi_paginated
    intent: Paginate coverages for a patient
    question: Can I page through a patient's coverages with a page token?
  - id: get
    intent: Get one coverage
    question: What plan and subscriber are on a specific coverage?
  - id: get_history
    intent: Get a coverage's version history
    question: What changes have been made to a coverage over time?
  - id: scan
    intent: Scan for coverage updates
    question: How do I poll for new coverage updates?
  - id: batch_update_ppg
    intent: Update all coverages for a payer plan group
    question: Can I change the payer plan group on every coverage for a patient at once?
  phrasing_ops: 10
  slug: candid-health-coverages-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Custom Schemas API from Candid Health — 2 operation(s) for custom schemas.
  name: Candid Health Custom Schemas API
  phrasing_intents:
  - id: getMulti
    intent: List custom schemas
    question: Which custom schemas have I defined for claims?
  - id: create
    intent: Create a custom schema
    question: How do I define a new set of keys for claims?
  - id: get
    intent: Get a custom schema
    question: What fields does a particular custom schema have?
  - id: update
    intent: Add fields to a custom schema
    question: Can I add new fields to an existing custom schema?
  phrasing_ops: 4
  slug: candid-health-custom-schemas-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Eligibility API from Candid Health — 1 operation(s) for eligibility.
  name: Candid Health Eligibility API
  phrasing_intents:
  - id: submit_eligibility_check_availity
    intent: Check patient coverage (Availity GET)
    question: How do I check a patient's insurance coverage through Availity with the GET endpoint?
  - id: submit_eligibility_check_availity_post
    intent: Check patient coverage (Availity POST)
    question: How do I submit an Availity eligibility check with the POST endpoint?
  phrasing_ops: 2
  slug: candid-health-eligibility-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Eligibility Checks API from Candid Health — 9 operation(s) for eligibility checks.
  name: Candid Health Eligibility Checks API
  phrasing_intents:
  - id: post
    intent: Check a patient's insurance coverage in real time
    question: How do I check a patient's insurance coverage against a payer in real time?
  - id: batch
    intent: Send a batch of eligibility checks
    question: How do I send many patient insurance eligibility checks at once?
  - id: poll-batch
    intent: Check a batch of eligibility checks
    question: Has my batch of eligibility checks finished?
  - id: payer-search
    intent: Search eligible payers
    question: Which payers accept eligibility checks from my practice?
  - id: recommendation
    intent: Get eligibility recommendations
    question: What eligibility recommendations exist for my patients?
  - id: create-recommendation
    intent: Create an eligibility recommendation
    question: How do I create an eligibility recommendation for a patient?
  - id: vote-recommendation
    intent: Vote on an eligibility recommendation
    question: Can I rate an eligibility recommendation as good or bad?
  - id: get-multi
    intent: Look up eligibility checks
    question: Can I look up eligibility checks for a patient by member ID?
  phrasing_ops: 10
  slug: candid-health-eligibility-checks-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Encounter Attachments API from Candid Health — 4 operation(s) for encounter attachments.
  name: Candid Health Encounter Attachments API
  phrasing_intents:
  - id: get
    intent: List attachments on an encounter
    question: What documents are attached to an encounter?
  - id: create
    intent: Upload a file to an encounter (deprecated)
    question: How do I upload a file to an encounter with the older endpoint?
  - id: delete
    intent: Delete an attachment from an encounter
    question: How do I remove a document from an encounter?
  - id: create-with-description
    intent: Upload a file to an encounter with a description
    question: Can I attach a file to an encounter and describe it?
  - id: create-with-charge-capture-external-id
    intent: Upload a file using a charge capture external ID
    question: How do I attach a file to an encounter created from a charge capture?
  - id: get-by-charge-capture-external-id
    intent: List attachments for a charge capture
    question: Which files are attached to a charge capture?
  - id: delete-by-charge-capture-external-id
    intent: Delete an attachment by charge capture external ID
    question: How do I remove a file attached to a charge capture?
  phrasing_ops: 7
  slug: candid-health-encounter-attachments-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Encounter Providers API from Candid Health — 9 operation(s) for encounter providers.
  name: Candid Health Encounter Providers API
  phrasing_intents:
  - id: update_referring_provider
    intent: Update the referring provider on an encounter
    question: Can I change the referring provider on an encounter after it's started?
  - id: update_initial_referring_provider
    intent: Set the referring provider on an encounter
    question: How do I add the provider who sent a patient to an encounter?
  - id: delete_initial_referring_provider
    intent: Remove the initial referring provider from an encounter
    question: How do I clear the initial referring provider on an encounter?
  - id: update_supervising_provider
    intent: Set the supervising provider on an encounter
    question: Who was the attending doctor supervising an encounter?
  - id: delete_supervising_provider
    intent: Remove the supervising provider from an encounter
    question: How do I clear the supervising provider on an encounter?
  - id: update_ordering_provider
    intent: Update the ordering provider on a service line
    question: Can I change the ordering provider on a service line?
  - id: delete_ordering_provider
    intent: Remove the ordering provider from a service line
    question: How do I clear the ordering provider on a service line?
  - id: create_referring_provider
    intent: Add a referring provider to an encounter
    question: How do I add a referring provider to an encounter?
  phrasing_ops: 12
  slug: candid-health-encounter-providers-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Encounter Supplemental Information API from Candid Health — 2 operation(s) for encounter supplemental information.
  name: Candid Health Encounter Supplemental Information API
  phrasing_intents:
  - id: get
    intent: Get an encounter's supplemental information
    question: What supplemental information is attached to an encounter?
  - id: create
    intent: Attach supplemental information to an encounter
    question: How do I attach a supplemental report to an encounter?
  - id: update
    intent: Update an encounter's supplemental information
    question: Can I change the transmission code on an existing supplemental attachment?
  - id: delete
    intent: Remove supplemental information from an encounter
    question: How do I remove a supplemental attachment from an encounter?
  phrasing_ops: 4
  slug: candid-health-encounter-supplemental-information-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Encounters API from Candid Health — 6 operation(s) for encounters.
  name: Candid Health Encounters API
  phrasing_intents:
  - id: getAll
    intent: List patient encounters
    question: Which patient encounters were billed to a particular insurance company?
  - id: create
    intent: Create a professional billing encounter
    question: How do I bill a professional care visit for a patient?
  - id: get
    intent: Get an encounter
    question: What diagnoses and service lines are on a specific encounter?
  - id: update
    intent: Update an encounter
    question: Can I change the responsible party on an encounter?
  - id: create-universal
    intent: Create a professional or institutional encounter
    question: Can I bill an institutional claim through the universal endpoint?
  - id: create-from-pre-encounter-patient-universal
    intent: Create an encounter from a pre-encounter patient
    question: How do I create an encounter from a patient and appointment managed in the pre-encounter service?
  - id: create-from-pre-encounter-patient
    intent: Create an encounter from a pre-encounter patient
    question: How do I create an encounter from a patient and appointment on the pre-encounter service?
  - id: update-universal
    intent: Update an institutional or professional encounter
    question: How do I update an encounter created from a pre-encounter patient?
  phrasing_ops: 8
  slug: candid-health-encounters-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Events API from Candid Health — 2 operation(s) for events.
  name: Candid Health Events API
  phrasing_intents:
  - id: scan
    intent: Scan recent events
    question: What events have happened in the last 30 days?
  - id: get
    intent: Get an event
    question: How do I look up one event by its ID?
  phrasing_ops: 2
  slug: candid-health-events-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Exports API from Candid Health — 1 operation(s) for exports.
  name: Candid Health Exports API
  phrasing_intents:
  - id: get_exports
    intent: Export claim submission reports
    question: Can I still pull claim submission CSVs through the API?
  phrasing_ops: 1
  slug: candid-health-exports-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The External Payment Account Config API from Candid Health — 1 operation(s) for external payment account config.
  name: Candid Health External Payment Account Config API
  phrasing_intents:
  - id: get_multi
    intent: List external payment account configs
    question: Which external payment account configurations are set up for our practice?
  phrasing_ops: 1
  slug: candid-health-external-payment-account-config-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Fee Schedules API from Candid Health — 11 operation(s) for fee schedules.
  name: Candid Health Fee Schedules API
  phrasing_intents:
  - id: get_match
    intent: Get the rate that matches a service line
    question: What rate applies to a given service line?
  - id: test_match
    intent: Test a service line against a rate
    question: Does a particular rate match a service line?
  - id: get_multi
    intent: List fee schedule rates for a CPT code
    question: What fee schedule rates apply to a CPT code?
  - id: upload_fee_schedule
    intent: Upload a fee schedule
    question: How do I upload a new fee schedule?
  - id: get_unique_values_for_dimension
    intent: List unique values for a fee schedule dimension
    question: Which zip codes have fee schedule rates?
  - id: get_rate_history
    intent: Get all versions of a rate
    question: What versions has a rate had?
  - id: delete_rate
    intent: Soft delete a rate
    question: How do I soft delete a rate?
  - id: get_payer_thresholds_default
    intent: Get the default payer threshold
    question: What is the default payer threshold?
  phrasing_ops: 12
  slug: candid-health-fee-schedules-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Guarantors API from Candid Health — 2 operation(s) for guarantors.
  name: Candid Health Guarantors API
  phrasing_intents:
  - id: create
    intent: Add a guarantor for an encounter
    question: How do I add a guarantor to a patient encounter?
  - id: get
    intent: Get a guarantor
    question: What are the details of a guarantor?
  - id: update
    intent: Update a guarantor
    question: Can I change a guarantor's phone consent after they are created?
  phrasing_ops: 3
  slug: candid-health-guarantors-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Health Care Code Informations API from Candid Health — 1 operation(s) for health care code informations.
  name: Candid Health Health Care Code Informations API
  phrasing_intents:
  - id: update
    intent: Update an encounter's health care code information
    question: How do I add or change the principal diagnosis on an encounter?
  - id: get_all_for_encounter
    intent: Get health care code information for an encounter
    question: What diagnosis and procedure codes are on file for an encounter?
  phrasing_ops: 2
  slug: candid-health-health-care-code-informations-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Images API from Candid Health — 3 operation(s) for images.
  name: Candid Health Images API
  phrasing_intents:
  - id: create
    intent: Add a reference image
    question: How do I upload a reference image for a patient?
  - id: getMulti
    intent: Search reference images
    question: Can I search reference images by patient or coverage?
  - id: get
    intent: Get a reference image
    question: Can I fetch one reference image by its ID?
  - id: update
    intent: Update a reference image
    question: How do I change the name or status of an existing image?
  - id: deactivate
    intent: Deactivate a reference image
    question: Can I deactivate an old reference image?
  phrasing_ops: 5
  slug: candid-health-images-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Import Invoice API from Candid Health — 2 operation(s) for import invoice.
  name: Candid Health Import Invoice API
  phrasing_intents:
  - id: import_invoice
    intent: Import an invoice from a third-party system
    question: How do I bring an invoice from our billing software into Candid?
  - id: get_multi
    intent: List imported invoices
    question: Which invoices has Candid imported from our billing system?
  - id: get
    intent: View an imported invoice
    question: What are the details of an invoice I imported?
  - id: update
    intent: Update an imported invoice
    question: Can I change the due date on an imported invoice?
  phrasing_ops: 4
  slug: candid-health-import-invoice-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Insurance Adjudications API from Candid Health — 1 operation(s) for insurance adjudications.
  name: Candid Health Insurance Adjudications API
  phrasing_intents:
  - id: get
    intent: Get an insurance adjudication
    question: How do I look up an insurance adjudication by its ID?
  phrasing_ops: 1
  slug: candid-health-insurance-adjudications-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Insurance Refunds API from Candid Health — 2 operation(s) for insurance refunds.
  name: Candid Health Insurance Refunds API
  phrasing_intents:
  - id: get_multi
    intent: List insurance refunds
    question: Which insurance refunds has my payer sent?
  - id: create
    intent: Record an insurance refund
    question: How do I record a refund a payer sent me?
  - id: get
    intent: Get an insurance refund
    question: What are the details of one insurance refund?
  - id: update
    intent: Update an insurance refund
    question: Can I change the reason on an insurance refund?
  - id: delete
    intent: Delete an insurance refund
    question: How do I remove a refund record I recorded by mistake?
  phrasing_ops: 5
  slug: candid-health-insurance-refunds-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Lists API from Candid Health — 2 operation(s) for lists.
  name: Candid Health Lists API
  phrasing_intents:
  - id: get_patient_list
    intent: List patients with dependent objects
    question: How do I get a list of patients with their appointments and vitals?
  - id: get_appointment_list
    intent: Search appointments
    question: How do I find appointments that match a date range?
  phrasing_ops: 2
  slug: candid-health-lists-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Medication Dispense API from Candid Health — 1 operation(s) for medication dispense.
  name: Candid Health Medication Dispense API
  phrasing_intents:
  - id: create
    intent: Record a medication dispense
    question: How do I record a patient's medication dispense from a pharmacy?
  phrasing_ops: 1
  slug: candid-health-medication-dispense-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Non Insurance Payer Payments API from Candid Health — 2 operation(s) for non insurance payer payments.
  name: Candid Health Non Insurance Payer Payments API
  phrasing_intents:
  - id: get_multi
    intent: List non-insurance payer payments
    question: How do I see payments made by a non-insurance payer?
  - id: create
    intent: Record a non-insurance payer payment
    question: How do I record a payment a patient made directly?
  - id: get
    intent: Get a non-insurance payer payment
    question: How do I look up one non-insurance payer payment?
  - id: update
    intent: Update a non-insurance payer payment
    question: Can I change the note on a non-insurance payer payment?
  - id: delete
    intent: Delete a non-insurance payer payment
    question: How do I remove a payment a patient paid by mistake?
  phrasing_ops: 5
  slug: candid-health-non-insurance-payer-payments-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Non Insurance Payer Refunds API from Candid Health — 2 operation(s) for non insurance payer refunds.
  name: Candid Health Non Insurance Payer Refunds API
  phrasing_intents:
  - id: get_multi
    intent: List non-insurance payer refunds
    question: Which refunds have been issued to a non-insurance payer?
  - id: create
    intent: Refund a non-insurance payer
    question: How do I refund a patient who paid out of pocket?
  - id: get
    intent: Get a non-insurance payer refund
    question: What are the details of a specific non-insurance payer refund?
  - id: update
    intent: Update a non-insurance payer refund
    question: How do I correct the amount on a refund paid to a non-insurance payer?
  - id: delete
    intent: Delete a non-insurance payer refund
    question: Can I delete a refund I issued by mistake?
  phrasing_ops: 5
  slug: candid-health-non-insurance-payer-refunds-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Non Insurance Payers API from Candid Health — 4 operation(s) for non insurance payers.
  name: Candid Health Non Insurance Payers API
  phrasing_intents:
  - id: create
    intent: Create a non-insurance payer
    question: How do I add a non-insurance payer for a clinical trial?
  - id: get_multi
    intent: List non-insurance payers
    question: Which non-insurance payers are set up for a given organization?
  - id: toggle_enablement
    intent: Enable or disable a non-insurance payer
    question: Can I disable a non-insurance payer without deleting it?
  - id: getCategories
    intent: List non-insurance payer categories
    question: What categories exist for non-insurance payers?
  - id: get
    intent: Get a non-insurance payer
    question: What category and address are set on a non-insurance payer?
  - id: update
    intent: Update a non-insurance payer
    question: Can I change the category of an existing non-insurance payer?
  - id: delete
    intent: Delete a non-insurance payer
    question: How do I remove a non-insurance payer?
  phrasing_ops: 7
  slug: candid-health-non-insurance-payers-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Notes API from Candid Health — 3 operation(s) for notes.
  name: Candid Health Notes API
  phrasing_intents:
  - id: get
    intent: Get a note
    question: How do I read a note by its ID?
  - id: create
    intent: Add a note about a patient
    question: How do I add a note to a patient's record?
  - id: update
    intent: Update a note
    question: How do I edit a note without creating a new version?
  - id: deactivate
    intent: Deactivate a note
    question: How do I hide a note without deleting it?
  phrasing_ops: 4
  slug: candid-health-notes-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Organization External Providers API from Candid Health — 4 operation(s) for organization external providers.
  name: Candid Health Organization External Providers API
  phrasing_intents:
  - id: get
    intent: Get an organization external provider
    question: How do I look up a provider in my organization's directory by ID?
  - id: getMulti
    intent: Search organization external providers
    question: Which external providers in my organization have a given NPI?
  - id: create
    intent: Add an external provider to the organization
    question: How do I add a new doctor to my organization's directory?
  - id: update
    intent: Update an external provider
    question: How do I change a provider's phone number or address?
  - id: deactivate
    intent: Deactivate an external provider
    question: How do I deactivate a provider so they can no longer bill?
  - id: scan
    intent: Scan external provider updates
    question: How do I poll for changes to external providers since a given time?
  phrasing_ops: 6
  slug: candid-health-organization-external-providers-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Organization Providers API from Candid Health — 5 operation(s) for organization providers.
  name: Candid Health Organization Providers API
  phrasing_intents:
  - id: get
    intent: Get an organization provider
    question: How do I look up a provider's details by its organization provider ID?
  - id: update
    intent: Update an organization provider
    question: How do I change a provider's rendering or billing status?
  - id: get_multi
    intent: List organization providers
    question: Which providers in my organization can render services?
  - id: create
    intent: Create an organization provider
    question: How do I add a new provider to my organization?
  - id: upload_attachment
    intent: Upload a document to a provider
    question: How do I upload a W-9 or bank letter for a provider?
  - id: list_attachments
    intent: List attachments for a provider
    question: What documents are attached to a provider?
  - id: download_attachment
    intent: Download a provider attachment
    question: How do I download a document attached to a provider?
  - id: delete_attachment
    intent: Delete a provider attachment
    question: How do I remove a document from a provider?
  phrasing_ops: 8
  slug: candid-health-organization-providers-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Organization Service Facilities API from Candid Health — 3 operation(s) for organization service facilities.
  name: Candid Health Organization Service Facilities API
  phrasing_intents:
  - id: get
    intent: Get an organization service facility
    question: How do I look up one clinic's details by its ID?
  - id: update
    intent: Update an organization service facility
    question: Can I change the name or address of a clinic?
  - id: delete
    intent: Delete an organization service facility
    question: How do I remove a clinic from my organization?
  - id: get_multi
    intent: List organization service facilities
    question: Which clinics are set up in my organization?
  - id: create
    intent: Create an organization service facility
    question: How do I add a new clinic to my organization?
  - id: get_by_external_id
    intent: Look up a service facility by external ID
    question: Can I find a clinic in Candid using the ID from my EMR?
  phrasing_ops: 6
  slug: candid-health-organization-service-facilities-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Patient Ar API from Candid Health — 2 operation(s) for patient ar.
  name: Candid Health Patient Ar API
  phrasing_intents:
  - id: list-inventory
    intent: List patient accounts receivable inventory
    question: Which patient accounts receivable records have been created since a date?
  - id: itemize
    intent: Itemize a claim's invoice data
    question: How are the charges on a patient claim itemized for billing?
  phrasing_ops: 2
  slug: candid-health-patient-ar-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Patient Merge API from Candid Health — 5 operation(s) for patient merge.
  name: Candid Health Patient Merge API
  phrasing_intents:
  - id: create
    intent: Merge one patient into another
    question: How do I merge a duplicate patient into a primary patient?
  - id: get_status
    intent: Check a patient merge record
    question: Has a particular patient merge been processed?
  - id: get_all_by_mrn
    intent: List all merges for a patient
    question: Which patients were merged into a given patient?
  - id: deactivate
    intent: Deactivate a patient merge record
    question: How do I undo a patient merge?
  - id: scan
    intent: Poll patient merge updates
    question: How do I fetch patient merge updates since a timestamp?
  phrasing_ops: 5
  slug: candid-health-patient-merge-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Patient Payments API from Candid Health — 2 operation(s) for patient payments.
  name: Candid Health Patient Payments API
  phrasing_intents:
  - id: getMulti
    intent: List patient payments
    question: Which payments have been made by a patient?
  - id: create
    intent: Record a patient payment
    question: How do I record a payment a patient made?
  - id: get
    intent: Get a patient payment
    question: What are the details of one patient payment?
  - id: update
    intent: Update a patient payment
    question: Can I change the note on a payment I already recorded?
  - id: delete
    intent: Delete a patient payment
    question: Can I remove a payment record I recorded by mistake?
  phrasing_ops: 5
  slug: candid-health-patient-payments-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Patient Refunds API from Candid Health — 2 operation(s) for patient refunds.
  name: Candid Health Patient Refunds API
  phrasing_intents:
  - id: getMulti
    intent: List patient refunds
    question: Which patient refunds have been issued for a particular claim?
  - id: create
    intent: Record a patient refund
    question: How do I record a refund that goes toward a patient's claim?
  - id: get
    intent: Get a patient refund
    question: What are the details of one patient refund?
  - id: update
    intent: Update a patient refund
    question: Can I change the note on a refund I already recorded?
  - id: delete
    intent: Delete a patient refund
    question: How do I delete a patient refund I recorded by mistake?
  phrasing_ops: 5
  slug: candid-health-patient-refunds-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Patients API from Candid Health — 11 operation(s) for patients.
  name: Candid Health Patients API
  phrasing_intents:
  - id: create
    intent: Create a patient record
    question: How do I add a new patient with a birth date and address?
  - id: search
    intent: Search patients by MRN or name
    question: How do I find a patient by medical record number?
  - id: create_with_mrn
    intent: Create a patient with a pre-existing MRN
    question: Can I add a patient to my practice using an MRN from their old system?
  - id: get_multi
    intent: Look up patients by MRN
    question: Can I fetch several patients by their medical record numbers at once?
  - id: search_providers
    intent: Find referring providers
    question: How do I find a referring physician by name or NPI?
  - id: get
    intent: Get a patient record
    question: How do I retrieve one patient's full record?
  - id: get_by_mrn
    intent: Get a patient by MRN
    question: How do I find a patient when I only have their medical record number?
  - id: get_history
    intent: Get a patient's full version history
    question: How do I see every version of a patient record?
  phrasing_ops: 14
  slug: candid-health-patients-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Payer Plan Groups API from Candid Health — 2 operation(s) for payer plan groups.
  name: Candid Health Payer Plan Groups API
  phrasing_intents:
  - id: getMulti
    intent: List payer plans
    question: Which payer plans are set up for a given payer?
  - id: create
    intent: Create a payer plan
    question: How do I add a new payer plan for a payer?
  - id: get
    intent: Get a payer plan
    question: What payer plan is configured for a given payer plan ID?
  - id: update
    intent: Update a payer plan
    question: Can I change the name or type of an existing payer plan?
  - id: deactivate
    intent: Deactivate a payer plan
    question: How do I deactivate a payer plan?
  phrasing_ops: 5
  slug: candid-health-payer-plan-groups-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Payers API from Candid Health — 4 operation(s) for payers.
  name: Candid Health Payers API
  phrasing_intents:
  - id: get
    intent: Get a payer
    question: How do I look up a payer's details by UUID?
  - id: getAll
    intent: List payers
    question: Which payers are in my payer directory?
  - id: getApiPayersV4ByPayerUuid
    intent: Get a payer (v4)
    question: How do I fetch a payer's details with the v4 endpoint?
  - id: getApiPayersV4
    intent: Browse payers page by page
    question: What payers can I page through in Candid Health, and how many come back per page?
  phrasing_ops: 4
  slug: candid-health-payers-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Provider Credentialing Span API from Candid Health — 4 operation(s) for provider credentialing span.
  name: Candid Health Provider Credentialing Span API
  phrasing_intents:
  - id: createFacility
    intent: Create a facility credentialing span
    question: How do I add credentialing coverage for a facility?
  - id: getAllFacilities
    intent: List credentialing spans for a facility
    question: Which credentialing spans cover a given facility?
  - id: getFacility
    intent: Get a facility credentialing span
    question: What payer and contracting provider cover a facility credentialing span?
  - id: deleteFacility
    intent: Delete a facility credentialing span
    question: Can I remove credentialing coverage for a facility?
  - id: updateFacility
    intent: Update a facility credentialing span
    question: Can I change the contracting provider on a facility credentialing span?
  - id: create
    intent: Create a provider credentialing span
    question: How do I cover a rendering provider under a payer's credentialing?
  - id: getAll
    intent: List credentialing spans for a provider
    question: Which credentialing spans cover a rendering provider?
  - id: get
    intent: Get a provider credentialing span
    question: What dates does a rendering provider's credentialing span cover?
  phrasing_ops: 10
  slug: candid-health-provider-credentialing-span-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Service Lines API from Candid Health — 4 operation(s) for service lines.
  name: Candid Health Service Lines API
  phrasing_intents:
  - id: create
    intent: Add a professional service line to a claim
    question: How do I add a CPT code line to a professional claim?
  - id: create-universal
    intent: Add a professional or institutional service line
    question: Can I add an uncoded institutional service line by revenue code?
  - id: update-universal
    intent: Edit an encounter service line
    question: How do I change the charge amount on a service line?
  - id: update
    intent: Update a professional service line
    question: Can I change the CPT code on a professional service line?
  - id: delete
    intent: Delete a service line
    question: Can I remove a service line from a claim?
  phrasing_ops: 5
  slug: candid-health-service-lines-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Superbill API from Candid Health — 1 operation(s) for superbill.
  name: Candid Health Superbill API
  phrasing_intents:
  - id: create_superbill
    intent: Create a superbill for a patient
    question: How do I generate a superbill for a patient's visits over a date range?
  phrasing_ops: 1
  slug: candid-health-superbill-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Tags API from Candid Health — 3 operation(s) for tags.
  name: Candid Health Tags API
  phrasing_intents:
  - id: get
    intent: Get a tag by ID
    question: How do I look up one tag by its ID?
  - id: getAll
    intent: List all tags
    question: Which alert tags exist in my account?
  - id: create
    intent: Create a tag
    question: How do I add a new alert tag?
  - id: update
    intent: Update a tag
    question: How do I rename an existing tag?
  - id: deactivate
    intent: Deactivate a tag
    question: How do I stop using a tag without deleting it?
  phrasing_ops: 5
  slug: candid-health-tags-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Tasks API from Candid Health — 3 operation(s) for tasks.
  name: Candid Health Tasks API
  phrasing_intents:
  - id: get_actions
    intent: List the actions on a task
    question: What actions have been taken on a task?
  - id: get_multi
    intent: List tasks
    question: Which tasks are open for a given encounter?
  - id: create
    intent: Create a task
    question: How do I create a task to block claim submission?
  - id: get
    intent: Get a task
    question: What is the status of a specific task?
  - id: update
    intent: Update a task
    question: How do I reassign a task to a different user?
  phrasing_ops: 5
  slug: candid-health-tasks-api
- baseURL: https://api.joincandidhealth.com
  baseurl_source: declared
  description: The Write Offs API from Candid Health — 5 operation(s) for write offs.
  name: Candid Health Write Offs API
  phrasing_intents:
  - id: get_multi
    intent: List write-offs
    question: Can I list write-offs applied to a specific claim?
  - id: create
    intent: Apply a write-off to a claim or service line
    question: How do I apply a write-off to a billing provider's claim?
  - id: get
    intent: Get a write-off
    question: What are the details of a specific write-off?
  - id: revert
    intent: Revert a write-off
    question: Can I undo a write-off I applied by mistake?
  - id: revert-insurance-balance-adjustment
    intent: Revert an insurance balance adjustment
    question: How do I reverse an insurance balance adjustment?
  - id: revert-era-originated-insurance-balance-adjustment
    intent: Revert an ERA-originated insurance adjustment
    question: Can I reverse an insurance adjustment that came from an ERA?
  phrasing_ops: 6
  slug: candid-health-write-offs-api
artifact_total: 136
collections:
- collection_type: open
  name: Candid Health Auth API
  slug: open-candid-health-auth-api
- collection_type: open
  name: Candid Health Auth Charge Capture API
  slug: open-candid-health-charge-capture-api
- collection_type: open
  name: Candid Health Auth Eligibility API
  slug: open-candid-health-eligibility-api
- collection_type: open
  name: Candid Health Auth Encounters API
  slug: open-candid-health-encounters-api
- collection_type: open
  name: Candid Health Auth Events API
  slug: open-candid-health-events-api
- collection_type: open
  name: Candid Health Auth Fee Schedules API
  slug: open-candid-health-fee-schedules-api
- collection_type: open
  name: Candid Health Auth Insurance Adjudications API
  slug: open-candid-health-insurance-adjudications-api
- collection_type: open
  name: Candid Health Auth Payers API
  slug: open-candid-health-payers-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default API
  slug: open-candid-health-subpackage-auth-subpackage-auth-default-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_billing-notes.subpackage_billing-notes/v2 API
  slug: open-candid-health-subpackage-billing-notes-subpackage-billing-notes-v2-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_charge-capture-bundles.subpackage_charge-capture-bundles/v1 API
  slug: open-candid-health-subpackage-charge-capture-bundles-subpackage-charge-capture-bundles-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_charge-capture.subpackage_charge-capture/v1 API
  slug: open-candid-health-subpackage-charge-capture-subpackage-charge-capture-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_contracts.subpackage_contracts/v2 API
  slug: open-candid-health-subpackage-contracts-subpackage-contracts-v2-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_contracts.subpackage_contracts/v3 API
  slug: open-candid-health-subpackage-contracts-subpackage-contracts-v3-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_credentialing.subpackage_credentialing/v2 API
  slug: open-candid-health-subpackage-credentialing-subpackage-credentialing-v2-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_custom-schemas.subpackage_custom-schemas/v1 API
  slug: open-candid-health-subpackage-custom-schemas-subpackage-custom-schemas-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_diagnoses API
  slug: open-candid-health-subpackage-diagnoses-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_eligibility.subpackage_eligibility/v2 API
  slug: open-candid-health-subpackage-eligibility-subpackage-eligibility-v2-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_encounter-attachments.subpackage_encounter-attachments/v1 API
  slug: open-candid-health-subpackage-encounter-attachments-subpackage-encounter-attachments-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_encounter-providers.subpackage_encounter-providers/v2 API
  slug: open-candid-health-subpackage-encounter-providers-subpackage-encounter-providers-v2-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_encounter-supplemental-information.subpackage_encounter-supplemental-information/v1 API
  slug: open-candid-health-subpackage-encounter-supplemental-information-subpackage-encounter-supplemental-information-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_encounters.subpackage_encounters/v4 API
  slug: open-candid-health-subpackage-encounters-subpackage-encounters-v4-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_events.subpackage_events/v1 API
  slug: open-candid-health-subpackage-events-subpackage-events-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_exports.subpackage_exports/v3 API
  slug: open-candid-health-subpackage-exports-subpackage-exports-v3-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_external-payment-account-config.subpackage_external-payment-account-config/v1 API
  slug: open-candid-health-subpackage-external-payment-account-config-subpackage-external-payment-account-config-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_fee-schedules.subpackage_fee-schedules/v3 API
  slug: open-candid-health-subpackage-fee-schedules-subpackage-fee-schedules-v3-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_guarantor.subpackage_guarantor/v1 API
  slug: open-candid-health-subpackage-guarantor-subpackage-guarantor-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_health-care-code-information.subpackage_health-care-code-information/v1 API
  slug: open-candid-health-subpackage-health-care-code-information-subpackage-health-care-code-information-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_import-invoice.subpackage_import-invoice/v1 API
  slug: open-candid-health-subpackage-import-invoice-subpackage-import-invoice-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_insurance-adjudications.subpackage_insurance-adjudications/v1 API
  slug: open-candid-health-subpackage-insurance-adjudications-subpackage-insurance-adjudications-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_insurance-refunds.subpackage_insurance-refunds/v1 API
  slug: open-candid-health-subpackage-insurance-refunds-subpackage-insurance-refunds-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_medication-dispense.subpackage_medication-dispense/v1 API
  slug: open-candid-health-subpackage-medication-dispense-subpackage-medication-dispense-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_non-insurance-payer-payments.subpackage_non-insurance-payer-payments/v1 API
  slug: open-candid-health-subpackage-non-insurance-payer-payments-subpackage-non-insurance-payer-payments-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_non-insurance-payer-refunds.subpackage_non-insurance-payer-refunds/v1 API
  slug: open-candid-health-subpackage-non-insurance-payer-refunds-subpackage-non-insurance-payer-refunds-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_non-insurance-payers.subpackage_non-insurance-payers/v1 API
  slug: open-candid-health-subpackage-non-insurance-payers-subpackage-non-insurance-payers-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_organization-providers.subpackage_organization-providers/v3 API
  slug: open-candid-health-subpackage-organization-providers-subpackage-organization-providers-v3-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_organization-service-facilities.subpackage_organization-service-facilities/v2 API
  slug: open-candid-health-subpackage-organization-service-facilities-subpackage-organization-service-facilities-v2-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_patient-ar.subpackage_patient-ar/v1 API
  slug: open-candid-health-subpackage-patient-ar-subpackage-patient-ar-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_patient-payments.subpackage_patient-payments/v4 API
  slug: open-candid-health-subpackage-patient-payments-subpackage-patient-payments-v4-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_patient-refunds.subpackage_patient-refunds/v1 API
  slug: open-candid-health-subpackage-patient-refunds-subpackage-patient-refunds-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_payer-plan-groups.subpackage_payer-plan-groups/v1 API
  slug: open-candid-health-subpackage-payer-plan-groups-subpackage-payer-plan-groups-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_payers.subpackage_payers/v3 API
  slug: open-candid-health-subpackage-payers-subpackage-payers-v3-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_payers.subpackage_payers/v4 API
  slug: open-candid-health-subpackage-payers-subpackage-payers-v4-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_pre-encounter.subpackage_pre-encounter/appointments.subpackage_pre-encounter/appointments/v1 API
  slug: open-candid-health-subpackage-pre-encounter-subpackage-pre-encounter-appointments-subpackage-pre-encounter-appointments-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_pre-encounter.subpackage_pre-encounter/coverages.subpackage_pre-encounter/coverages/v1 API
  slug: open-candid-health-subpackage-pre-encounter-subpackage-pre-encounter-coverages-subpackage-pre-encounter-coverages-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_pre-encounter.subpackage_pre-encounter/eligibilityChecks.subpackage_pre-encounter/eligibilityChecks/v1 API
  slug: open-candid-health-subpackage-pre-encounter-subpackage-pre-encounter-eligibilitychecks-subpackage-pre-encounter-eligibilitychecks-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_pre-encounter.subpackage_pre-encounter/images.subpackage_pre-encounter/images/v1 API
  slug: open-candid-health-subpackage-pre-encounter-subpackage-pre-encounter-images-subpackage-pre-encounter-images-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_pre-encounter.subpackage_pre-encounter/lists.subpackage_pre-encounter/lists/v1 API
  slug: open-candid-health-subpackage-pre-encounter-subpackage-pre-encounter-lists-subpackage-pre-encounter-lists-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_pre-encounter.subpackage_pre-encounter/notes.subpackage_pre-encounter/notes/v1 API
  slug: open-candid-health-subpackage-pre-encounter-subpackage-pre-encounter-notes-subpackage-pre-encounter-notes-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_pre-encounter.subpackage_pre-encounter/organizationExternalProviders.subpackage_pre-encounter/organizationExternalProviders/v1 API
  slug: open-candid-health-subpackage-pre-encounter-subpackage-pre-encounter-organizationexternalproviders-subpackage-pre-encounter-organizationexternalproviders-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_pre-encounter.subpackage_pre-encounter/patients.subpackage_pre-encounter/patients/v1 API
  slug: open-candid-health-subpackage-pre-encounter-subpackage-pre-encounter-patients-subpackage-pre-encounter-patients-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_pre-encounter.subpackage_pre-encounter/tags.subpackage_pre-encounter/tags/v1 API
  slug: open-candid-health-subpackage-pre-encounter-subpackage-pre-encounter-tags-subpackage-pre-encounter-tags-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_service-lines.subpackage_service-lines/v2 API
  slug: open-candid-health-subpackage-service-lines-subpackage-service-lines-v2-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_superbills.subpackage_superbills/v1 API
  slug: open-candid-health-subpackage-superbills-subpackage-superbills-v1-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_tasks.subpackage_tasks/v3 API
  slug: open-candid-health-subpackage-tasks-subpackage-tasks-v3-api
- collection_type: open
  name: API Reference subpackage_auth.subpackage_auth/default subpackage_write-offs.subpackage_write-offs/v1 API
  slug: open-candid-health-subpackage-write-offs-subpackage-write-offs-v1-api
- collection_type: open
  name: Candid Health API
  slug: open-candidhealth
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://candidhealth.com/request-a-demo
- group: other
  href: https://artifacts.apis.io/candid-health/capabilities/candid-health-capability-edges.yml
  title: Candid Health Business Capability Map
  type: CapabilityMap
  url: capabilities/candid-health-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/candid-health/agentic-access/candid-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/candid-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/candid-health/security/candid-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candid-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/candid-health/authentication/candid-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/candid-health-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://candidhealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joincandidhealth.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/candidhealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/candid-health
- group: company
  title: ''
  type: Blog
  url: https://candidhealth.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joincandidhealth.com
- group: other
  title: ''
  type: X
  url: https://x.com/candid_health
- group: commercial
  href: https://artifacts.apis.io/candid-health/plans/candid-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/candid-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/candid-health/rate-limits/candid-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/candid-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/candid-health/finops/candid-health-finops.yml
  title: ''
  type: FinOps
  url: finops/candid-health-finops.yml
- group: docs
  href: https://artifacts.apis.io/candid-health/openapi/_original/candid-health-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/candid-health-openapi.yml
- group: design
  href: https://artifacts.apis.io/candid-health/vocabulary/candid-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/candid-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/candid-health/json-ld/candid-health-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/candid-health-context.jsonld
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/candidhealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/candidhealth
- group: company
  title: ''
  type: Website
  url: https://www.joincandidhealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joincandidhealth.com
- group: build
  href: https://artifacts.apis.io/candid-health/packages/candid-health-packages.yml
  title: ''
  type: Packages
  url: packages/candid-health-packages.yml
- group: build
  href: https://artifacts.apis.io/candid-health/packages/candid-health-packages.yml
  title: ''
  type: SDKs
  url: packages/candid-health-packages.yml
- group: agent
  href: https://artifacts.apis.io/candid-health/well-known/candid-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/candid-health-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://docs.joincandidhealth.com/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/candid-health/mcp/candid-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/candid-health-mcp.yml
- group: build
  href: https://artifacts.apis.io/candid-health/mcp/candid-health-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/candid-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/candid-health/llms/candid-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/candid-health-llms.txt
- group: other
  href: https://artifacts.apis.io/candid-health/overlays/candid-health-original-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/candid-health-original-overlay.yaml
- group: design
  href: https://artifacts.apis.io/candid-health/conformance/candid-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/candid-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/candid-health/conformance/candid-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/candid-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/candid-health/security/candid-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/candid-health-trust-center.yml
- group: design
  href: https://artifacts.apis.io/candid-health/errors/candid-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/candid-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/candid-health/lifecycle/candid-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/candid-health-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.joincandidhealth.com/api-principles/breaking-changes
- group: design
  href: https://artifacts.apis.io/candid-health/conventions/candid-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/candid-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/candid-health/data-model/candid-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/candid-health-data-model.yml
- group: start
  href: https://artifacts.apis.io/candid-health/sandbox/candid-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/candid-health-sandbox.yml
- group: design
  href: https://artifacts.apis.io/candid-health/components/candid-health-components.yml
  title: ''
  type: Components
  url: components/candid-health-components.yml
- group: agent
  href: https://artifacts.apis.io/candid-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/candid-health/examples/candid-health-encounter-create-example.json
  title: ''
  type: Examples
  url: examples/candid-health-encounter-create-example.json
- group: docs
  href: https://artifacts.apis.io/candid-health/json-schema/candid-health-encounter-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/candid-health-encounter-schema.json
- group: design
  href: https://artifacts.apis.io/candid-health/rules/candid-health-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/candid-health-jsonschema-spectral-rules.yml
- group: start
  title: ''
  type: Portal
  url: https://docs.joincandidhealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.joincandidhealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.joincandidhealth.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.joincandidhealth.com/introduction/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.joincandidhealth.com/additional-resources/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.joincandidhealth.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://app.joincandidhealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://candidhealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://candidhealth.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/candid-health/terms/candid-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/candid-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/candid-health/privacy/candid-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/candid-health-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/candid-health/deprecation/candid-health-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/candid-health-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/candid-health/compliance/candid-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/candid-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/candid-health/eligibility/candid-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/candid-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/candid-health/data-license/candid-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/candid-health-data-license.yml
created: 2026-06-12
description: Candid Health is a medical billing automation platform providing REST APIs for submitting claims, checking real-time eligibility, managing encounters, processing remittances, handling prior authorizations, patient collections, credentialing, and full revenue cycle management for healthcare providers.
examples:
- key_count: 3
  name: Candid Health Auth Token Request Example
  slug: candid-health-auth-token-request-example
- key_count: 3
  name: Candid Health Auth Token Response Example
  slug: candid-health-auth-token-response-example
- key_count: 4
  name: Candid Health Eligibility Request Example
  slug: candid-health-eligibility-request-example
- key_count: 10
  name: Candid Health Encounter Create Example
  slug: candid-health-encounter-create-example
finops:
- has_sources: true
  method: derived
  name: Candid Health Finops
  primary_unit: ''
  service_category: ''
  slug: candid-health-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/candid-health.png
json_schemas:
- name: Claim
  property_count: 8
  slug: candid-health-claim
- name: Coverage
  property_count: 18
  slug: candid-health-coverage
- name: EligibilityCheck
  property_count: 6
  slug: candid-health-eligibilitycheck
- name: EligibilityRequest
  property_count: 10
  slug: candid-health-eligibilityrequest
- name: EligibilityResponse
  property_count: 0
  slug: candid-health-eligibilityresponse
- name: Encounter
  property_count: 2
  slug: candid-health-encounter
- name: Patient
  property_count: 52
  slug: candid-health-patient
jsonld:
- class_count: 0
  name: Candid Health Context
  property_count: 51
  slug: candid-health-context
layout: provider
mcp_servers:
- description: 'Candid Health advertises a remote MCP server in its llms.txt and on every documentation page footer. It is live, anonymous and answers tools/list. It is a DOCUMENTATION server, not an API server: the '
  name: Candid Health Documentation MCP Server
  slug: fern-docs-mcp-server
modified: '2026-08-15'
name: Candid Health
nav: Providers
network: true
overview: 'Candid Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Exports API, Patients API, Default API, and 50 more. Tagged areas include Medical Billing, Revenue Cycle Management, Healthcare, Claims, and Eligibility.


  The Candid Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Candid Health''s developer surface includes pricing, authentication, documentation, GitHub presence, engineering blog, sandbox, code examples, and 52 more developer resources.'
plans:
- name: Candid Health Plans Pricing
  plan_count: 1
  slug: candid-health-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Candid Health Rate Limits
  slug: candid-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Candid Health — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: candid-health-jsonschema-spectral-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 16.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.2
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.8
    catalog_earned_first_party: 16.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 23.5
    contract_quality: 69.7
    developer_ergonomics: 72.7
    discoverability: 85.0
    operational_transparency: 50.0
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 47
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/candid-health/candid-health-2026-07-25T204340.png
security:
- kind: authentication
  name: Candid Health Authentication
  slug: candid-health-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Candid Health Domain Security
  slug: candid-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Candid Health Trust Center
  slug: candid-health-trust-center
  summary_line: SOC 2 Type 2, SOC 2 Type 1, SOC 1 Type 1, HIPAA (Business Associate)
skill_count: 5
skills:
- name: Authenticate with Candid Health
  slug: candid-health-authenticate
  url: https://artifacts.apis.io/candid-health/skills/candid-health-authenticate.md
- name: Capture charges in Candid Health
  slug: candid-health-charge-capture
  url: https://artifacts.apis.io/candid-health/skills/candid-health-charge-capture.md
- name: Check patient eligibility with Candid Health
  slug: candid-health-check-eligibility
  url: https://artifacts.apis.io/candid-health/skills/candid-health-check-eligibility.md
- name: Track claim status and reconcile remittance in Candid Health
  slug: candid-health-reconcile-remittance
  url: https://artifacts.apis.io/candid-health/skills/candid-health-reconcile-remittance.md
- name: Submit an encounter (claim) to Candid Health
  slug: candid-health-submit-encounter
  url: https://artifacts.apis.io/candid-health/skills/candid-health-submit-encounter.md
slug: candid-health
tags:
- Medical Billing
- Revenue Cycle Management
- Healthcare
- Claims
- Eligibility
- Prior Authorization
- Patient Collections
- Credentialing
- Insurance
website: https://candidhealth.com/
---
