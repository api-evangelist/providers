---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 142
  human_in_the_loop: 0
  name: Shepherd Veterinary Software Agentic Access
  operation_count: 142
  slug: shepherd-vet-agentic-access
  summary_line: 142 operations · 142 acting
api_count: 1
apis:
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Appointment API from Shepherd Veterinary Software — 3 operation(s) for appointment.
  name: Shepherd Veterinary Software Appointment API
  phrasing_intents:
  - id: OpenApiAppointmentGet
    intent: Search appointments
    question: How do I find appointments booked for a client?
  - id: OpenApiAppointmentPost
    intent: Schedule an appointment
    question: How do I book a new appointment for a client and patient?
  - id: OpenApiAppointmentPut
    intent: Update an appointment
    question: How do I move an existing appointment to a different time?
  phrasing_ops: 3
  slug: shepherd-vet-appointment-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The AppointmentCancellationReason API from Shepherd Veterinary Software — 1 operation(s) for appointmentcancellationreason.
  name: Shepherd Veterinary Software Appointment Cancellation Reason API
  phrasing_intents:
  - id: OpenApiAppointmentCancellationReasonGet
    intent: List appointment cancellation reasons
    question: What reasons can appointments be cancelled for?
  phrasing_ops: 1
  slug: shepherd-vet-appointmentcancellationreason-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The AppointmentNote API from Shepherd Veterinary Software — 1 operation(s) for appointmentnote.
  name: Shepherd Veterinary Software Appointment Note API
  phrasing_intents:
  - id: OpenApiAppointmentNotePost
    intent: Add a note to an appointment
    question: How do I add a note to an appointment from my integration?
  phrasing_ops: 1
  slug: shepherd-vet-appointmentnote-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The AppointmentPatient API from Shepherd Veterinary Software — 1 operation(s) for appointmentpatient.
  name: Shepherd Veterinary Software Appointment Patient API
  phrasing_intents:
  - id: OpenApiAppointmentPatientGet
    intent: Get appointment-patient links
    question: How do I link a patient to an appointment?
  phrasing_ops: 1
  slug: shepherd-vet-appointmentpatient-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The AppointmentStatus API from Shepherd Veterinary Software — 1 operation(s) for appointmentstatus.
  name: Shepherd Veterinary Software Appointment Status API
  phrasing_intents:
  - id: OpenApiAppointmentStatusGet
    intent: List appointment statuses
    question: What appointment statuses are set up for a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-appointmentstatus-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The AppointmentType API from Shepherd Veterinary Software — 1 operation(s) for appointmenttype.
  name: Shepherd Veterinary Software Appointment Type API
  phrasing_intents:
  - id: OpenApiAppointmentTypeGet
    intent: List appointment types
    question: What appointment types are available for booking at a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-appointmenttype-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Attitude API from Shepherd Veterinary Software — 1 operation(s) for attitude.
  name: Shepherd Veterinary Software Attitude API
  phrasing_intents:
  - id: OpenApiAttitudeGet
    intent: Search or list attitude types
    question: How do I find the attitude types used in Shepherd?
  phrasing_ops: 1
  slug: shepherd-vet-attitude-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Breed API from Shepherd Veterinary Software — 1 operation(s) for breed.
  name: Shepherd Veterinary Software Breed API
  phrasing_intents:
  - id: OpenApiBreedGet
    intent: Find dog breeds available to a clinic
    question: Which dog breeds are available to my clinic?
  phrasing_ops: 1
  slug: shepherd-vet-breed-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The CapillaryRefillTime API from Shepherd Veterinary Software — 1 operation(s) for capillaryrefilltime.
  name: Shepherd Veterinary Software Capillary Refill Time API
  phrasing_intents:
  - id: OpenApiCapillaryRefillTimeGet
    intent: Search capillary refill time values
    question: What capillary refill time values have been recorded for a patient?
  phrasing_ops: 1
  slug: shepherd-vet-capillaryrefilltime-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Client API from Shepherd Veterinary Software — 3 operation(s) for client.
  name: Shepherd Veterinary Software Client API
  phrasing_intents:
  - id: OpenApiClientGet
    intent: Find a client across the practice network
    question: How do I find a client's record when I don't know which clinic they are in?
  - id: OpenApiClientPost
    intent: Add a client to a clinic
    question: How do I add a new client to a clinic over the API?
  - id: OpenApiClientPut
    intent: Update a client record
    question: How do I change a client's email address?
  phrasing_ops: 3
  slug: shepherd-vet-client-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ClientBalance API from Shepherd Veterinary Software — 4 operation(s) for clientbalance.
  name: Shepherd Veterinary Software Client Balance API
  phrasing_intents:
  - id: OpenApiClientClinicBalanceAgingGet
    intent: Get client account aging balances
    question: How much does each client owe across all accounts, aged by days?
  - id: OpenApiClientClinicBalanceBalancesGet
    intent: Get client balances
    question: What is the current balance on a client's account?
  - id: OpenApiClientClinicBalanceCreditBalanceAgingGet
    intent: Get client credit balance aging
    question: How much credit does each client have, aged by days?
  - id: OpenApiClientClinicOutstandingBalanceAgingGet
    intent: Get client outstanding balance aging
    question: How much is each client still owed, aged by days?
  phrasing_ops: 4
  slug: shepherd-vet-clientbalance-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ClientCoOwner API from Shepherd Veterinary Software — 1 operation(s) for clientcoowner.
  name: Shepherd Veterinary Software Client Co Owner API
  phrasing_intents:
  - id: OpenApiClientCoOwnerGet
    intent: List co-owners of a client
    question: Which co-owners are on a client's account?
  phrasing_ops: 1
  slug: shepherd-vet-clientcoowner-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ClientDiscount API from Shepherd Veterinary Software — 1 operation(s) for clientdiscount.
  name: Shepherd Veterinary Software Client Discount API
  phrasing_intents:
  - id: OpenApiClientDiscountGet
    intent: List client discount codes
    question: How do I find the discount codes applied to a client's account?
  phrasing_ops: 1
  slug: shepherd-vet-clientdiscount-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ClientNote API from Shepherd Veterinary Software — 2 operation(s) for clientnote.
  name: Shepherd Veterinary Software Client Note API
  phrasing_intents:
  - id: OpenApiClientNoteGet
    intent: Search client notes
    question: How do I find client notes mentioning a client's name?
  - id: OpenApiClientNotePost
    intent: Add a note to a client
    question: How do I add a note to a client's record?
  phrasing_ops: 2
  slug: shepherd-vet-clientnote-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ClientPatient API from Shepherd Veterinary Software — 1 operation(s) for clientpatient.
  name: Shepherd Veterinary Software Client Patient API
  phrasing_intents:
  - id: OpenApiClientPatientGet
    intent: Find client-patient pairs
    question: How do I find a client and their pet together?
  phrasing_ops: 1
  slug: shepherd-vet-clientpatient-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ClientPhone API from Shepherd Veterinary Software — 1 operation(s) for clientphone.
  name: Shepherd Veterinary Software Client Phone API
  phrasing_intents:
  - id: OpenApiClientPhoneGet
    intent: List client phone numbers
    question: How do I get the phone numbers clients have on file?
  phrasing_ops: 1
  slug: shepherd-vet-clientphone-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ClientReferralSource API from Shepherd Veterinary Software — 1 operation(s) for clientreferralsource.
  name: Shepherd Veterinary Software Client Referral Source API
  phrasing_intents:
  - id: OpenApiClientReferralSource
    intent: List client referral sources
    question: Which clinics refer clients to my practice?
  phrasing_ops: 1
  slug: shepherd-vet-clientreferralsource-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ClientType API from Shepherd Veterinary Software — 1 operation(s) for clienttype.
  name: Shepherd Veterinary Software Client Type API
  phrasing_intents:
  - id: OpenApiClientTypeGet
    intent: List client types
    question: What client types are defined for my clinic?
  phrasing_ops: 1
  slug: shepherd-vet-clienttype-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Clinic API from Shepherd Veterinary Software — 1 operation(s) for clinic.
  name: Shepherd Veterinary Software Clinic API
  phrasing_intents:
  - id: OpenApiClinicGet
    intent: Find clinics by ID or search
    question: How do I look up a clinic's details by its ID?
  phrasing_ops: 1
  slug: shepherd-vet-clinic-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ClinicUser API from Shepherd Veterinary Software — 1 operation(s) for clinicuser.
  name: Shepherd Veterinary Software Clinic User API
  phrasing_intents:
  - id: OpenApiClinicUserGet
    intent: List clinic users
    question: Which clinic users have time clock enabled?
  phrasing_ops: 1
  slug: shepherd-vet-clinicuser-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ClinicZipCodeTaxRate API from Shepherd Veterinary Software — 1 operation(s) for cliniczipcodetaxrate.
  name: Shepherd Veterinary Software Clinic Zip Code Tax Rate API
  phrasing_intents:
  - id: OpenApiClinicZipCodeTaxRateGet
    intent: Get tax rates for a clinic's zip codes
    question: What tax rate applies to a particular zip code at a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-cliniczipcodetaxrate-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Conversation API from Shepherd Veterinary Software — 1 operation(s) for conversation.
  name: Shepherd Veterinary Software Conversation API
  phrasing_intents:
  - id: OpenApiConversationGet
    intent: List client conversations
    question: Which client conversations are open or waiting on a reply?
  phrasing_ops: 1
  slug: shepherd-vet-conversation-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Country API from Shepherd Veterinary Software — 1 operation(s) for country.
  name: Shepherd Veterinary Software Country API
  phrasing_intents:
  - id: OpenApiCountryGet
    intent: Search or list countries
    question: Which countries are available in Shepherd?
  phrasing_ops: 1
  slug: shepherd-vet-country-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The DiagnosisDischargeInstruction API from Shepherd Veterinary Software — 1 operation(s) for diagnosisdischargeinstruction.
  name: Shepherd Veterinary Software Diagnosis Discharge Instruction API
  phrasing_intents:
  - id: OpenApiDiagnosisDischargeInstructionGet
    intent: Get discharge instructions for diagnoses
    question: What discharge instructions go with a given diagnosis?
  phrasing_ops: 1
  slug: shepherd-vet-diagnosisdischargeinstruction-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Group API from Shepherd Veterinary Software — 1 operation(s) for group.
  name: Shepherd Veterinary Software Group API
  phrasing_intents:
  - id: OpenApiGroupGet
    intent: List group accounts
    question: Which group accounts have a multi-site setup?
  phrasing_ops: 1
  slug: shepherd-vet-group-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The InventoryLocation API from Shepherd Veterinary Software — 1 operation(s) for inventorylocation.
  name: Shepherd Veterinary Software Inventory Location API
  phrasing_intents:
  - id: OpenApiInventoryProductLocationGet
    intent: Get inventory locations
    question: Can I look up the warehouse locations where inventory is stored?
  phrasing_ops: 1
  slug: shepherd-vet-inventorylocation-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The InventoryLocationProduct API from Shepherd Veterinary Software — 1 operation(s) for inventorylocationproduct.
  name: Shepherd Veterinary Software Inventory Location Product API
  phrasing_intents:
  - id: OpenApiInventoryProductLocationProductGet
    intent: Get inventory location product settings
    question: Which products are set up at each clinic location?
  phrasing_ops: 1
  slug: shepherd-vet-inventorylocationproduct-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The InventoryOrderingHistory API from Shepherd Veterinary Software — 3 operation(s) for inventoryorderinghistory.
  name: Shepherd Veterinary Software Inventory Ordering History API
  phrasing_intents:
  - id: OpenApiInventoryOrderingHistoryBulkExport
    intent: Export inventory ordering history in bulk
    question: How do I pull a large batch of inventory ordering history for reporting?
  - id: OpenApiInventoryOrderingHistoryGet
    intent: List inventory ordering history entries
    question: Which inventory items were ordered and received at my clinic?
  - id: OpenApiInventoryOrderingHistoryBulkResult
    intent: Check a bulk ordering history export
    question: Has my bulk ordering history export finished?
  phrasing_ops: 3
  slug: shepherd-vet-inventoryorderinghistory-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The InventoryProductSetting API from Shepherd Veterinary Software — 1 operation(s) for inventoryproductsetting.
  name: Shepherd Veterinary Software Inventory Product Setting API
  phrasing_intents:
  - id: OpenApiInventoryProductSettingGet
    intent: List inventory product settings
    question: Which inventory product settings exist for a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-inventoryproductsetting-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The InventoryStatus API from Shepherd Veterinary Software — 1 operation(s) for inventorystatus.
  name: Shepherd Veterinary Software Inventory Status API
  phrasing_intents:
  - id: OpenApiInventoryStatusGet
    intent: Get inventory status
    question: What is the status of my clinic's inventory?
  phrasing_ops: 1
  slug: shepherd-vet-inventorystatus-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The InventoryTracking API from Shepherd Veterinary Software — 1 operation(s) for inventorytracking.
  name: Shepherd Veterinary Software Inventory Tracking API
  phrasing_intents:
  - id: OpenApiInventoryTrackingGet
    intent: List inventory lots for products
    question: Which lots hold a given inventory product?
  phrasing_ops: 1
  slug: shepherd-vet-inventorytracking-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The InventoryTransactionJournal API from Shepherd Veterinary Software — 3 operation(s) for inventorytransactionjournal.
  name: Shepherd Veterinary Software Inventory Transaction Journal API
  phrasing_intents:
  - id: OpenApiInventoryTransactionJournalBulkExport
    intent: Export inventory transaction journals in bulk
    question: How do I export every inventory transaction journal for a date range?
  - id: OpenApiInventoryTransactionJournalGet
    intent: List inventory transaction journals
    question: Which inventory transactions were recorded at my clinic last month?
  - id: OpenApiInventoryTransactionJournalBulkResult
    intent: Check a bulk transaction journal export
    question: Has my bulk inventory transaction journal export finished?
  phrasing_ops: 3
  slug: shepherd-vet-inventorytransactionjournal-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The InventoryTransactionType API from Shepherd Veterinary Software — 1 operation(s) for inventorytransactiontype.
  name: Shepherd Veterinary Software Inventory Transaction Type API
  phrasing_intents:
  - id: OpenApiInventoryTransactionTypeGet
    intent: List inventory transaction types
    question: What kinds of inventory transactions can I track?
  phrasing_ops: 1
  slug: shepherd-vet-inventorytransactiontype-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The InventoryVendor API from Shepherd Veterinary Software — 1 operation(s) for inventoryvendor.
  name: Shepherd Veterinary Software Inventory Vendor API
  phrasing_intents:
  - id: OpenApiInventoryVendorGet
    intent: Search inventory vendors
    question: How do I find the medical supply vendors my clinic buys from?
  phrasing_ops: 1
  slug: shepherd-vet-inventoryvendor-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Invoice API from Shepherd Veterinary Software — 1 operation(s) for invoice.
  name: Shepherd Veterinary Software Invoice API
  phrasing_intents:
  - id: OpenApiInvoiceGet
    intent: Search invoices
    question: How do I find invoices by number or client name?
  phrasing_ops: 1
  slug: shepherd-vet-invoice-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The InvoiceItem API from Shepherd Veterinary Software — 1 operation(s) for invoiceitem.
  name: Shepherd Veterinary Software Invoice Item API
  phrasing_intents:
  - id: OpenApiInvoiceItemGet
    intent: List invoice items
    question: How do I pull the line items on a clinic's invoices?
  phrasing_ops: 1
  slug: shepherd-vet-invoiceitem-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Location API from Shepherd Veterinary Software — 1 operation(s) for location.
  name: Shepherd Veterinary Software Location API
  phrasing_intents:
  - id: OpenApiLocationGet
    intent: Find clinic locations
    question: What waiting room or exam room does a clinic have?
  phrasing_ops: 1
  slug: shepherd-vet-location-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Mentation API from Shepherd Veterinary Software — 1 operation(s) for mentation.
  name: Shepherd Veterinary Software Mentation API
  phrasing_intents:
  - id: OpenApiMentationGet
    intent: Search mentation terms
    question: How do I find mentation terms like obtunded?
  phrasing_ops: 1
  slug: shepherd-vet-mentation-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Message API from Shepherd Veterinary Software — 2 operation(s) for message.
  name: Shepherd Veterinary Software Message API
  phrasing_intents:
  - id: OpenApiMessageGet
    intent: List messages in conversations
    question: Which messages went unread by a client?
  - id: OpenApiMessagePost
    intent: Send a message to a client
    question: How do I text a client from my integration?
  phrasing_ops: 2
  slug: shepherd-vet-message-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The MessagingSettings API from Shepherd Veterinary Software — 1 operation(s) for messagingsettings.
  name: Shepherd Veterinary Software Messaging Settings API
  phrasing_intents:
  - id: OpenApiMessagingSettingsGet
    intent: Get messaging settings for clinics
    question: Is messaging enabled for a clinic's messaging settings?
  phrasing_ops: 1
  slug: shepherd-vet-messagingsettings-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The MucousMembrane API from Shepherd Veterinary Software — 1 operation(s) for mucousmembrane.
  name: Shepherd Veterinary Software Mucous Membrane API
  phrasing_intents:
  - id: OpenApiMucousMembraneGet
    intent: Search mucous membrane types
    question: How do I find mucous membrane types by name?
  phrasing_ops: 1
  slug: shepherd-vet-mucousmembrane-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The MucousMembraneHydration API from Shepherd Veterinary Software — 1 operation(s) for mucousmembranehydration.
  name: Shepherd Veterinary Software Mucous Membrane Hydration API
  phrasing_intents:
  - id: OpenApiMucousMembraneHydrationGet
    intent: Search mucous membrane hydration values
    question: Which mucous membrane hydration values exist, like dry or moist?
  phrasing_ops: 1
  slug: shepherd-vet-mucousmembranehydration-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Patient API from Shepherd Veterinary Software — 6 operation(s) for patient.
  name: Shepherd Veterinary Software Patient API
  phrasing_intents:
  - id: OpenApiPatientGet
    intent: List patients at a clinic
    question: Which pets are registered at my clinic?
  - id: OpenApiPatientAttachmentsGet
    intent: List files attached to patients
    question: What files have been uploaded for a patient?
  - id: OpenApiPatientFileGet
    intent: Get a presigned upload URL for a patient file
    question: How do I upload a photo or document for a patient?
  - id: OpenApiPatientFileWrite
    intent: Record a file uploaded to a patient
    question: How do I record a file that was uploaded to S3 for a patient?
  - id: OpenApiPatientPost
    intent: Create a patient record
    question: How do I add a new pet to the practice system?
  - id: OpenApiPatientPut
    intent: Update a patient record
    question: How do I change a pet's name or breed?
  phrasing_ops: 6
  slug: shepherd-vet-patient-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The PatientChronicCondition API from Shepherd Veterinary Software — 1 operation(s) for patientchroniccondition.
  name: Shepherd Veterinary Software Patient Chronic Condition API
  phrasing_intents:
  - id: OpenApiPatientChronicConditionGet
    intent: List a patient's chronic conditions
    question: Which chronic conditions have been diagnosed for a patient?
  phrasing_ops: 1
  slug: shepherd-vet-patientchroniccondition-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The PatientCPRStatus API from Shepherd Veterinary Software — 1 operation(s) for patientcprstatus.
  name: Shepherd Veterinary Software Patient CPR Status API
  phrasing_intents:
  - id: OpenApiPatientCPRStatusGet
    intent: Search patient CPR statuses
    question: What CPR statuses are set on my patients?
  phrasing_ops: 1
  slug: shepherd-vet-patientcprstatus-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The PatientNote API from Shepherd Veterinary Software — 4 operation(s) for patientnote.
  name: Shepherd Veterinary Software Patient Note API
  phrasing_intents:
  - id: OpenApiPatientNoteBulkExport
    intent: Export patient notes in bulk
    question: How do I pull a large batch of patient notes out of Shepherd?
  - id: OpenApiPatientNoteGet
    intent: List patient notes
    question: How do I list patient notes updated within a month?
  - id: OpenApiPatientNoteBulkResult
    intent: Check a bulk patient note export
    question: Has my bulk patient note export finished?
  - id: OpenApiPatientNotePost
    intent: Add a patient note
    question: How do I add a note to a patient's chart?
  phrasing_ops: 4
  slug: shepherd-vet-patientnote-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The PatientSex API from Shepherd Veterinary Software — 1 operation(s) for patientsex.
  name: Shepherd Veterinary Software Patient Sex API
  phrasing_intents:
  - id: OpenApiPatientSexGet
    intent: List patient sex values
    question: What patient sex values are available for animals?
  phrasing_ops: 1
  slug: shepherd-vet-patientsex-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The PatientStatus API from Shepherd Veterinary Software — 1 operation(s) for patientstatus.
  name: Shepherd Veterinary Software Patient Status API
  phrasing_intents:
  - id: OpenApiPatientStatusGet
    intent: Search patient status values
    question: How do I look up the status values a patient can have?
  phrasing_ops: 1
  slug: shepherd-vet-patientstatus-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The PatientVaccine API from Shepherd Veterinary Software — 1 operation(s) for patientvaccine.
  name: Shepherd Veterinary Software Patient Vaccine API
  phrasing_intents:
  - id: OpenApiPatientVaccineGet
    intent: List patient vaccines
    question: Which vaccines have been administered to my patients?
  phrasing_ops: 1
  slug: shepherd-vet-patientvaccine-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The PatientWeightEntry API from Shepherd Veterinary Software — 2 operation(s) for patientweightentry.
  name: Shepherd Veterinary Software Patient Weight Entry API
  phrasing_intents:
  - id: OpenApiPatientWeightEntryGet
    intent: List patient weight entries
    question: How do I pull a patient's weight history?
  - id: OpenApiCreatePatientWeightEntry
    intent: Record a patient's weight
    question: How do I record a dog's weight at a visit?
  phrasing_ops: 2
  slug: shepherd-vet-patientweightentry-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Payment API from Shepherd Veterinary Software — 1 operation(s) for payment.
  name: Shepherd Veterinary Software Payment API
  phrasing_intents:
  - id: OpenApiPaymentGet
    intent: List payments
    question: How do I see payments made at a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-payment-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The PhoneType API from Shepherd Veterinary Software — 1 operation(s) for phonetype.
  name: Shepherd Veterinary Software Phone Type API
  phrasing_intents:
  - id: OpenApiPhoneTypeGet
    intent: Search phone types
    question: How do I find the phone type called Home?
  phrasing_ops: 1
  slug: shepherd-vet-phonetype-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Prescription API from Shepherd Veterinary Software — 2 operation(s) for prescription.
  name: Shepherd Veterinary Software Prescription API
  phrasing_intents:
  - id: OpenApiPrescriptionGet
    intent: Search prescriptions
    question: Which prescriptions were written for a patient at a clinic?
  - id: OpenApiPrescriptionPost
    intent: Write a prescription
    question: How do I write a prescription for a patient?
  phrasing_ops: 2
  slug: shepherd-vet-prescription-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Product API from Shepherd Veterinary Software — 1 operation(s) for product.
  name: Shepherd Veterinary Software Product API
  phrasing_intents:
  - id: OpenApiProductGet
    intent: Search products
    question: How do I find products by name or type?
  phrasing_ops: 1
  slug: shepherd-vet-product-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ProductBundle API from Shepherd Veterinary Software — 1 operation(s) for productbundle.
  name: Shepherd Veterinary Software Product Bundle API
  phrasing_intents:
  - id: OpenApiProductBundleGet
    intent: List product bundles
    question: Which product bundles are available for my clinic?
  phrasing_ops: 1
  slug: shepherd-vet-productbundle-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ProductBundleItem API from Shepherd Veterinary Software — 1 operation(s) for productbundleitem.
  name: Shepherd Veterinary Software Product Bundle Item API
  phrasing_intents:
  - id: OpenApiProductBundleItemGet
    intent: List product bundle items
    question: Which products are in a product bundle?
  phrasing_ops: 1
  slug: shepherd-vet-productbundleitem-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ProductTaxRate API from Shepherd Veterinary Software — 1 operation(s) for producttaxrate.
  name: Shepherd Veterinary Software Product Tax Rate API
  phrasing_intents:
  - id: OpenApiProductTaxRateGet
    intent: List product tax rates
    question: What tax rates are set up for products at my clinic?
  phrasing_ops: 1
  slug: shepherd-vet-producttaxrate-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ProductTaxRateProduct API from Shepherd Veterinary Software — 1 operation(s) for producttaxrateproduct.
  name: Shepherd Veterinary Software Product Tax Rate Product API
  phrasing_intents:
  - id: OpenApiProductTaxRateProuctGet
    intent: Get product tax rates
    question: Which tax rate applies to a product in a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-producttaxrateproduct-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Provider API from Shepherd Veterinary Software — 1 operation(s) for provider.
  name: Shepherd Veterinary Software Provider API
  phrasing_intents:
  - id: OpenApiProviderGet
    intent: List veterinarians and providers
    question: Which veterinarians and providers are set up in Shepherd?
  phrasing_ops: 1
  slug: shepherd-vet-provider-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ProviderAvailability API from Shepherd Veterinary Software — 2 operation(s) for provideravailability.
  name: Shepherd Veterinary Software Provider Availability API
  phrasing_intents:
  - id: OpenApiProviderAvailabilityGet
    intent: List provider availability blocks
    question: Which provider availability blocks are set up for a clinic?
  - id: ProviderGetAvailabilityTimeslots
    intent: Get free timeslots in a date range
    question: What free timeslots are available for a provider in a date range?
  phrasing_ops: 2
  slug: shepherd-vet-provideravailability-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ProviderScheduleTemplate API from Shepherd Veterinary Software — 1 operation(s) for providerscheduletemplate.
  name: Shepherd Veterinary Software Provider Schedule Template API
  phrasing_intents:
  - id: ProviderScheduleTemplateGet
    intent: List provider schedule templates
    question: Which provider schedule templates are set up for my clinic?
  phrasing_ops: 1
  slug: shepherd-vet-providerscheduletemplate-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The RateLimit API from Shepherd Veterinary Software — 1 operation(s) for ratelimit.
  name: Shepherd Veterinary Software Rate Limit API
  phrasing_intents:
  - id: OpenApiRateLimitGet
    intent: Check remaining API request limits
    question: How many API requests do I have left this hour and this minute?
  phrasing_ops: 1
  slug: shepherd-vet-ratelimit-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ReferralSource API from Shepherd Veterinary Software — 2 operation(s) for referralsource.
  name: Shepherd Veterinary Software Referral Source API
  phrasing_intents:
  - id: OpenApiReferralSourceGet
    intent: Search referral sources
    question: How do I find the vet clinics I refer to?
  - id: OpenApiReferralSourcePost
    intent: Create a referral source
    question: How do I add a new referral source for a clinic?
  phrasing_ops: 2
  slug: shepherd-vet-referralsource-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Refill API from Shepherd Veterinary Software — 1 operation(s) for refill.
  name: Shepherd Veterinary Software Refill API
  phrasing_intents:
  - id: OpenApiRefillGet
    intent: List medication refill requests
    question: Which prescriptions are waiting for a refill at my clinic?
  phrasing_ops: 1
  slug: shepherd-vet-refill-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Reminder API from Shepherd Veterinary Software — 1 operation(s) for reminder.
  name: Shepherd Veterinary Software Reminder API
  phrasing_intents:
  - id: OpenApiReminderGet
    intent: List client reminders
    question: Which reminders are due for my clients?
  phrasing_ops: 1
  slug: shepherd-vet-reminder-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ReminderNotification API from Shepherd Veterinary Software — 1 operation(s) for remindernotification.
  name: Shepherd Veterinary Software Reminder Notification API
  phrasing_intents:
  - id: OpenApiReminderNotificationGet
    intent: List reminder notifications
    question: What reminders are scheduled for a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-remindernotification-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ReminderNotificationSetting API from Shepherd Veterinary Software — 1 operation(s) for remindernotificationsetting.
  name: Shepherd Veterinary Software Reminder Notification Setting API
  phrasing_intents:
  - id: OpenApiReminderNotificationSettingGet
    intent: List reminder notification settings
    question: Which reminder settings are configured for my clinic?
  phrasing_ops: 1
  slug: shepherd-vet-remindernotificationsetting-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ReminderSetting API from Shepherd Veterinary Software — 1 operation(s) for remindersetting.
  name: Shepherd Veterinary Software Reminder Setting API
  phrasing_intents:
  - id: OpenApiReminderSettingGet
    intent: List reminder settings
    question: Which reminder settings are configured for my clinic?
  phrasing_ops: 1
  slug: shepherd-vet-remindersetting-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Report API from Shepherd Veterinary Software — 2 operation(s) for report.
  name: Shepherd Veterinary Software Report API
  phrasing_intents:
  - id: OpenApiReportAccountsReceivableReportGet
    intent: Run an accounts receivable report
    question: How do I see all unpaid invoices for a clinic up to a date?
  - id: OpenApiReportRevenueAndCostOverviewReportGet
    intent: Run a revenue and cost overview report
    question: How do I see revenue and cost for a date range?
  phrasing_ops: 2
  slug: shepherd-vet-report-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Role API from Shepherd Veterinary Software — 1 operation(s) for role.
  name: Shepherd Veterinary Software Role API
  phrasing_intents:
  - id: OpenApiRoleGet
    intent: Search API roles
    question: What roles are defined for my integration?
  phrasing_ops: 1
  slug: shepherd-vet-role-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ScheduleTemplate API from Shepherd Veterinary Software — 1 operation(s) for scheduletemplate.
  name: Shepherd Veterinary Software Schedule Template API
  phrasing_intents:
  - id: OpenApiScheduleTemplateGetBySearchCriteria
    intent: Search schedule templates
    question: How do I find the schedule templates a clinic uses for booking?
  phrasing_ops: 1
  slug: shepherd-vet-scheduletemplate-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The ScheduleTemplateAppointment API from Shepherd Veterinary Software — 1 operation(s) for scheduletemplateappointment.
  name: Shepherd Veterinary Software Schedule Template Appointment API
  phrasing_intents:
  - id: ScheduleTemplateAppointmentGetBySearchCriteria
    intent: Search schedule template appointments
    question: Which schedule template appointments are available for a given date range?
  phrasing_ops: 1
  slug: shepherd-vet-scheduletemplateappointment-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SmsTemplate API from Shepherd Veterinary Software — 1 operation(s) for smstemplate.
  name: Shepherd Veterinary Software Sms Template API
  phrasing_intents:
  - id: OpenApiSmsTemplateGet
    intent: List SMS templates
    question: What SMS templates are available for my clinic?
  phrasing_ops: 1
  slug: shepherd-vet-smstemplate-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SnomedDesignationType API from Shepherd Veterinary Software — 1 operation(s) for snomeddesignationtype.
  name: Shepherd Veterinary Software Snomed Designation Type API
  phrasing_intents:
  - id: OpenApiSnomedDesignationTypeGet
    intent: Look up SNOMED CT designation types
    question: What SNOMED CT designation types are available for a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-snomeddesignationtype-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SnomedDiagnosis API from Shepherd Veterinary Software — 1 operation(s) for snomeddiagnosis.
  name: Shepherd Veterinary Software Snomed Diagnosis API
  phrasing_intents:
  - id: OpenApiSnomedDiagnosisGet
    intent: Look up SNOMED CT diagnosis concepts
    question: How do I find SNOMED CT diagnosis concepts for a subset of SNOMED IDs?
  phrasing_ops: 1
  slug: shepherd-vet-snomeddiagnosis-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SnomedDiagnosisDescription API from Shepherd Veterinary Software — 1 operation(s) for snomeddiagnosisdescription.
  name: Shepherd Veterinary Software Snomed Diagnosis Description API
  phrasing_intents:
  - id: Pav2OpenApiSnomedDiagnosisDescriptionGet
    intent: Get SNOMED diagnosis descriptions
    question: What does a SNOMED diagnosis code mean for a discharge diagnosis?
  phrasing_ops: 1
  slug: shepherd-vet-snomeddiagnosisdescription-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SnomedSubsetType API from Shepherd Veterinary Software — 1 operation(s) for snomedsubsettype.
  name: Shepherd Veterinary Software Snomed Subset Type API
  phrasing_intents:
  - id: OpenApiSnomedSubsetTypeGet
    intent: List SNOMED subset types
    question: Which SNOMED subset types are available for a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-snomedsubsettype-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Soap API from Shepherd Veterinary Software — 1 operation(s) for soap.
  name: Shepherd Veterinary Software Soap API
  phrasing_intents:
  - id: OpenApiSoapGet
    intent: Search SOAP notes
    question: How do I find SOAP notes for a patient?
  phrasing_ops: 1
  slug: shepherd-vet-soap-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapAssessment API from Shepherd Veterinary Software — 1 operation(s) for soapassessment.
  name: Shepherd Veterinary Software Soap Assessment API
  phrasing_intents:
  - id: OpenApiSoapAssessmentGet
    intent: Search SOAP assessments
    question: How do I find SOAP assessments written for a patient?
  phrasing_ops: 1
  slug: shepherd-vet-soapassessment-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapAssessmentDiagnosisDescription API from Shepherd Veterinary Software — 1 operation(s) for soapassessmentdiagnosisdescription.
  name: Shepherd Veterinary Software Soap Assessment Diagnosis Description API
  phrasing_intents:
  - id: OpenApiSoapAssessmentDiagnosisDescriptionGet
    intent: List SOAP assessment diagnosis descriptions
    question: Which problem, diagnosis and chronic condition descriptions are in a patient's SOAP notes?
  phrasing_ops: 1
  slug: shepherd-vet-soapassessmentdiagnosisdescription-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapAssessmentDocument API from Shepherd Veterinary Software — 2 operation(s) for soapassessmentdocument.
  name: Shepherd Veterinary Software Soap Assessment Document API
  phrasing_intents:
  - id: OpenApiSoapAssessmentDocumentFileGet
    intent: Get a presigned upload URL for a SOAP assessment document
    question: How do I upload a consent form to a SOAP assessment?
  - id: OpenApiSoapAssessmentDocumentWrite
    intent: Record an uploaded SOAP assessment file
    question: How do I tell Shepherd the file was uploaded to S3?
  phrasing_ops: 2
  slug: shepherd-vet-soapassessmentdocument-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapAssessmentNotes API from Shepherd Veterinary Software — 1 operation(s) for soapassessmentnotes.
  name: Shepherd Veterinary Software Soap Assessment Notes API
  phrasing_intents:
  - id: OpenApiSoapAssessmentNotesGet
    intent: List SOAP assessment notes
    question: How do I pull SOAP assessment notes from a patient's chart?
  phrasing_ops: 1
  slug: shepherd-vet-soapassessmentnotes-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapDischargeInstruction API from Shepherd Veterinary Software — 1 operation(s) for soapdischargeinstruction.
  name: Shepherd Veterinary Software Soap Discharge Instruction API
  phrasing_intents:
  - id: OpenApiSoapDischargeInstructionGet
    intent: Search SOAP discharge instructions
    question: Can I search discharge instructions by diagnosis or product?
  phrasing_ops: 1
  slug: shepherd-vet-soapdischargeinstruction-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapImaging API from Shepherd Veterinary Software — 2 operation(s) for soapimaging.
  name: Shepherd Veterinary Software Soap Imaging API
  phrasing_intents:
  - id: OpenApiSoapImagingFileGet
    intent: Get a presigned URL to upload an imaging file
    question: How do I upload an X-ray or ultrasound image for a patient?
  - id: OpenApisoapimagingwrite
    intent: Record an uploaded imaging file
    question: How do I record an image file after uploading it to S3?
  phrasing_ops: 2
  slug: shepherd-vet-soapimaging-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapImagingNotes API from Shepherd Veterinary Software — 1 operation(s) for soapimagingnotes.
  name: Shepherd Veterinary Software Soap Imaging Notes API
  phrasing_intents:
  - id: SoapAssessmentNotePost
    intent: Add an imaging SOAP note
    question: How do I add an imaging note to a patient's SOAP chart?
  phrasing_ops: 1
  slug: shepherd-vet-soapimagingnotes-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapPhysicalExam API from Shepherd Veterinary Software — 1 operation(s) for soapphysicalexam.
  name: Shepherd Veterinary Software Soap Physical Exam API
  phrasing_intents:
  - id: OpenApiPhysicalExamGet
    intent: List SOAP physical exams
    question: How do I pull the SOAP physical exams a vet took on a patient?
  phrasing_ops: 1
  slug: shepherd-vet-soapphysicalexam-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapPlan API from Shepherd Veterinary Software — 4 operation(s) for soapplan.
  name: Shepherd Veterinary Software Soap Plan API
  phrasing_intents:
  - id: OpenApiSoapPlanRecommendationGet
    intent: Get SOAP plan recommendations
    question: What medication does the SOAP plan recommend for a patient?
  - id: OpenApiSoapPlanNoteGet
    intent: Get SOAP plan notes
    question: What notes are on a SOAP plan?
  - id: OpenApiSoapPlanTreatmentGet
    intent: Get SOAP treatment plans
    question: What treatments are on a SOAP plan?
  - id: OpenApiSoapPlanTreatmentNoteGet
    intent: Get SOAP treatment notes
    question: What notes are on a SOAP treatment?
  phrasing_ops: 4
  slug: shepherd-vet-soapplan-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapSubjective API from Shepherd Veterinary Software — 1 operation(s) for soapsubjective.
  name: Shepherd Veterinary Software Soap Subjective API
  phrasing_intents:
  - id: OpenApiSoapSubjectiveGet
    intent: Search SOAP subjective notes
    question: Can I find SOAP notes written for a particular patient?
  phrasing_ops: 1
  slug: shepherd-vet-soapsubjective-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The SoapVitalEntry API from Shepherd Veterinary Software — 2 operation(s) for soapvitalentry.
  name: Shepherd Veterinary Software Soap Vital Entry API
  phrasing_intents:
  - id: OpenApiSoapVitalEntryGet
    intent: List SOAP vital signs entries
    question: How do I pull the vitals a vet recorded in a SOAP note?
  - id: OpenApiSoapVitalEntryPost
    intent: Record a vitals entry
    question: How do I record a cat's temperature and pulse from a SOAP objective?
  phrasing_ops: 2
  slug: shepherd-vet-soapvitalentry-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Species API from Shepherd Veterinary Software — 1 operation(s) for species.
  name: Shepherd Veterinary Software Species API
  phrasing_intents:
  - id: OpenApiSpeciesGet
    intent: List species available in a clinic
    question: Which animal species are available to a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-species-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The TaskEntry API from Shepherd Veterinary Software — 3 operation(s) for taskentry.
  name: Shepherd Veterinary Software Task Entry API
  phrasing_intents:
  - id: TaskEntryGetBySearchCriteria
    intent: Search task entries
    question: How do I find overdue tasks for a client?
  - id: TaskEntryPost
    intent: Create a task entry
    question: How do I assign a follow-up task to a team?
  - id: TaskEntryPut
    intent: Update a task entry
    question: How do I move a task to a different team?
  phrasing_ops: 3
  slug: shepherd-vet-taskentry-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The TaskEntryPriorityStatus API from Shepherd Veterinary Software — 1 operation(s) for taskentryprioritystatus.
  name: Shepherd Veterinary Software Task Entry Priority Status API
  phrasing_intents:
  - id: OpenApiTaskEntryPriorityStatusGet
    intent: List task entry priority statuses
    question: What priority statuses can I set on task entries?
  phrasing_ops: 1
  slug: shepherd-vet-taskentryprioritystatus-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The TaskNote API from Shepherd Veterinary Software — 3 operation(s) for tasknote.
  name: Shepherd Veterinary Software Task Note API
  phrasing_intents:
  - id: TaskNoteGetBySearchCriteria
    intent: Search task notes
    question: How do I find task notes written by a specific user?
  - id: TaskNotePost
    intent: Add a note to a task
    question: How do I add a note to a task entry?
  - id: TaskNotePut
    intent: Edit a task note
    question: How do I edit an existing task note?
  phrasing_ops: 3
  slug: shepherd-vet-tasknote-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The TaxRateType API from Shepherd Veterinary Software — 1 operation(s) for taxratetype.
  name: Shepherd Veterinary Software Tax Rate Type API
  phrasing_intents:
  - id: OpenApiTaxRateTypeGet
    intent: List tax rate types
    question: What tax rate types are available for a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-taxratetype-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Team API from Shepherd Veterinary Software — 1 operation(s) for team.
  name: Shepherd Veterinary Software Team API
  phrasing_intents:
  - id: TeamGetBySearchCriteria
    intent: Search teams
    question: How do I find teams created within a date range?
  phrasing_ops: 1
  slug: shepherd-vet-team-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The TemperatureLocation API from Shepherd Veterinary Software — 1 operation(s) for temperaturelocation.
  name: Shepherd Veterinary Software Temperature Location API
  phrasing_intents:
  - id: OpenApiTemperatureLocationGet
    intent: List temperature location records
    question: Which body temperature locations have been added at a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-temperaturelocation-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The TemperatureUnit API from Shepherd Veterinary Software — 1 operation(s) for temperatureunit.
  name: Shepherd Veterinary Software Temperature Unit API
  phrasing_intents:
  - id: OpenApiTemperatureUnitGet
    intent: List temperature units
    question: What temperature units are configured for a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-temperatureunit-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The TimeUnit API from Shepherd Veterinary Software — 1 operation(s) for timeunit.
  name: Shepherd Veterinary Software Time Unit API
  phrasing_intents:
  - id: OpenApiTimeUnitGet
    intent: List time units
    question: What time units are available for scheduling?
  phrasing_ops: 1
  slug: shepherd-vet-timeunit-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The UomUnit API from Shepherd Veterinary Software — 1 operation(s) for uomunit.
  name: Shepherd Veterinary Software Uom Unit API
  phrasing_intents:
  - id: OpenApiUomUnitGet
    intent: Search units of measure
    question: How do I find the unit of measure for milliliters?
  phrasing_ops: 1
  slug: shepherd-vet-uomunit-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The User API from Shepherd Veterinary Software — 1 operation(s) for user.
  name: Shepherd Veterinary Software User API
  phrasing_intents:
  - id: OpenApiUserGet
    intent: List users at a clinic
    question: Which users are set up at a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-user-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The WeightUnit API from Shepherd Veterinary Software — 1 operation(s) for weightunit.
  name: Shepherd Veterinary Software Weight Unit API
  phrasing_intents:
  - id: OpenApiWeightUnitGet
    intent: Search weight units
    question: How do I find the weight unit for grams?
  phrasing_ops: 1
  slug: shepherd-vet-weightunit-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Client Info API from Shepherd Veterinary Software — 1 operation(s) for client info.
  name: Shepherd Veterinary Software Client Info API
  phrasing_intents:
  - id: OpenApiClientInfoGet
    intent: Look up client info for a clinic
    question: How do I get the client information for a clinic?
  phrasing_ops: 1
  slug: shepherd-vet-client-info-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Email Template API from Shepherd Veterinary Software — 1 operation(s) for email template.
  name: Shepherd Veterinary Software Email Template API
  phrasing_intents:
  - id: OpenApiEmailTemplateGet
    intent: List email templates
    question: Which email templates are available for my clinic?
  phrasing_ops: 1
  slug: shepherd-vet-email-template-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Payment Method API from Shepherd Veterinary Software — 1 operation(s) for payment method.
  name: Shepherd Veterinary Software Payment Method API
  phrasing_intents:
  - id: OpenApiPaymentMethodGet
    intent: Search payment methods
    question: Which card types are set up as payment methods at my clinics?
  phrasing_ops: 1
  slug: shepherd-vet-payment-method-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Payment Status API from Shepherd Veterinary Software — 1 operation(s) for payment status.
  name: Shepherd Veterinary Software Payment Status API
  phrasing_intents:
  - id: OpenApiPaymentStatusGet
    intent: Search payment statuses
    question: Which payments were refunded last month?
  phrasing_ops: 1
  slug: shepherd-vet-payment-status-api
