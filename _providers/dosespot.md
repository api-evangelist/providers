---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 108
  human_in_the_loop: 2
  name: DoseSpot Agentic Access
  operation_count: 188
  slug: dosespot-agentic-access
  summary_line: 188 operations · 108 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://my.dosespot.com/webapi/v2
  baseurl_source: declared
  description: Medi-Span drug search and interaction checks.
  name: DoseSpot Medications API
  phrasing_intents:
  - id: searchMedications
    intent: Search the drug database by name
    question: How do I find a drug in the Medi-Span database by its name?
  - id: checkMedicationInteractions
    intent: Check drug-drug and drug-allergy interactions
    question: How do I check if a patient's medications interact with each other or with an allergy?
  - id: Medications_GetStandardDispenseUnitsV2
    intent: List all dispense units
    question: What dispense units are available for prescription requests?
  - id: Medications_GetStandardDispenseUnitByIDV2
    intent: Get one dispense unit by id
    question: What are the details of a specific dispense unit?
  - id: Medications_MedicationSearchRxCUIV2
    intent: Find drugs by rxCUI
    question: How do I find a drug using its rxCUI?
  - id: Medications_MedicationSearchV2
    intent: Search dispensable drugs by name
    question: How do I find dispensable drugs by name?
  - id: Medications_MedicationSelectV2
    intent: Select a dispensable drug
    question: How do I get the details of a dispensable drug by its NDC?
  - id: Medications_GetDrugMonographV2
    intent: Get a drug monograph
    question: Where can I get a monograph for a drug by its NDC?
  phrasing_ops: 8
  slug: dosespot-medications-api
- baseURL: https://my.dosespot.com/webapi/v2
  baseurl_source: declared
  description: Clinician notification counts and actionable items.
  name: DoseSpot Notifications API
  phrasing_intents:
  - id: getNotificationCounts
    intent: Get pending notifications and actionable items
    question: How many pending notifications and actionable items does my clinician account have?
  - id: Notifications_GetPrescriberNotificationCountsV2
    intent: Count notifications per clinic
    question: How many refill requests, transmission errors and pending responses are waiting at my clinic?
  - id: Notifications_GetTransmissionErrorDetailsV2
    intent: List transmission errors
    question: Which prescriptions failed to transmit to pharmacies?
  phrasing_ops: 3
  slug: dosespot-notifications-api
- baseURL: https://my.dosespot.com/webapi/v2
  baseurl_source: declared
  description: Patient demographics, allergies, and self-reported medications.
  name: DoseSpot Patients API
  phrasing_intents:
  - id: searchPatients
    intent: Search patients by name or DOB
    question: How do I find a patient by first and last name?
  - id: createPatient
    intent: Create a patient record
    question: How do I add a new patient with demographics?
  - id: getPatient
    intent: Get a patient by ID
    question: How do I look up one patient's record?
  - id: updatePatient
    intent: Update a patient's demographics
    question: How do I change an existing patient's phone number?
  - id: Patients_GetPatientDemographicDataV2
    intent: Get a patient's demographics
    question: What demographic details are stored for a patient?
  - id: Patients_EditPatientDemographicDataV2
    intent: Update a patient's demographics
    question: How do I correct a patient's date of birth or gender?
  - id: Patients_SearchPatientsV2
    intent: Search patients via the v2 endpoint
    question: Can I search patients with the v2 patients search?
  - id: Patients_AddEditPatientSsnV2
    intent: Add or update a patient's SSN
    question: How do I add a patient's Social Security number?
  phrasing_ops: 11
  slug: dosespot-patients-api
