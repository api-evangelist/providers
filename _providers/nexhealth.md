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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: NexHealth Agentic Access
  operation_count: 88
  slug: nexhealth-agentic-access
  summary_line: 88 operations · 22 acting
api_count: 1
apis:
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Adjustment types used to create adjustment
  name: NexHealth Adjustment Types API
  phrasing_intents:
  - id: getAdjustmentTypes
    intent: List adjustment types
    question: What adjustment types are configured for a location?
  - id: getAdjustmentTypesId
    intent: Get one adjustment type
    question: How do I retrieve a single patient adjustment type by ID?
  phrasing_ops: 2
  slug: nexhealth-adjustment-types-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Adjustments resources
  name: NexHealth Adjustments API
  phrasing_intents:
  - id: getAdjustments
    intent: List ledger adjustments
    question: How do I see the adjustments made to a patient's ledger?
  - id: postAdjustments
    intent: Record a ledger adjustment
    question: How do I record an adjustment in the health record system?
  - id: getAdjustmentsId
    intent: View a ledger adjustment
    question: How do I look up one ledger adjustment by id?
  phrasing_ops: 3
  slug: nexhealth-adjustments-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Defines booking parameters for services offerred by the practice
  name: NexHealth Appointment Types API
  phrasing_intents:
  - id: getAppointmentTypes
    intent: List appointment types
    question: What appointment types are available for booking?
  - id: postAppointmentTypes
    intent: Create an appointment type
    question: How do I add a new appointment type?
  - id: patchAppointmentTypesId
    intent: Edit an appointment type
    question: How do I change an existing appointment type?
  - id: getAppointmentTypesId
    intent: View an appointment type
    question: What are the details of one appointment type?
  - id: deleteAppointmentTypesId
    intent: Delete an appointment type
    question: How do I remove an appointment type?
  - id: getAppointmentTypesIdAppointmentDescriptors
    intent: List an appointment type's descriptors
    question: What descriptors belong to an appointment type?
  phrasing_ops: 6
  slug: nexhealth-appointment-types-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A booking on the Practice's calendar
  name: NexHealth Appointments API
  phrasing_intents:
  - id: getAppointmentsId
    intent: View an appointment
    question: Can I see the details of one appointment?
  - id: patchAppointmentsId
    intent: Edit an appointment
    question: How do I change an appointment's time or provider?
  - id: getAppointmentsIdAppointmentDescriptors
    intent: View an appointment's descriptors
    question: What descriptors are attached to an appointment?
  - id: getAppointments
    intent: List appointments
    question: Which appointments are scheduled between two dates?
  - id: postAppointments
    intent: Create an appointment
    question: How do I book a patient appointment at a location?
  phrasing_ops: 5
  slug: nexhealth-appointments-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Authentication endpoints for NexHealth resources
  name: NexHealth Authenticates API
  phrasing_intents:
  - id: postAuthenticates
    intent: Get a bearer token for the API
    question: How do I get a bearer token to call the NexHealth API?
  phrasing_ops: 1
  slug: nexhealth-authenticates-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Available start date/times for an appointment
  name: NexHealth Available Slots API
  phrasing_intents:
  - id: getAvailableSlots
    intent: View bookable slots for a date range
    question: Which appointment slots are open at my practice over the next week?
  phrasing_ops: 1
  slug: nexhealth-available-slots-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Guarantor and Insurance Balances resources
  name: NexHealth Balances API
  phrasing_intents:
  - id: getGuarantorBalances
    intent: List guarantor balances at a location
    question: What does each guarantor owe at a location?
  - id: getGuarantorBalancesId
    intent: View one guarantor balance
    question: What is a specific guarantor balance?
  - id: getInsuranceBalances
    intent: List insurance balances at a location
    question: How much is insurance expected to pay at a location?
  - id: getInsuranceBalancesId
    intent: View one insurance balance
    question: What does a specific insurance balance show?
  phrasing_ops: 4
  slug: nexhealth-balances-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Charges resources
  name: NexHealth Charges API
  phrasing_intents:
  - id: getCharges
    intent: List ledger charges at a location
    question: How do I see the charges posted to a practice location?
  - id: getChargesId
    intent: Get a single charge
    question: Can I retrieve one ledger charge by its ID?
  phrasing_ops: 2
  slug: nexhealth-charges-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Claims resources
  name: NexHealth Claims API
  phrasing_intents:
  - id: getClaims
    intent: List insurance claims for a location
    question: How do I pull insurance claims for a clinic location?
  - id: getClaimsId
    intent: View one insurance claim
    question: How do I look up a single insurance claim by its id?
  phrasing_ops: 2
  slug: nexhealth-claims-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Clinical notes are the official documentation of a patient's clinical encounter or care interaction
  name: NexHealth Clinical Notes API
  phrasing_intents:
  - id: getClinicalNotes
    intent: List clinical notes for a location
    question: Can I pull the clinical notes entered at a practice location?
  phrasing_ops: 1
  slug: nexhealth-clinical-notes-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A document types resource
  name: NexHealth Document Types API
  phrasing_intents:
  - id: getDocumentTypes
    intent: List document types
    question: What document types are available for a location?
  - id: getDocumentTypesId
    intent: View a document type
    question: What are the details of one document type?
  phrasing_ops: 2
  slug: nexhealth-document-types-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A fee schedules resource
  name: NexHealth Fee Schedules API
  phrasing_intents:
  - id: getFeeScheduleProcedures
    intent: List procedure fees for a location
    question: What fees are set for each procedure at a location?
  - id: getFeeSchedules
    intent: List fee schedules for a location
    question: Which fee schedules exist for a location?
  - id: getFeeSchedulesId
    intent: View a fee schedule
    question: What procedures and fees are in one fee schedule?
  phrasing_ops: 3
  slug: nexhealth-fee-schedules-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: An organization containing at least one location is refered to as Institution
  name: NexHealth Institutions API
  phrasing_intents:
  - id: getInstitutions
    intent: List healthcare institutions
    question: Which healthcare institutions are in my NexHealth account?
  - id: getInstitutionsId
    intent: View one healthcare institution
    question: What are the details of a specific institution?
  phrasing_ops: 2
  slug: nexhealth-institutions-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: An insurance resource
  name: NexHealth Insurance API
  phrasing_intents:
  - id: getInsurancePlans
    intent: List insurance plans
    question: Which insurance plans does my practice accept?
  - id: getInsurancePlansId
    intent: Get an insurance plan
    question: What does one insurance plan include, like its fee schedule?
  - id: getInsuranceCoverages
    intent: List insurance coverages
    question: Which patients have insurance coverage on file?
  - id: getInsuranceCoveragesId
    intent: Get an insurance coverage
    question: Who is the subscriber on a given insurance coverage?
  phrasing_ops: 4
  slug: nexhealth-insurance-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A singular Practice/clinic/office
  name: NexHealth Locations API
  phrasing_intents:
  - id: getLocations
    intent: List institutions and their locations
    question: Which clinics and locations can I access?
  - id: getLocationsId
    intent: View one location
    question: What are the details of a single location?
  - id: getLocationsIdAppointmentDescriptors
    intent: List a location's appointment descriptors
    question: What appointment types and durations does a location offer?
  phrasing_ops: 3
  slug: nexhealth-locations-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: NexHealth staff users
  name: NexHealth Nex Staff API
  phrasing_intents:
  - id: getNexStaff
    intent: List staff members
    question: Which staff members are set up in my practice?
  phrasing_ops: 1
  slug: nexhealth-nex-staff-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: An Onboarding resource
  name: NexHealth Onboardings API
  phrasing_intents:
  - id: getOnboardings
    intent: List practice onboarding flows
    question: Which practices have started setting up NexHealth?
  - id: postOnboardings
    intent: Create an onboarding link for a practice
    question: How do I send a practice staff a link to set up NexHealth?
  - id: getOnboardingsHashid
    intent: View one onboarding
    question: What is the status of a specific onboarding?
  phrasing_ops: 3
  slug: nexhealth-onboardings-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A chair or room that can be booked
  name: NexHealth Operatories API
  phrasing_intents:
  - id: getOperatories
    intent: List operatories at a location
    question: Which operatories are set up at a practice location?
  - id: getOperatoriesId
    intent: View one operatory
    question: What are the details of a single operatory?
  phrasing_ops: 2
  slug: nexhealth-operatories-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Short communication contents to Patients requiring a response
  name: NexHealth Patient Alerts API
  phrasing_intents:
  - id: postPatientsIdAlerts
    intent: Create a patient alert
    question: How do I add a new alert to a patient?
  - id: getPatientsIdAlerts
    intent: List a patient's alerts
    question: What alerts are set on a patient?
  - id: getPatientsIdAlertsAlertId
    intent: View a patient alert
    question: How do I read one alert on a patient?
  - id: patchPatientsIdAlertsAlertId
    intent: Edit a patient alert
    question: Can I change an existing alert on a patient?
  phrasing_ops: 4
  slug: nexhealth-patient-alerts-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A patient documents resource
  name: NexHealth Patient Documents API
  phrasing_intents:
  - id: getPatientsIdDocuments
    intent: List a patient's documents
    question: What documents exist for a patient?
  - id: postPatientsIdDocuments
    intent: Upload a document for a patient
    question: How do I upload a scanned document for a patient?
  phrasing_ops: 2
  slug: nexhealth-patient-documents-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Notifications used for encouraging patients to book follow-up appointments with providers
  name: NexHealth Patient Recalls API
  phrasing_intents:
  - id: getPatientRecalls
    intent: List patient recalls at a location
    question: Which patients at my location are due for a recall?
  - id: getPatientRecallsId
    intent: Get one patient recall
    question: How do I look up a single patient recall?
  phrasing_ops: 2
  slug: nexhealth-patient-recalls-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A patients resource
  name: NexHealth Patients API
  phrasing_intents:
  - id: getPatients
    intent: List patients at a location
    question: How do I get all patients at a clinic location?
  - id: postPatients
    intent: Create or find a patient
    question: How do I add a new patient to a location?
  - id: getPatientsId
    intent: View a patient
    question: How do I look up one patient's record?
  phrasing_ops: 3
  slug: nexhealth-patients-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Payment plans resource
  name: NexHealth Payment Plans API
  phrasing_intents:
  - id: getPaymentPlans
    intent: List patient payment plans
    question: What payment plans are set up for a patient?
  - id: getPaymentPlansId
    intent: View a payment plan
    question: What are the terms of a specific payment plan?
  phrasing_ops: 2
  slug: nexhealth-payment-plans-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Payments types used to create payments
  name: NexHealth Payment Types API
  phrasing_intents:
  - id: getPaymentTypes
    intent: List payment types configured for a location
    question: Which payment types are configured for a clinic location?
  - id: getPaymentTypesId
    intent: Get one payment type
    question: What are the details of a single payment type?
  phrasing_ops: 2
  slug: nexhealth-payment-types-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Payments resources to view and create payments
  name: NexHealth Payments API
  phrasing_intents:
  - id: getPayments
    intent: List ledger payments
    question: Which payments have been recorded for a patient at a location?
  - id: postPayments
    intent: Record a payment in the health record
    question: How do I record a payment so it shows up in the health record?
  - id: getPaymentsId
    intent: View a ledger payment
    question: Can I look up a payment in a practice's ledger?
  phrasing_ops: 3
  slug: nexhealth-payments-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A procedures resource
  name: NexHealth Procedures API
  phrasing_intents:
  - id: getProcedures
    intent: List procedures
    question: Which procedures were performed on a patient?
  - id: getProceduresId
    intent: Get a procedure
    question: Can I look up one procedure by its id?
  phrasing_ops: 2
  slug: nexhealth-procedures-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A providers resource
  name: NexHealth Providers API
  phrasing_intents:
  - id: getProviders
    intent: List providers at an institution
    question: Which providers are available at my institution?
  - id: getProvidersId
    intent: Get one provider
    question: What are the details of a single provider?
  phrasing_ops: 2
  slug: nexhealth-providers-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A recall notification type
  name: NexHealth Recall Types API
  phrasing_intents:
  - id: getRecallTypes
    intent: List recall types
    question: What recall types are configured for a location?
  - id: getRecallTypesId
    intent: Get a recall type
    question: How do I look up one recall type by id?
  phrasing_ops: 2
  slug: nexhealth-recall-types-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Status of a NexHealth EHR synchronization service
  name: NexHealth Sync Status API
  phrasing_intents:
  - id: getSyncStatus
    intent: View sync status for an institution
    question: Is the sync running on my institution's locations?
  phrasing_ops: 1
  slug: nexhealth-sync-status-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: A treatment plans resource
  name: NexHealth Treatment Plans API
  phrasing_intents:
  - id: getTreatmentPlans
    intent: List treatment plans
    question: Which treatment plans exist for a patient?
  - id: getTreatmentPlansId
    intent: Get a treatment plan
    question: What procedures are in a treatment plan?
  phrasing_ops: 2
  slug: nexhealth-treatment-plans-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Save and configure API user endpoints for use with webhooks
  name: NexHealth Webhook Endpoints API
  phrasing_intents:
  - id: getWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I set up?
  - id: postWebhookEndpoints
    intent: Create a webhook endpoint
    question: How do I send webhook events to my own URL?
  - id: patchWebhookEndpointsId
    intent: Edit a webhook endpoint
    question: Can I change the URL a webhook endpoint posts to?
  - id: deleteWebhookEndpointsId
    intent: Delete a webhook endpoint
    question: How do I stop sending webhooks to a URL?
  phrasing_ops: 4
  slug: nexhealth-webhook-endpoints-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Configure webhook subscriptions to receive event based hooks
  name: NexHealth Webhook Subscriptions API
  phrasing_intents:
  - id: getWebhookEndpointsIdWebhookSubscriptions
    intent: List webhook subscriptions on an endpoint
    question: Which webhook subscriptions exist on a given endpoint?
  - id: postWebhookEndpointsIdWebhookSubscriptions
    intent: Subscribe an endpoint to a resource event
    question: How do I get webhook deliveries when a patient appointment is created?
  - id: patchWebhookEndpointsIdWebhookSubscriptionsSubscriptionId
    intent: Pause or move a webhook subscription
    question: How do I pause webhook deliveries for a subscription without deleting it?
  - id: deleteWebhookEndpointsIdWebhookSubscriptionsSubscriptionId
    intent: Delete a webhook subscription
    question: How do I stop webhook deliveries for one subscription?
  phrasing_ops: 4
  slug: nexhealth-webhook-subscriptions-api