- baseURL: https://open-api.shepherd.vet
  baseurl_source: declared
  description: The Product Category API from Shepherd Veterinary Software — 1 operation(s) for product category.
  name: Shepherd Veterinary Software Product Category API
  phrasing_intents:
  - id: OpenApiProductCategoryGet
    intent: Search product categories
    question: How do I find product categories matching a name?
  phrasing_ops: 1
  slug: shepherd-vet-product-category-api
artifact_total: 173
common:
- group: other
  href: https://artifacts.apis.io/shepherd-vet/capabilities/shepherd-vet-capability-edges.yml
  title: Shepherd Veterinary Software Business Capability Map
  type: CapabilityMap
  url: capabilities/shepherd-vet-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/shepherd-vet/json-ld/shepherd-vet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shepherd-vet-context.jsonld
- group: auth
  href: https://artifacts.apis.io/shepherd-vet/well-known/shepherd-vet-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shepherd-vet-status-security.txt
- group: agent
  href: https://artifacts.apis.io/shepherd-vet/agentic-access/shepherd-vet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shepherd-vet-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shepherd-vet/rate-limits/shepherd-vet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shepherd-vet-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/shepherd-vet/rules/shepherd-vet-rules.yml
  title: ''
  type: Spectral
  url: rules/shepherd-vet-rules.yml