- baseURL: https://my.dosespot.com/webapi/v2
  baseurl_source: declared
  description: Surescripts pharmacy search and patient pharmacy management.
  name: DoseSpot Pharmacies API
  phrasing_intents:
  - id: searchPharmacies
    intent: Search the pharmacy directory
    question: Which pharmacies are in a city or zip code?
  - id: getPatientPharmacies
    intent: List a patient's saved pharmacies
    question: Which pharmacies has a patient saved for routing prescriptions?
  - id: addPatientPharmacy
    intent: Add a pharmacy to a patient's list
    question: How do I add a pharmacy to a patient's preferred pharmacies?
  - id: Pharmacies_PharmacySearchV2
    intent: Search pharmacies by address or phone
    question: Can I search pharmacies by street address?
  - id: Pharmacies_GetPharmacyV2
    intent: Get a pharmacy's details
    question: What are the key details of a pharmacy on the Surescripts network?
  - id: Pharmacies_GetPatientPharmaciesV2
    intent: Get a patient's preferred pharmacies
    question: Which pharmacies are on a patient's preferred list?
  - id: Pharmacies_AddPatientPharmacyV2
    intent: Add a pharmacy to a patient's preferred list (V2)
    question: What's the way to attach a pharmacy to a patient's preferred pharmacies in DoseSpot?
  - id: Pharmacies_GetPharmacyRestrictionsV2
    intent: List pharmacies that dispense a drug
    question: Which pharmacies can dispense a given drug?
  phrasing_ops: 9
  slug: dosespot-pharmacies-api
- baseURL: https://my.dosespot.com/webapi/v2
  baseurl_source: declared
  description: Clinician (prescriber) and clinic staff management.
  name: DoseSpot Prescribers API
  phrasing_intents:
  - id: searchClinicians
    intent: Search prescribers and staff in a clinic
    question: How do I find the prescribers and staff in my clinic?
  - id: createClinician
    intent: Add a new prescriber or staff member
    question: How do I add a new prescriber to my clinic?
  - id: getClinician
    intent: Get one prescriber or staff member
    question: How do I look up a single prescriber's record by ID?
  phrasing_ops: 3
  slug: dosespot-prescribers-api