- baseURL: https://nexhealth.info
  baseurl_source: declared
  description: Configure working hours for providers
  name: NexHealth Working Hours API
  phrasing_intents:
  - id: getWorkingHourLabels
    intent: List working hour labels
    question: What working hour labels are available for a location?
  - id: postWorkingHours
    intent: Create a provider's working hours
    question: How do I add a provider's availability at a location?
  - id: getWorkingHours
    intent: List a location's working hours
    question: What hours is a provider available at a location?
  - id: getWorkingHoursId
    intent: View a working hour
    question: What days and times are set on one working hour?
  - id: patchWorkingHoursId
    intent: Edit a working hour
    question: Can I change the days or date on an existing working hour?
  - id: deleteWorkingHoursId
    intent: Delete a working hour
    question: How do I remove a provider's availability at a location?
  phrasing_ops: 6
  slug: nexhealth-working-hours-api
artifact_total: 110
asyncapis:
- description: ''
  name: Nexhealth Webhooks
  slug: nexhealth-webhooks
collections:
- collection_type: postman
  name: NexHealth Adjustment Types API
  slug: postman-nexhealth-adjustment-types-api
- collection_type: postman
  name: NexHealth Adjustment Types Adjustments API
  slug: postman-nexhealth-adjustments-api
- collection_type: postman
  name: NexHealth Adjustment Types Appointment Types API
  slug: postman-nexhealth-appointment-types-api