- group: design
  href: https://artifacts.apis.io/shepherd-vet/vocabulary/shepherd-vet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shepherd-vet-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shepherd-vet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shepherd-vet/data-model/shepherd-vet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shepherd-vet-data-model.yml
- group: design
  href: https://artifacts.apis.io/shepherd-vet/conventions/shepherd-vet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shepherd-vet-conventions.yml
- group: start
  href: https://artifacts.apis.io/shepherd-vet/sandbox/shepherd-vet-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shepherd-vet-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/shepherd-vet/authentication/shepherd-vet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shepherd-vet-authentication.yml
- group: design
  href: https://artifacts.apis.io/shepherd-vet/errors/shepherd-vet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shepherd-vet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shepherd-vet/conformance/shepherd-vet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shepherd-vet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shepherd-vet/llms/shepherd-vet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shepherd-vet-llms.txt
- group: auth
  href: https://artifacts.apis.io/shepherd-vet/well-known/shepherd-vet-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shepherd-vet-help-security.txt
- group: agent
  href: https://artifacts.apis.io/shepherd-vet/well-known/shepherd-vet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shepherd-vet-well-known.yml
- group: other
  href: https://artifacts.apis.io/shepherd-vet/hosts/shepherd-vet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shepherd-vet-hosts.yml