- baseURL: https://my.dosespot.com/webapi/v2
  baseurl_source: declared
  description: Prescription creation, transmission, status, and medication history.
  name: DoseSpot Prescriptions API
  phrasing_intents:
  - id: getPatientPrescriptions
    intent: List a patient's prescriptions
    question: What prescriptions does a patient currently have?
  - id: createPatientPrescription
    intent: Create a prescription for a patient
    question: How do I add a new prescription to a patient's record?
  - id: getPatientPrescription
    intent: Get one prescription
    question: What is the current status of a single prescription?
  - id: getMedicationHistory
    intent: Get a patient's medication history
    question: What medications has a patient been prescribed over time?
  - id: Prescriptions_GetPatientPrescriptionV2
    intent: Retrieve one prescription from a patient's record (v2)
    question: What are the details of a single prescription in a patient's chart using the v2 endpoint?
  - id: Prescriptions_GetPrescriptionLogDetailsV2
    intent: View a prescription's full history
    question: Can I see the full history of a prescription?
  - id: Prescriptions_GetPrescriptionSnapshotV2
    intent: Get a prescription snapshot
    question: Can I get a copy of a prescription as it looked at one point?
  - id: Prescriptions_GetEPCSSuggestionsV2
    intent: Suggest EPCS schedule and DEA number
    question: Which DEA number and schedule does EPCS recommend for this script?
  phrasing_ops: 28
  slug: dosespot-prescriptions-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Allergens API from DoseSpot — 3 operation(s) for allergens.
  name: DoseSpot Allergens API
  phrasing_intents:
  - id: Allergens_GetAllergenByIDV2
    intent: Look up an allergen class or ingredient
    question: What is the name of a specific allergen class or screenable ingredient?
  - id: Allergens_SearchByRxCUI
    intent: Find allergens by RxNorm CUI
    question: Which allergens match a given RxNorm CUI?
  - id: Allergens_AllergenSearchV2
    intent: Search allergen classes and ingredients
    question: How do I find allergen classes or screenable ingredients by name?
  phrasing_ops: 3
  slug: dosespot-allergens-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Allergies API from DoseSpot — 5 operation(s) for allergies.
  name: DoseSpot Allergies API
  phrasing_intents:
  - id: Allergies_GetPatientAllergiesV2
    intent: List a patient's allergies
    question: What allergies does this patient have on file?
  - id: Allergies_EditPatientAllergyV2
    intent: Edit an existing allergy
    question: How do I change the reaction on an allergy I already recorded?
  - id: Allergies_AddCodedPatientAllergyV2
    intent: Add a coded allergy
    question: How do I record a known drug allergy by its code?
  - id: Allergies_AddFreetextPatientAllergyV2
    intent: Add a free-text allergy
    question: How do I record an allergy that isn't in the drug code list?
  - id: Allergies_AddNoKnownPatientAllergyV2
    intent: Record no known allergies
    question: How do I clear a patient's allergy list by recording no known allergies?
  phrasing_ops: 5
  slug: dosespot-allergies-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The ClinicFavorites API from DoseSpot — 7 operation(s) for clinicfavorites.
  name: DoseSpot Clinic Favorites API
  phrasing_intents:
  - id: ClinicFavorites_GetClinicPrescriptionFavoritesV2
    intent: Search a clinic's prescription favorites
    question: Which medications, supplies or compounded drugs are on my clinic's prescription favorites list?
  - id: ClinicFavorites_EditClinicCodedMedicationFavoriteV2
    intent: Edit a clinic's medication favorite
    question: How do I change the refill or days supply on a clinic medication favorite?
  - id: ClinicFavorites_EditClinicSupplyFavoriteV2
    intent: Edit a clinic's supply favorite
    question: How do I update a supply item on a clinic's favorites list?
  - id: ClinicFavorites_EditClinicCompiledCompoundFavoriteV2
    intent: Edit a clinic's compounded drug favorite
    question: How do I change the ingredients or directions on a compounded drug favorite?
  - id: ClinicFavorites_AddClinicCodedMedicationFavoriteV2
    intent: Add a medication favorite to a clinic
    question: How do I add a medication to my clinic's prescription favorites?
  - id: ClinicFavorites_AddClinicSupplyFavoriteV2
    intent: Add a supply to a clinic's favorites
    question: How do I add a supply item to my clinic's favorites?
  - id: ClinicFavorites_AddClinicCompiledCompoundFavoriteV2
    intent: Add a compounded drug to a clinic's favorites
    question: How do I add a compounded drug to my clinic's favorites?
  phrasing_ops: 7
  slug: dosespot-clinicfavorites-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The ClinicGroups API from DoseSpot — 1 operation(s) for clinicgroups.
  name: DoseSpot Clinic Groups API
  phrasing_intents:
  - id: ClinicGroups_AddEditClinicGroupV2
    intent: Add or edit a clinic group
    question: How do I add a group of clinics to a clinic group?
  phrasing_ops: 1
  slug: dosespot-clinicgroups-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The ClinicianFavorites API from DoseSpot — 8 operation(s) for clinicianfavorites.
  name: DoseSpot Clinician Favorites API
  phrasing_intents:
  - id: ClinicianFavorites_GetClinicianPrescriptionFavoritesV2
    intent: List a clinician's favorite prescriptions
    question: Which prescriptions has a clinician saved as favorites?
  - id: ClinicianFavorites_EditClinicianCodedPrescriptionFavoriteV2
    intent: Edit a clinician's coded prescription favorite
    question: How do I change the refills on a clinician's coded drug favorite?
  - id: ClinicianFavorites_EditClinicianSupplyFavoriteV2
    intent: Edit a clinician's supply favorite
    question: Can I edit a supply item saved as a clinician favorite?
  - id: ClinicianFavorites_EditClinicianCompiledCompoundFavoriteV2
    intent: Edit a clinician's compiled compound favorite
    question: How do I change the ingredients of a compound prescription favorite?
  - id: ClinicianFavorites_AddClinicianPrescriptionFavoriteV2
    intent: Add a coded drug to a clinician's favorites
    question: How do I save a drug as a favorite prescription for a clinician?
  - id: ClinicianFavorites_AddClinicianSupplyFavoriteV2
    intent: Add a supply item to a clinician's favorites
    question: Can I favorite a supply item by its ID?
  - id: ClinicianFavorites_AddClinicianCompiledCompoundFavoriteV2
    intent: Add a compiled compound prescription to favorites
    question: How do I favorite a compounded drug recipe?
  - id: ClinicianFavorites_DeleteClinicianFavoriteV2
    intent: Delete clinician prescription favorites
    question: How do I remove a clinician's favorite prescriptions?
  phrasing_ops: 8
  slug: dosespot-clinicianfavorites-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The ClinicianOrderSets API from DoseSpot — 3 operation(s) for clinicianordersets.
  name: DoseSpot Clinician Order Sets API
  phrasing_intents:
  - id: ClinicianOrderSets_GetClinicianOrderSetDetailsV2
    intent: Get a clinician order set
    question: What does a clinician order set contain?
  - id: ClinicianOrderSets_GetClinicianOrderSetsV2
    intent: List clinician order sets
    question: Which order sets do I have?
  - id: ClinicianOrderSets_AddClinicianOrderSetV2
    intent: Create a clinician order set
    question: How do I create a new order set?
  - id: ClinicianOrderSets_UpdateClinicianOrderSetV2
    intent: Update a clinician order set
    question: Can I rename an existing order set?
  - id: ClinicianOrderSets_DeleteClinicianOrderSetV2
    intent: Delete a clinician order set
    question: Can I delete an order set I no longer use?
  phrasing_ops: 5
  slug: dosespot-clinicianordersets-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Clinicians API from DoseSpot — 26 operation(s) for clinicians.
  name: DoseSpot Clinicians API
  phrasing_intents:
  - id: Clinicians_GetClinicianPDMPV2
    intent: Get PDMP data for my state
    question: What prescription drug monitoring program data is available for my state?
  - id: Clinicians_GetIdentityProofingDisclaimerV2
    intent: Check my identity proofing disclaimer
    question: Have I already signed the clinician identity proofing disclaimer?
  - id: Clinicians_AcceptIdentityProofingDisclaimerV2
    intent: Sign the identity proofing disclaimer
    question: How do I accept the clinician identity proofing disclaimer?
  - id: Clinicians_GetClinicianDetailsByIdV2
    intent: Get a clinician's profile
    question: What are the contact details of a clinician?
  - id: Clinicians_PutClinicianEditV2
    intent: Edit a clinician's profile
    question: How do I update a clinician's name and contact details?
  - id: Clinicians_GetClinicianByNpiOrDeaV2
    intent: Find a clinician by NPI or DEA number
    question: How do I find a clinician by their NPI?
  - id: Clinicians_GetPatientCliniciansV2
    intent: List clinicians who treated a patient
    question: Which clinicians have treated a patient?
  - id: Clinicians_GetClinicianLegalAgreementsV2
    intent: List a clinician's legal agreements
    question: What legal agreements does a clinician need to accept?
  phrasing_ops: 33
  slug: dosespot-clinicians-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The ClinicOrderSets API from DoseSpot — 1 operation(s) for clinicordersets.
  name: DoseSpot Clinic Order Sets API
  phrasing_intents:
  - id: ClinicOrderSets_GetClinicOrderSets
    intent: List clinic order sets
    question: What order sets are available for my clinic?
  phrasing_ops: 1
  slug: dosespot-clinicordersets-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Clinics API from DoseSpot — 7 operation(s) for clinics.
  name: DoseSpot Clinics API
  phrasing_intents:
  - id: Clinics_GetClinicDetailsV2
    intent: Get a clinic's details
    question: What is the address and phone of a clinic?
  - id: Clinics_ClinicEditV2
    intent: Update a clinic's contact information
    question: How do I change a clinic's address or phone number?
  - id: Clinics_GetPatientClinicsV2
    intent: List clinics a patient is associated with
    question: Which clinics is a patient currently linked to?
  - id: Clinics_GetClinicianClinicsV2
    intent: List clinic IDs a clinician belongs to
    question: Which clinics is a clinician assigned to?
  - id: Clinics_ClinicAddV2
    intent: Add a new clinic
    question: How do I add a new clinic to the system?
  - id: Clinics_PatientClinicTransferV2
    intent: Move a patient to another clinic
    question: How do I transfer a patient from one clinic to another?
  - id: Clinics_ClinicianAddMultipleClinicsV2
    intent: Add a clinician to several clinics
    question: How do I assign a clinician to multiple clinics at once?
  - id: Clinics_ClinicRemoveMultipleCliniciansV2
    intent: Remove several clinicians from a clinic
    question: How do I take a group of clinicians off a clinic?
  phrasing_ops: 8
  slug: dosespot-clinics-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Diagnoses API from DoseSpot — 1 operation(s) for diagnoses.
  name: DoseSpot Diagnoses API
  phrasing_intents:
  - id: Diagnoses_DiagnosisSearchV2
    intent: Search ICD or CDT codes
    question: How do I find a diagnosis code by ICD or CDT term?
  phrasing_ops: 1
  slug: dosespot-diagnoses-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Eligibilities API from DoseSpot — 4 operation(s) for eligibilities.
  name: DoseSpot Eligibilities API
  phrasing_intents:
  - id: Eligibilities_GetPayerInformationV2
    intent: Get a patient's insurance payer info
    question: What insurance details are on file for this patient?
  - id: Eligibilities_GetMedicationCoverageV2
    intent: Check a patient's coverage for a drug
    question: How much will a patient pay for a specific drug under their insurance?
  - id: Eligibilities_GetPrescriptionBenefitsV2
    intent: Get a patient's prescription benefits
    question: What is a patient's copay for a prescription at a pharmacy?
  - id: Eligibilities_CustomInsuranceInfoV2
    intent: Add custom insurance to a patient
    question: How do I add a custom insurance plan to a patient?
  phrasing_ops: 4
  slug: dosespot-eligibilities-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Interactions API from DoseSpot — 3 operation(s) for interactions.
  name: DoseSpot Interactions API
  phrasing_intents:
  - id: Interactions_GetDrugInteractionsV2
    intent: Check a patient's drug-drug interactions
    question: Are any of a patient's current medications interacting with each other?
  - id: Interactions_GetAllergyInteractionsV2
    intent: Check a patient's drug-allergy interactions
    question: Does any of a patient's medications interact with their drug allergies?
  - id: Interactions_GetPreCheckInteractionsV2
    intent: Check interactions before adding a drug
    question: Can I check interactions for a drug before adding it to a patient's record?
  phrasing_ops: 3
  slug: dosespot-interactions-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The MedicationHistory API from DoseSpot — 2 operation(s) for medicationhistory.
  name: DoseSpot Medication History API
  phrasing_intents:
  - id: MedicationHistory_GetMedicationHistoryV2
    intent: Get a patient's medication history
    question: What medications has a patient filled over the last year?
  - id: MedicationHistory_LogPatientMedicationHistoryConsentV2
    intent: Log a patient's medication history consent
    question: How do I record a patient's consent to view their medication history?
  phrasing_ops: 2
  slug: dosespot-medicationhistory-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Narx API from DoseSpot — 3 operation(s) for narx.
  name: DoseSpot Narx API
  phrasing_intents:
  - id: Narx_GetPatientNarxReportV2
    intent: Get a patient's Narx report
    question: What does the Narx report show for a patient?
  - id: Narx_GetLatestNarxV2
    intent: Check when a patient's Narx data was last updated
    question: When was the most recent successful Narx or PDMP request for a patient?
  - id: Narx_GetPatientNarxReportLinkV2
    intent: Get a link to a patient's Narx report
    question: Where can I find the URL that opens a patient's Narx report?
  phrasing_ops: 3
  slug: dosespot-narx-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The PriorAuthorizations API from DoseSpot — 16 operation(s) for priorauthorizations.
  name: DoseSpot Prior Authorizations API
  phrasing_intents:
  - id: PriorAuthorizations_GetSinglePriorAuthorizationCaseByIdV2
    intent: Get a prior authorization case
    question: What is the status of a prior authorization case?
  - id: PriorAuthorizations_GetInProgressPriorAuthCasesV2
    intent: List a patient's in-progress PAs
    question: Which prior authorizations are still in progress for a patient?
  - id: PriorAuthorizations_GetPAHistoryV2
    intent: Get the history of a PA case
    question: How has a prior authorization case changed over time?
  - id: PriorAuthorizations_GetPriorAuthorizationStatusLogV2
    intent: Get a PA case's status log
    question: What statuses has a prior authorization case passed through?
  - id: PriorAuthorizations_GetSingleQuestionDetailsByIdV2
    intent: Get a question on a PA case
    question: What does a specific prior authorization question ask?
  - id: PriorAuthorizations_DownloadAttachmentV2
    intent: Download an attachment from a PA case
    question: Can I download a file attached to a prior authorization case?
  - id: PriorAuthorizations_DeleteAttachmentV2
    intent: Delete an attachment from a PA case
    question: Can I remove a file from a prior authorization case?
  - id: PriorAuthorizations_InitiatePriorAuthorizationV2
    intent: Start a prior authorization
    question: How do I start a prior authorization for a prescription?
  phrasing_ops: 17
  slug: dosespot-priorauthorizations-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Refills API from DoseSpot — 6 operation(s) for refills.
  name: DoseSpot Refills API
  phrasing_intents:
  - id: Refills_GetRefillRequestDetailsV2
    intent: List pending refill requests
    question: What refill requests are waiting for me to act on?
  - id: Refills_GetDetailedRefillRequestsV2
    intent: Get detailed refill requests
    question: Can I see the full details of pending refill requests?
  - id: Refills_DenyRefillV2
    intent: Deny a pending refill request
    question: How do I turn down a patient's refill request?
  - id: Refills_ApproveRefillV2
    intent: Approve a pending refill request
    question: How do I approve a refill request and how many refills to allow?
  - id: Refills_ReplaceRefillV2
    intent: Replace a refill request with a new drug
    question: Can I swap a pending refill request for a different medication?
  - id: Refills_ChangeRefillRequestPatientV2
    intent: Link a refill to a different patient
    question: A pharmacy refill came in with the wrong patient name - can I link it to the right one?
  phrasing_ops: 6
  slug: dosespot-refills-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The RxChanges API from DoseSpot — 6 operation(s) for rxchanges.
  name: DoseSpot Rx Changes API
  phrasing_intents:
  - id: RxChanges_GetRxChangeQueueV2
    intent: Count pending prescription change requests
    question: How many pending prescription change requests does a clinician have?
  - id: RxChanges_GetRxChangeQueueDetailedV2
    intent: List pending rx changes with prescription details
    question: What medication and details come with each pending prescription change request?
  - id: RxChanges_DenyRxChangeV2
    intent: Deny a pending prescription change request
    question: How do I reject a pending prescription change request?
  - id: RxChanges_ApproveRxChangeV2
    intent: Approve a pending prescription change request
    question: How do I approve a pending prescription change request?
  - id: RxChanges_ReconcileRxChangeV2
    intent: Link an rx change to an existing patient
    question: How do I link an existing prescription change request to a patient?
  - id: RxChanges_ChangeRxChangeRequestPatientV2
    intent: Move an rx change to another patient
    question: How do I move a prescription change request to a different patient?
  phrasing_ops: 6
  slug: dosespot-rxchanges-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The SelfReportedMedications API from DoseSpot — 9 operation(s) for selfreportedmedications.
  name: DoseSpot Self Reported Medications API
  phrasing_intents:
  - id: SelfReportedMedications_GetPatientSelfReportMedicationDetailsByIdV2
    intent: Get one self-reported medication
    question: How do I look up a single medication a patient reported?
  - id: SelfReportedMedications_GetPatientSelfReportMedicationsV2
    intent: List a patient's self-reported medications
    question: What medications has a patient reported on their own?
  - id: SelfReportedMedications_EditSelfReportedMedicationCodedV2
    intent: Edit a coded self-reported medication
    question: How do I change the dose of a medication I coded into a patient's record?
  - id: SelfReportedMedications_EditSelfReportedMedicationSimpleV2
    intent: Edit a simple self-reported medication
    question: Can I edit a medication reported by a patient that has no drug code?
  - id: SelfReportedMedications_EditSelfReportedMedicationFreeTextV2
    intent: Edit a free-text self-reported medication
    question: How do I correct a medication a patient typed in free text?
  - id: SelfReportedMedications_AddSelfReportedMedicationCodedV2
    intent: Add a coded self-reported medication
    question: How do I add a medication a patient reported that has a drug code?
  - id: SelfReportedMedications_AddSelfReportedMedicationSimpleV2
    intent: Add a self-reported medication by drug form
    question: How do I record a medication a patient reported but wasn't prescribed?
  - id: SelfReportedMedications_AddSelfReportedMedicationFreeTextV2
    intent: Add a free-text self-reported medication
    question: Can a practitioner enter a drug name that doesn't have a dose form?
  phrasing_ops: 9
  slug: dosespot-selfreportedmedications-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Supplies API from DoseSpot — 2 operation(s) for supplies.
  name: DoseSpot Supplies API
  phrasing_intents:
  - id: Supplies_GetSupplyByIDV2
    intent: Get a supply's information
    question: What is the name and strength of a supply I have the ID for?
  - id: Supplies_SuppliesSearchV2
    intent: Search supplies by name, NDC or UPC
    question: How do I find a supply by its NDC number?
  phrasing_ops: 2
  slug: dosespot-supplies-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Transparency API from DoseSpot — 1 operation(s) for transparency.
  name: DoseSpot Transparency API
  phrasing_intents:
  - id: Transparency_AlternativePharmaciesV2
    intent: Find cheaper pharmacies for a medication
    question: Which pharmacies offer my patient's medication at a lower price?
  phrasing_ops: 1
  slug: dosespot-transparency-api