- collection_type: postman
  name: NexHealth Adjustment Types Appointments API
  slug: postman-nexhealth-appointments-api
- collection_type: postman
  name: NexHealth Adjustment Types Authenticates API
  slug: postman-nexhealth-authenticates-api
- collection_type: postman
  name: NexHealth Adjustment Types Available Slots API
  slug: postman-nexhealth-available-slots-api
- collection_type: postman
  name: NexHealth Adjustment Types Balances API
  slug: postman-nexhealth-balances-api
- collection_type: postman
  name: NexHealth Adjustment Types Charges API
  slug: postman-nexhealth-charges-api
- collection_type: postman
  name: NexHealth Adjustment Types Claims API
  slug: postman-nexhealth-claims-api
- collection_type: postman
  name: NexHealth Adjustment Types Clinical Notes API
  slug: postman-nexhealth-clinical-notes-api
- collection_type: postman
  name: NexHealth Adjustment Types Document Types API
  slug: postman-nexhealth-document-types-api
- collection_type: postman
  name: NexHealth Adjustment Types Fee Schedules API
  slug: postman-nexhealth-fee-schedules-api
- collection_type: postman
  name: NexHealth Adjustment Types Institutions API
  slug: postman-nexhealth-institutions-api
- collection_type: postman
  name: NexHealth Adjustment Types Insurance API
  slug: postman-nexhealth-insurance-api