- group: other
  href: https://artifacts.apis.io/shepherd-vet/vendors/shepherd-vet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shepherd-vet-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shepherd.vet/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shepherd.vet/Pricing
- group: auth
  href: https://artifacts.apis.io/shepherd-vet/security/shepherd-vet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shepherd-vet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shepherd.vet/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.shepherd.vet/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.shepherd.vet/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.shepherd.vet/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.shepherd.vet/getting-started/introduction/
- group: operate
  title: ''
  type: Support
  url: https://help.shepherd.vet/
- group: company
  title: ''
  type: Blog
  url: https://developer.shepherd.vet/blog/
created: '2026-10-28'
description: Shepherd Veterinary Software provides cloud-based veterinary practice management solutions, offering an intuitive SOAP medical record workflow, effortless inventory tracking, and invoice automation. The platform streamlines clinic operations, enabling veterinarians to focus on care while the software handles appointments, patient records, billing, and payments through a modern REST API.
image: https://developer.shepherd.vet/og.png
json_schemas:
- name: OpenApiAppointmentCancellationReasonController.AppointmentCancellationReasonFilter
  property_count: 12
  slug: shepherd-vet-open-api-appointment-cancellation-reason-controller-appointment-cancellation-reason-filter
- name: OpenApiAppointmentController.AppointmentFilterModel
  property_count: 22
  slug: shepherd-vet-open-api-appointment-controller-appointment-filter-model