- baseURL: https://virtserver.swaggerhub.com/DoseSpot/dosespot-staging-rest-api-v2/Full_EPCSV2
  baseurl_source: contract
  description: The Health Check API from DoseSpot — 1 operation(s) for health check.
  name: DoseSpot Health Check API
  phrasing_intents:
  - id: HealthCheck_CheckHealthV2
    intent: Check that the API is up
    question: Is the API up and running right now?
  phrasing_ops: 1
  slug: dosespot-health-check-api
artifact_total: 49
asyncapis:
- description: ''
  name: Dosespot Webhooks
  slug: dosespot-webhooks
collections:
- collection_type: open
  name: DoseSpot Medications API
  slug: open-dosespot-medications-api
- collection_type: open
  name: DoseSpot Medications Notifications API
  slug: open-dosespot-notifications-api
- collection_type: open
  name: DoseSpot Medications Patients API
  slug: open-dosespot-patients-api
- collection_type: open
  name: DoseSpot Medications Pharmacies API
  slug: open-dosespot-pharmacies-api
- collection_type: open
  name: DoseSpot Medications Prescribers API
  slug: open-dosespot-prescribers-api
- collection_type: open
  name: DoseSpot Medications Prescriptions API
  slug: open-dosespot-prescriptions-api
- collection_type: open
  name: DoseSpot API
  slug: open-dosespot