- collection_type: postman
  name: NexHealth Adjustment Types Locations API
  slug: postman-nexhealth-locations-api
- collection_type: postman
  name: NexHealth Adjustment Types Nex Staff API
  slug: postman-nexhealth-nex-staff-api
- collection_type: postman
  name: NexHealth Adjustment Types Onboardings API
  slug: postman-nexhealth-onboardings-api
- collection_type: postman
  name: NexHealth Adjustment Types Operatories API
  slug: postman-nexhealth-operatories-api
- collection_type: postman
  name: NexHealth Adjustment Types Patient Alerts API
  slug: postman-nexhealth-patient-alerts-api
- collection_type: postman
  name: NexHealth Adjustment Types Patient Documents API
  slug: postman-nexhealth-patient-documents-api
- collection_type: postman
  name: NexHealth Adjustment Types Patient Recalls API
  slug: postman-nexhealth-patient-recalls-api
- collection_type: postman
  name: NexHealth Adjustment Types Patients API
  slug: postman-nexhealth-patients-api
- collection_type: postman
  name: NexHealth Adjustment Types Payment Plans API
  slug: postman-nexhealth-payment-plans-api
- collection_type: postman
  name: NexHealth Adjustment Types Payment Types API
  slug: postman-nexhealth-payment-types-api