- name: OpenApiAppointmentController.AppointmentUpdateModel
  property_count: 12
  slug: shepherd-vet-open-api-appointment-controller-appointment-update-model
- name: OpenApiAppointmentController.AppointmentWriteModel
  property_count: 13
  slug: shepherd-vet-open-api-appointment-controller-appointment-write-model
- name: OpenApiAppointmentNoteController.AppointmentNoteWriteModel
  property_count: 2
  slug: shepherd-vet-open-api-appointment-note-controller-appointment-note-write-model
- name: OpenApiAppointmentPatientController.AppointmentPatientFilterModel
  property_count: 16
  slug: shepherd-vet-open-api-appointment-patient-controller-appointment-patient-filter-model
- name: OpenApiAppointmentStatusController.AppointmentStatusFilterModel
  property_count: 11
  slug: shepherd-vet-open-api-appointment-status-controller-appointment-status-filter-model
- name: OpenApiAppointmentTypeController.AppointmentTypeFilterModel
  property_count: 12
  slug: shepherd-vet-open-api-appointment-type-controller-appointment-type-filter-model
- name: OpenApiAttitudeController.AttitudeFilterModel
  property_count: 11
  slug: shepherd-vet-open-api-attitude-controller-attitude-filter-model
- name: OpenApiBreedController.BreedFilterModel
  property_count: 16
  slug: shepherd-vet-open-api-breed-controller-breed-filter-model