common:
- group: company
  title: ''
  type: Blog
  url: https://dosespot.com/blog/
- group: other
  href: https://artifacts.apis.io/dosespot/capabilities/dosespot-capability-edges.yml
  title: DoseSpot Business Capability Map
  type: CapabilityMap
  url: capabilities/dosespot-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dosespot/overlays/dosespot-jumpstart-epcs-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dosespot-jumpstart-epcs-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dosespot/agentic-access/dosespot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dosespot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dosespot/security/dosespot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dosespot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dosespot/authentication/dosespot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dosespot-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dosespot
- group: company
  title: ''
  type: Website
  url: https://www.dosespot.com
- group: docs
  title: ''
  type: Documentation
  url: https://dosespot.com/full-integration/
- group: commercial
  href: https://artifacts.apis.io/dosespot/plans/dosespot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dosespot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dosespot/rate-limits/dosespot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dosespot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dosespot/finops/dosespot-finops.yml
  title: ''
  type: FinOps
  url: finops/dosespot-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://dosespot.com/feed/
- group: design
  href: https://artifacts.apis.io/dosespot/conventions/dosespot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dosespot-conventions.yml
- group: design
  href: https://artifacts.apis.io/dosespot/errors/dosespot-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dosespot-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dosespot/lifecycle/dosespot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dosespot-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dosespot.com/