- collection_type: postman
  name: NexHealth Adjustment Types Payments API
  slug: postman-nexhealth-payments-api
- collection_type: postman
  name: NexHealth Adjustment Types Procedures API
  slug: postman-nexhealth-procedures-api
- collection_type: postman
  name: NexHealth Adjustment Types Providers API
  slug: postman-nexhealth-providers-api
- collection_type: postman
  name: NexHealth Adjustment Types Recall Types API
  slug: postman-nexhealth-recall-types-api
- collection_type: postman
  name: NexHealth Adjustment Types Sync Status API
  slug: postman-nexhealth-sync-status-api
- collection_type: postman
  name: NexHealth Adjustment Types Treatment Plans API
  slug: postman-nexhealth-treatment-plans-api
- collection_type: postman
  name: NexHealth Adjustment Types Webhook Endpoints API
  slug: postman-nexhealth-webhook-endpoints-api
- collection_type: postman
  name: NexHealth Adjustment Types Webhook Subscriptions API
  slug: postman-nexhealth-webhook-subscriptions-api
- collection_type: postman
  name: NexHealth Adjustment Types Working Hours API
  slug: postman-nexhealth-working-hours-api
- collection_type: open
  name: NexHealth Adjustment Types API
  slug: open-nexhealth-adjustment-types-api
- collection_type: open
  name: NexHealth Adjustment Types Adjustments API
  slug: open-nexhealth-adjustments-api
- collection_type: open
  name: NexHealth Adjustment Types Appointment Types API
  slug: open-nexhealth-appointment-types-api
- collection_type: open
  name: NexHealth Adjustment Types Appointments API
  slug: open-nexhealth-appointments-api
- collection_type: open
  name: NexHealth Adjustment Types Authenticates API
  slug: open-nexhealth-authenticates-api
- collection_type: open
  name: NexHealth Adjustment Types Available Slots API
  slug: open-nexhealth-available-slots-api
- collection_type: open
  name: NexHealth Adjustment Types Balances API
  slug: open-nexhealth-balances-api
- collection_type: open
  name: NexHealth Adjustment Types Charges API
  slug: open-nexhealth-charges-api