- name: OpenApiCapillaryRefillTimeController.CapillaryRefillTimeFilterModel
  property_count: 11
  slug: shepherd-vet-open-api-capillary-refill-time-controller-capillary-refill-time-filter-model
- name: OpenApiClientBalanceController.ClientBalanceFilterModel
  property_count: 11
  slug: shepherd-vet-open-api-client-balance-controller-client-balance-filter-model
- name: OpenApiClientBalanceController.ClientClinicBalanceFilterModel
  property_count: 13
  slug: shepherd-vet-open-api-client-balance-controller-client-clinic-balance-filter-model
- name: OpenApiClientBalanceController.ClientClinicCreditBalanceAgingFilterModel
  property_count: 5
  slug: shepherd-vet-open-api-client-balance-controller-client-clinic-credit-balance-aging-filter-model
- name: OpenApiClientBalanceController.ClientClinicOutstandingBalanceAgingFilterModel
  property_count: 4
  slug: shepherd-vet-open-api-client-balance-controller-client-clinic-outstanding-balance-aging-filter-model
- name: OpenApiClientCoOwnerController.ClientCoOwnerFilterModel
  property_count: 14
  slug: shepherd-vet-open-api-client-co-owner-controller-client-co-owner-filter-model
- name: OpenApiClientController.ClientFilterModel
  property_count: 28
  slug: shepherd-vet-open-api-client-controller-client-filter-model