- group: design
  href: https://artifacts.apis.io/dosespot/conformance/dosespot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dosespot-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://dosespot.com/security/
- group: auth
  href: https://artifacts.apis.io/dosespot/security/dosespot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dosespot-trust-center.yml
- group: design
  href: https://artifacts.apis.io/dosespot/data-model/dosespot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dosespot-data-model.yml
- group: design
  href: https://artifacts.apis.io/dosespot/vocabulary/dosespot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dosespot-vocabulary.yml
- group: start
  href: https://artifacts.apis.io/dosespot/sandbox/dosespot-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dosespot-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dosespot/asyncapi/dosespot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dosespot-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dosespot/mcp/dosespot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dosespot-mcp.yml
- group: build
  href: https://artifacts.apis.io/dosespot/packages/dosespot-packages.yml
  title: ''
  type: Packages
  url: packages/dosespot-packages.yml
- group: agent
  href: https://artifacts.apis.io/dosespot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/dosespot/overlays/dosespot-full-epcs-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dosespot-full-epcs-v2-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dosespot.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dosespot.com/staging/docs/dosespot-rest-api-full-epcs-v2-v-full_epcsv2
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dosespot.com/staging/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://dosespot.com/request-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://dosespot.com/contact-support/
- group: start
  title: ''
  type: SignUp
  url: https://dosespot.com/request-a-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dosespot.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dosespot.com/dosespot-legal-documentation/