- collection_type: open
  name: NexHealth Adjustment Types Claims API
  slug: open-nexhealth-claims-api
- collection_type: open
  name: NexHealth Adjustment Types Clinical Notes API
  slug: open-nexhealth-clinical-notes-api
- collection_type: open
  name: NexHealth Adjustment Types Document Types API
  slug: open-nexhealth-document-types-api
- collection_type: open
  name: NexHealth Adjustment Types Fee Schedules API
  slug: open-nexhealth-fee-schedules-api
- collection_type: open
  name: NexHealth Adjustment Types Institutions API
  slug: open-nexhealth-institutions-api
- collection_type: open
  name: NexHealth Adjustment Types Insurance API
  slug: open-nexhealth-insurance-api
- collection_type: open
  name: NexHealth Adjustment Types Locations API
  slug: open-nexhealth-locations-api
- collection_type: open
  name: NexHealth Adjustment Types Nex Staff API
  slug: open-nexhealth-nex-staff-api
- collection_type: open
  name: NexHealth Adjustment Types Onboardings API
  slug: open-nexhealth-onboardings-api
- collection_type: open
  name: NexHealth Adjustment Types Operatories API
  slug: open-nexhealth-operatories-api
- collection_type: open
  name: NexHealth Adjustment Types Patient Alerts API
  slug: open-nexhealth-patient-alerts-api
- collection_type: open
  name: NexHealth Adjustment Types Patient Documents API
  slug: open-nexhealth-patient-documents-api
- collection_type: open
  name: NexHealth Adjustment Types Patient Recalls API
  slug: open-nexhealth-patient-recalls-api
- collection_type: open
  name: NexHealth Adjustment Types Patients API
  slug: open-nexhealth-patients-api
- collection_type: open
  name: NexHealth Adjustment Types Payment Plans API
  slug: open-nexhealth-payment-plans-api
- collection_type: open
  name: NexHealth Adjustment Types Payment Types API
  slug: open-nexhealth-payment-types-api
- collection_type: open
  name: NexHealth Adjustment Types Payments API
  slug: open-nexhealth-payments-api
- collection_type: open
  name: NexHealth Adjustment Types Procedures API
  slug: open-nexhealth-procedures-api
- collection_type: open
  name: NexHealth Adjustment Types Providers API
  slug: open-nexhealth-providers-api
- collection_type: open
  name: NexHealth Adjustment Types Recall Types API
  slug: open-nexhealth-recall-types-api
- collection_type: open
  name: NexHealth Adjustment Types Sync Status API
  slug: open-nexhealth-sync-status-api
- collection_type: open
  name: NexHealth Adjustment Types Treatment Plans API
  slug: open-nexhealth-treatment-plans-api
- collection_type: open
  name: NexHealth Adjustment Types Webhook Endpoints API
  slug: open-nexhealth-webhook-endpoints-api
- collection_type: open
  name: NexHealth Adjustment Types Webhook Subscriptions API
  slug: open-nexhealth-webhook-subscriptions-api
- collection_type: open
  name: NexHealth Adjustment Types Working Hours API
  slug: open-nexhealth-working-hours-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.nexhealth.com/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nexhealth.com/resources/rss.xml
- group: commercial
  href: https://artifacts.apis.io/nexhealth/plans/nexhealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexhealth-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nexhealth/capabilities/nexhealth-capability-edges.yml
  title: NexHealth Business Capability Map
  type: CapabilityMap
  url: capabilities/nexhealth-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/nexhealth/overview
- group: docs
  href: https://artifacts.apis.io/nexhealth/openapi/_original/nexhealth-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/nexhealth-openapi-original.json
- group: auth
  href: https://artifacts.apis.io/nexhealth/authentication/nexhealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexhealth-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nexhealth/agentic-access/nexhealth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexhealth-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/conventions/nexhealth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexhealth-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/errors/nexhealth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexhealth-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/lifecycle/nexhealth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexhealth-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nexhealth.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.nexhealth.com/docs/api-v2-to-v20240412-migration-guide
- group: operate
  href: https://artifacts.apis.io/nexhealth/changelog/nexhealth-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nexhealth-changelog.yml