- name: OpenApiClientController.Client
  property_count: 39
  slug: shepherd-vet-open-api-client-controller-client
- name: OpenApiClientController.ClientUpdateModel
  property_count: 24
  slug: shepherd-vet-open-api-client-controller-client-update-model
- name: OpenApiClientController.ClientWriteModel
  property_count: 22
  slug: shepherd-vet-open-api-client-controller-client-write-model
- name: OpenApiClientDiscountController.ClientDiscountFilterModel
  property_count: 13
  slug: shepherd-vet-open-api-client-discount-controller-client-discount-filter-model
- name: OpenApiClientNoteController.ClientNoteFilterModel
  property_count: 13
  slug: shepherd-vet-open-api-client-note-controller-client-note-filter-model
- name: OpenApiClientNoteController.ClientNoteWriteModel
  property_count: 2
  slug: shepherd-vet-open-api-client-note-controller-client-note-write-model
- name: OpenApiClientPatientController.ClientPatientFilterModel
  property_count: 14
  slug: shepherd-vet-open-api-client-patient-controller-client-patient-filter-model
- name: OpenApiClientPhoneController.ClientPhoneFilterModel
  property_count: 12
  slug: shepherd-vet-open-api-client-phone-controller-client-phone-filter-model
- name: OpenApiClientReferralSourceController.ClientReferralSourceFilterModel
  property_count: 13
  slug: shepherd-vet-open-api-client-referral-source-controller-client-referral-source-filter-model