- group: operate
  title: ''
  type: SLA
  url: https://dosespot.com/exhibit-d-dosespot-service-level-agreement/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DoseSpot
- group: other
  href: https://artifacts.apis.io/dosespot/privacy/dosespot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dosespot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dosespot/compliance/dosespot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dosespot-compliance.yml
- group: other
  href: https://artifacts.apis.io/dosespot/eligibility/dosespot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dosespot-eligibility.yml
created: '2026-06-21'
description: 'DoseSpot is a Surescripts- and EPCS-certified electronic prescribing (eRx) platform that EHR, EMR, telehealth and digital-health vendors embed to add the full prescription lifecycle to their own software. The REST API v2 covers patients and demographics, allergies and allergen search, Medi-Span medication and supply search, drug-drug and drug-allergy interaction screening, the Surescripts pharmacy directory, prescription creation, signing and transmission including DEA-regulated EPCS for controlled substances, refill and RxChange queues, medication history, eligibility and real-time prescription benefit, electronic prior authorization, PDMP/Narx reports, and clinician, clinic and DEA-number administration. DoseSpot publishes two Swagger 2.0 contracts from its own SwaggerHub organization - Full + EPCS (171 operations) and JumpStart + EPCS (139 operations) - rendered at docs.dosespot.com, which DoseSpot calls the official source for its technical documentation. Access is sales-gated:
  credentials are issued by an assigned Integration Specialist. DoseSpot is part of Interra Health, alongside its subsidiary pVerify.'