- group: start
  href: https://artifacts.apis.io/nexhealth/sandbox/nexhealth-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nexhealth-sandbox.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/data-model/nexhealth-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexhealth-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/conformance/nexhealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexhealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nexhealth/security/nexhealth-trust-center.yml
  title: ''
  type: Compliance
  url: security/nexhealth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexhealth/security/nexhealth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexhealth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nexhealth/security/nexhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexhealth-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nexhealth/mcp/nexhealth-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nexhealth-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nexhealth/llms/nexhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexhealth-llms.txt
- group: other
  href: https://artifacts.apis.io/nexhealth/overlays/nexhealth-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexhealth-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/nexhealth/packages/nexhealth-packages.yml
  title: ''
  type: Packages
  url: packages/nexhealth-packages.yml
- group: design
  href: https://artifacts.apis.io/nexhealth/asyncapi/nexhealth-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nexhealth-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/nexhealth/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.nexhealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexhealth.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nexhealth.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexhealth.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.nexhealth.com/reference/contact-us-1
- group: company
  title: ''
  type: Blog
  url: https://www.nexhealth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nexhealth
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nexhealth.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://developers.nexhealth.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nexhealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexhealth.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/19774779-358d4afa-f4b1-4aac-8167-2d73f9a92882
- group: company
  title: ''
  type: Website
  url: https://www.nexhealth.com
- group: commercial
  href: https://artifacts.apis.io/nexhealth/terms/nexhealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexhealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexhealth/privacy/nexhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexhealth-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/nexhealth/deprecation/nexhealth-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/nexhealth-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/nexhealth/eligibility/nexhealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexhealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nexhealth/ai-preferences/nexhealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nexhealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nexhealth/data-license/nexhealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexhealth-data-license.yml
created: '2026-07-17'
description: NexHealth is a universal, real-time API for healthcare that lets developers read from and write to dozens of electronic health record (EHR) and practice management systems through a single standardized interface. The NexHealth Synchronizer API covers patients, providers, locations, scheduling and available slots, appointments, working hours, clinical notes, treatment plans, documents, insurance (plans, coverages, claims, balances), and practice financials (charges, payments, adjustments, fee schedules), with signed webhooks for real-time events. It is used across dental and medical practices and by health-tech companies building scheduling, billing, and patient-engagement products.
finops:
- has_sources: true
  method: derived
  name: NexHealth Finops
  primary_unit: ''
  service_category: ''
  slug: nexhealth-finops
  template: true
image: https://files.readme.io/85735db-Full_Logo_White.svg
layout: provider
modified: '2026-10-06'
name: NexHealth
nav: Providers
network: true
overview: 'NexHealth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Adjustment Types API, Adjustments API, Appointment Types API, and 30 more. Tagged areas include Company, Healthcare, Electronic Health Records, Practice Management, and Scheduling.


  The NexHealth catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  NexHealth''s developer surface includes engineering blog, authentication, changelog, sandbox, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: NexHealth Plans Pricing
  plan_count: 1
  slug: nexhealth-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: NexHealth API Rules
  rule_count: 69
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 10
  slug: nexhealth-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 12.1
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.25
  coverage:
    artifact_dirs: 40
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 63.4
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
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
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nexhealth/nexhealth-2026-08-07T185152.png
security:
- kind: authentication
  name: NexHealth Authentication
  slug: nexhealth-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: NexHealth Domain Security
  slug: nexhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: NexHealth Trust Center
  slug: nexhealth-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: Book a patient appointment
  slug: nexhealth-book-an-appointment
  url: https://artifacts.apis.io/nexhealth/skills/nexhealth-book-an-appointment.md
- name: Register webhooks and subscribe to practice events
  slug: nexhealth-setup-webhooks
  url: https://artifacts.apis.io/nexhealth/skills/nexhealth-setup-webhooks.md
- name: Sync patients and appointments from a practice
  slug: nexhealth-sync-patient-data
  url: https://artifacts.apis.io/nexhealth/skills/nexhealth-sync-patient-data.md
slug: nexhealth
tags:
- Company
- Healthcare
- Electronic Health Records
- Practice Management
- Scheduling
- Appointments
- Dental
- Patients
- Health Records
- Insurance
- Webhook
website: https://www.nexhealth.com
---