- name: OpenApiClientTypeController.ClientTypeFilterModel
  property_count: 11
  slug: shepherd-vet-open-api-client-type-controller-client-type-filter-model
- name: OpenApiClinicController.ClinicFilterModel
  property_count: 12
  slug: shepherd-vet-open-api-clinic-controller-clinic-filter-model
- name: OpenApiClinicUserController.ClinicUserFilterModel
  property_count: 11
  slug: shepherd-vet-open-api-clinic-user-controller-clinic-user-filter-model
- name: OpenApiClinicZipCodeTaxRateController.ClinicZipCodeTaxRateFilterModel
  property_count: 11
  slug: shepherd-vet-open-api-clinic-zip-code-tax-rate-controller-clinic-zip-code-tax-rate-filter-model
- name: OpenApiConversationController.ConversationFilterModel
  property_count: 17
  slug: shepherd-vet-open-api-conversation-controller-conversation-filter-model
- name: OpenApiCountryController.CountryFilterModel
  property_count: 11
  slug: shepherd-vet-open-api-country-controller-country-filter-model
- name: OpenApiDiagnosisDischargeInstructionController.DiagnosisDischargeInstructionFilterModel
  property_count: 12
  slug: shepherd-vet-open-api-diagnosis-discharge-instruction-controller-diagnosis-discharge-instruction-filter-model
- name: OpenApiGroupController.GroupFilterModel
  property_count: 13
  slug: shepherd-vet-open-api-group-controller-group-filter-model
- name: RESTCollectionModelBase_OpenApiAppointmentCancellationReasonController.AppointmentCancellationReason
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-appointment-cancellation-reason-controller-appointment-cancellation-reason
- name: RESTCollectionModelBase_OpenApiAppointmentController.Appointment
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-appointment-controller-appointment
- name: RESTCollectionModelBase_OpenApiAppointmentNoteController.AppointmentNote
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-appointment-note-controller-appointment-note
- name: RESTCollectionModelBase_OpenApiAppointmentPatientController.AppointmentPatient
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-appointment-patient-controller-appointment-patient
- name: RESTCollectionModelBase_OpenApiAppointmentStatusController.AppointmentStatus
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-appointment-status-controller-appointment-status
- name: RESTCollectionModelBase_OpenApiAppointmentTypeController.AppointmentType
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-appointment-type-controller-appointment-type
- name: RESTCollectionModelBase_OpenApiAttitudeController.Attitude
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-attitude-controller-attitude
- name: RESTCollectionModelBase_OpenApiBreedController.Breed
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-breed-controller-breed
- name: RESTCollectionModelBase_OpenApiCapillaryRefillTimeController.CapillaryRefillTime
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-capillary-refill-time-controller-capillary-refill-time
- name: RESTCollectionModelBase_OpenApiClientBalanceController.ClientClinicCreditBalanceAging
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-client-balance-controller-client-clinic-credit-balance-aging
- name: RESTCollectionModelBase_OpenApiClientBalanceController.ClientClinicOutstandingBalanceAging
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-client-balance-controller-client-clinic-outstanding-balance-aging
- name: RESTCollectionModelBase_OpenApiClientCoOwnerController.ClientCoOwner
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-client-co-owner-controller-client-co-owner
- name: RESTCollectionModelBase_OpenApiClientController.Client
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-client-controller-client
- name: RESTCollectionModelBase_OpenApiClientDiscountController.ClientDiscount
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-client-discount-controller-client-discount
- name: RESTCollectionModelBase_OpenApiClientNoteController.ClientNote
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-client-note-controller-client-note
- name: RESTCollectionModelBase_OpenApiClientPatientController.ClientPatient
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-client-patient-controller-client-patient
- name: RESTCollectionModelBase_OpenApiClientPhoneController.ClientPhone
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-client-phone-controller-client-phone
- name: RESTCollectionModelBase_OpenApiClientReferralSourceController.ClientReferralSource
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-client-referral-source-controller-client-referral-source
- name: RESTCollectionModelBase_OpenApiClientTypeController.ClientType
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-client-type-controller-client-type
- name: RESTCollectionModelBase_OpenApiClinicController.Clinic
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-clinic-controller-clinic
- name: RESTCollectionModelBase_OpenApiClinicUserController.ClinicUser
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-clinic-user-controller-clinic-user
- name: RESTCollectionModelBase_OpenApiClinicZipCodeTaxRateController.ClinicZipCodeTaxRate
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-clinic-zip-code-tax-rate-controller-clinic-zip-code-tax-rate
- name: RESTCollectionModelBase_OpenApiConversationController.Conversation
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-conversation-controller-conversation
- name: RESTCollectionModelBase_OpenApiCountryController.Country
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-country-controller-country
- name: RESTCollectionModelBase_OpenApiDiagnosisDischargeInstructionController.DiagnosisDischargeInstruction
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-diagnosis-discharge-instruction-controller-diagnosis-discharge-instruction
- name: RESTCollectionModelBase_OpenApiGroupController.Group
  property_count: 7
  slug: shepherd-vet-restcollection-model-base-open-api-group-controller-group
jsonld:
- class_count: 120
  name: Shepherd Vet Context
  property_count: 237
  slug: shepherd-vet-context
layout: provider
modified: '2026-10-28'
name: Shepherd Veterinary Software
nav: Providers
network: true
overview: 'Shepherd Veterinary Software publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 106 APIs, including Appointment API, Appointment Cancellation Reason API, Appointment Note API, and 103 more. Tagged areas include Veterinary, Software, Cloud, and Practice Management.


  The Shepherd Veterinary Software catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shepherd Veterinary Software''s developer surface includes sandbox, authentication, pricing, documentation, API reference, getting-started guide, support, and 22 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 2
  name: Shepherd Veterinary Software Rate Limits
  slug: shepherd-vet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Shepherd Veterinary Software API Rules
  rule_count: 57
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 15
  slug: shepherd-vet-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.3
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 62.0
    developer_ergonomics: 69.1
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 106
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shepherd-vet/shepherd-vet-2026-11-03T143116.png
security:
- kind: authentication
  name: Shepherd Veterinary Software Authentication
  slug: shepherd-vet-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Shepherd Veterinary Software Domain Security
  slug: shepherd-vet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: shepherd-vet-agent-skill
  slug: shepherd-vet-agent-skill
  url: https://artifacts.apis.io/shepherd-vet/skills/shepherd-vet-agent-skill.md
slug: shepherd-vet
tags:
- Veterinary
- Software
- Cloud
- Practice Management
website: https://shepherd.vet/
---