finops:
- has_sources: true
  method: derived
  name: DoseSpot Finops
  primary_unit: ''
  service_category: ''
  slug: dosespot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dosespot.png
layout: provider
modified: '2026-10-06'
name: DoseSpot
nav: Providers
network: true
overview: 'DoseSpot publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Medications API, Notifications API, Patients API, and 24 more. Tagged areas include e-Prescribing, E RX, Healthcare, Electronic Health Records, and Pharmacy.


  The DoseSpot catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  DoseSpot''s developer surface includes engineering blog, authentication, documentation, sandbox, API reference, getting-started guide, support, and 34 more developer resources.'
plans:
- name: DoseSpot Plans Pricing
  plan_count: 2
  slug: dosespot-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: DoseSpot Rate Limits
  slug: dosespot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: DoseSpot API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 9
  slug: dosespot-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.54
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.5
    catalog_earned_first_party: 21.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 47.0
    contract_quality: 51.0
    developer_ergonomics: 65.7
    discoverability: 71.4
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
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
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dosespot/dosespot-2026-07-25T212312.png
security:
- kind: authentication
  name: DoseSpot Authentication
  slug: dosespot-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: DoseSpot Domain Security
  slug: dosespot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DoseSpot Vulnerability Disclosure
  slug: dosespot-vulnerability-disclosure
  summary_line: Hackerone · security.txt
- kind: trust-center
  name: DoseSpot Trust Center
  slug: dosespot-trust-center
  summary_line: SOC 2 Type 2, HIPAA, PCI DSS, NIST
skill_count: 5
skills:
- name: Enroll a clinician for EPCS in DoseSpot
  slug: dosespot-epcs-clinician-enrollment
  url: https://artifacts.apis.io/dosespot/skills/dosespot-epcs-clinician-enrollment.md
- name: Find and attach a pharmacy in DoseSpot
  slug: dosespot-manage-patient-pharmacies
  url: https://artifacts.apis.io/dosespot/skills/dosespot-manage-patient-pharmacies.md
- name: Onboard a patient into DoseSpot
  slug: dosespot-onboard-a-patient
  url: https://artifacts.apis.io/dosespot/skills/dosespot-onboard-a-patient.md
- name: Write and transmit a prescription with DoseSpot
  slug: dosespot-prescribe-a-medication
  url: https://artifacts.apis.io/dosespot/skills/dosespot-prescribe-a-medication.md
- name: Work the DoseSpot notification, refill and RxChange queues
  slug: dosespot-work-the-notification-queues
  url: https://artifacts.apis.io/dosespot/skills/dosespot-work-the-notification-queues.md
slug: dosespot
tags:
- e-Prescribing
- E RX
- Healthcare
- Electronic Health Records
- Pharmacy
- EPCS
- Prescriptions
- Clinical
- Medication
- Prior Authorization
- Surescripts
- Medi-Span
- Telehealth
- PDMP
- Digital Health
website: https://www.dosespot.com
---
