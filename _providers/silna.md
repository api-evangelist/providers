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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The OldV1PriorAuthorizationResource API from Silna — 1 operation(s) for oldv1priorauthorizationresource.
  name: Silna OldV1PriorAuthorizationResource API
  phrasing_intents:
  - id: OldV1PriorAuthorizationResource.get
    intent: Get a prior authorization (deprecated)
    question: Can I still look up a prior authorization by ID with the old endpoint?
  phrasing_ops: 1
  slug: silna-oldv1priorauthorizationresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1BenefitsCheckReportResource API from Silna — 1 operation(s) for v1benefitscheckreportresource.
  name: Silna V1BenefitsCheckReportResource API
  phrasing_intents:
  - id: V1BenefitsCheckReportResource.post
    intent: Generate a benefits check report
    question: How do I generate a report for a benefits check?
  phrasing_ops: 1
  slug: silna-v1benefitscheckreportresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1BenefitsCheckResource API from Silna — 2 operation(s) for v1benefitscheckresource.
  name: Silna V1BenefitsCheckResource API
  phrasing_intents:
  - id: V1BenefitsCheckResource.get
    intent: Get a benefits check
    question: How do I see the benefits check for a patient plan?
  - id: V1BenefitsCheckResource.post
    intent: Create a benefits check
    question: How do I check benefits for a patient plan?
  phrasing_ops: 2
  slug: silna-v1benefitscheckresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1BenefitsCheckTemplatesResource API from Silna — 1 operation(s) for v1benefitschecktemplatesresource.
  name: Silna V1BenefitsCheckTemplatesResource API
  phrasing_intents:
  - id: V1BenefitsCheckTemplatesResource.get
    intent: List benefits check templates
    question: Which benefits check templates are available?
  phrasing_ops: 1
  slug: silna-v1benefitschecktemplatesresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1BulkExportResource API from Silna — 2 operation(s) for v1bulkexportresource.
  name: Silna V1BulkExportResource API
  phrasing_intents:
  - id: V1BulkExportResource.get
    intent: Get a bulk export
    question: Has my bulk export finished?
  - id: V1BulkExportResource.post
    intent: Start a bulk export
    question: How do I export a large amount of data in bulk?
  phrasing_ops: 2
  slug: silna-v1bulkexportresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1CliniciansResource API from Silna — 1 operation(s) for v1cliniciansresource.
  name: Silna V1CliniciansResource API
  phrasing_intents:
  - id: V1CliniciansResource.get
    intent: List a provider's clinicians
    question: Which clinicians work for a given provider?
  phrasing_ops: 1
  slug: silna-v1cliniciansresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ContractResource API from Silna — 1 operation(s) for v1contractresource.
  name: Silna V1ContractResource API
  phrasing_intents:
  - id: V1ContractResource.get
    intent: Get a payor contract
    question: What does a particular payor contract cover?
  - id: V1ContractResource.patch
    intent: Update a payor contract
    question: How do I change which insurance types a payor contract covers?
  phrasing_ops: 2
  slug: silna-v1contractresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ContractsResource API from Silna — 1 operation(s) for v1contractsresource.
  name: Silna V1ContractsResource API
  phrasing_intents:
  - id: V1ContractsResource.get
    intent: List payor contracts
    question: Which payor contracts exist for a given provider or MSO?
  - id: V1ContractsResource.post
    intent: Create a payor contract
    question: How do I create a contract between a payor and a provider?
  phrasing_ops: 2
  slug: silna-v1contractsresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1DocumentValidationBatchDocumentValidationsResource API from Silna — 1 operation(s) for v1documentvalidationbatchdocumentvalidationsresource.
  name: Silna V1DocumentValidationBatchDocumentValidationsResource API
  phrasing_intents:
  - id: V1DocumentValidationBatchDocumentValidationsResource.get
    intent: List validations in a document validation batch
    question: Which documents were validated in a document validation batch?
  phrasing_ops: 1
  slug: silna-v1documentvalidationbatchdocumentvalidationsresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1DocumentValidationBatchResource API from Silna — 1 operation(s) for v1documentvalidationbatchresource.
  name: Silna V1DocumentValidationBatchResource API
  phrasing_intents:
  - id: V1DocumentValidationBatchResource.get
    intent: Get a document validation batch
    question: Has a batch of document validations finished?
  phrasing_ops: 1
  slug: silna-v1documentvalidationbatchresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1DocumentValidationResource API from Silna — 1 operation(s) for v1documentvalidationresource.
  name: Silna V1DocumentValidationResource API
  phrasing_intents:
  - id: V1DocumentValidationResource.get
    intent: Get a document validation result
    question: Has the validation of a document I uploaded finished?
  phrasing_ops: 1
  slug: silna-v1documentvalidationresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1EscalationsResource API from Silna — 1 operation(s) for v1escalationsresource.
  name: Silna V1EscalationsResource API
  phrasing_intents:
  - id: V1EscalationsResource.get
    intent: List escalation requests
    question: Which escalation requests are open for a patient?
  phrasing_ops: 1
  slug: silna-v1escalationsresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1FileResource API from Silna — 2 operation(s) for v1fileresource.
  name: Silna V1FileResource API
  phrasing_intents:
  - id: V1FileResource.get
    intent: Get a public file
    question: How do I download a file I uploaded to Silna?
  - id: V1FileResource.post
    intent: Upload a file
    question: How do I upload a file so it can be shared publicly?
  phrasing_ops: 2
  slug: silna-v1fileresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1GetPayorResource API from Silna — 1 operation(s) for v1getpayorresource.
  name: Silna V1GetPayorResource API
  phrasing_intents:
  - id: V1GetPayorResource.get
    intent: Get a payor's details
    question: What are the details of a payor?
  phrasing_ops: 1
  slug: silna-v1getpayorresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PatientDiagnosisResource API from Silna — 2 operation(s) for v1patientdiagnosisresource.
  name: Silna V1PatientDiagnosisResource API
  phrasing_intents:
  - id: V1PatientDiagnosisResource.get
    intent: Get a patient diagnosis
    question: How do I look up a patient's diagnosis by its ID?
  - id: V1PatientDiagnosisResource.post
    intent: Add a diagnosis to a patient
    question: How do I add an ICD-10 diagnosis code to a patient?
  phrasing_ops: 2
  slug: silna-v1patientdiagnosisresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PatientNotesResource API from Silna — 1 operation(s) for v1patientnotesresource.
  name: Silna V1PatientNotesResource API
  phrasing_intents:
  - id: V1PatientNotesResource.get
    intent: List a patient's notes
    question: What notes have been recorded for a patient?
  - id: V1PatientNotesResource.post
    intent: Add a note to a patient
    question: How do I add a note to a patient's record?
  phrasing_ops: 2
  slug: silna-v1patientnotesresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PatientPlaceOfServicesResource API from Silna — 2 operation(s) for v1patientplaceofservicesresource.
  name: Silna V1PatientPlaceOfServicesResource API
  phrasing_intents:
  - id: V1PatientPlaceOfServicesResource.post
    intent: Record where a patient received care
    question: How do I record a patient's place of service for billing?
  - id: V1PatientPlaceOfServicesResource.get
    intent: Get a patient's place of service
    question: Where did a patient receive care?
  phrasing_ops: 2
  slug: silna-v1patientplaceofservicesresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PatientPlanBenefitsChecksResource API from Silna — 1 operation(s) for v1patientplanbenefitschecksresource.
  name: Silna V1PatientPlanBenefitsChecksResource API
  phrasing_intents:
  - id: V1PatientPlanBenefitsChecksResource.get
    intent: List benefits checks for a patient plan
    question: What benefits checks have been run against a patient's plan?
  phrasing_ops: 1
  slug: silna-v1patientplanbenefitschecksresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PatientPlanPriorAuthorizationsResource API from Silna — 1 operation(s) for v1patientplanpriorauthorizationsresource.
  name: Silna V1PatientPlanPriorAuthorizationsResource API
  phrasing_intents:
  - id: V1PatientPlanPriorAuthorizationsResource.get
    intent: List prior authorizations for a patient plan
    question: What prior authorizations are on file for a patient plan?
  phrasing_ops: 1
  slug: silna-v1patientplanpriorauthorizationsresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PatientPlanResource API from Silna — 2 operation(s) for v1patientplanresource.
  name: Silna V1PatientPlanResource API
  phrasing_intents:
  - id: V1PatientPlanResource.get
    intent: Get a patient insurance plan
    question: How do I look up a patient's insurance plan by its ID?
  - id: V1PatientPlanResource.patch
    intent: Update a patient insurance plan
    question: Can I change the start date of an existing patient plan?
  - id: V1PatientPlanResource.delete
    intent: Delete a patient insurance plan
    question: How do I remove a patient's insurance plan?
  - id: V1PatientPlanResource.post
    intent: Create a patient insurance plan
    question: How do I add a patient's insurance plan to the system?
  - id: V1PatientPlanResource.put
    intent: Replace a patient insurance plan
    question: How do I overwrite a patient plan with new coverage details?
  phrasing_ops: 5
  slug: silna-v1patientplanresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PatientPlansResource API from Silna — 1 operation(s) for v1patientplansresource.
  name: Silna V1PatientPlansResource API
  phrasing_intents:
  - id: V1PatientPlansResource.get
    intent: List a patient's treatment plans
    question: What treatment plans are on file for a patient?
  phrasing_ops: 1
  slug: silna-v1patientplansresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PatientResource API from Silna — 1 operation(s) for v1patientresource.
  name: Silna V1PatientResource API
  phrasing_intents:
  - id: V1PatientResource.get
    intent: Get a patient record
    question: How do I look up a patient's record by ID?
  - id: V1PatientResource.patch
    intent: Update a patient record
    question: How do I update a patient's address or date of birth?
  - id: V1PatientResource.delete
    intent: Delete a patient record
    question: How do I delete a patient record?
  phrasing_ops: 3
  slug: silna-v1patientresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PatientsResource API from Silna — 1 operation(s) for v1patientsresource.
  name: Silna V1PatientsResource API
  phrasing_intents:
  - id: V1PatientsResource.get
    intent: List patients
    question: Which patients are registered in my practice?
  - id: V1PatientsResource.post
    intent: Create a patient record
    question: How do I add a new patient to my practice's records?
  - id: V1PatientsResource.put
    intent: Create or update a patient
    question: How do I add a new patient to my practice?
  phrasing_ops: 3
  slug: silna-v1patientsresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PayorDetectionRunResource API from Silna — 2 operation(s) for v1payordetectionrunresource.
  name: Silna V1PayorDetectionRunResource API
  phrasing_intents:
  - id: V1PayorDetectionRunResource.get
    intent: Get a payor detection run
    question: Has the payor detection run finished?
  - id: V1PayorDetectionRunResource.post
    intent: Run payor detection for a patient
    question: How do I detect insurance payors for a patient?
  phrasing_ops: 2
  slug: silna-v1payordetectionrunresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PayorInferenceResource API from Silna — 2 operation(s) for v1payorinferenceresource.
  name: Silna V1PayorInferenceResource API
  phrasing_intents:
  - id: V1PayorInferenceResource.get
    intent: Get a payor inference result
    question: What does a specific payor inference result say about a patient's insurance?
  - id: V1PayorInferenceResource.post
    intent: Infer a patient's payor from text
    question: How do I infer a patient's insurance payer from a text description?
  phrasing_ops: 2
  slug: silna-v1payorinferenceresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PayorPlansResource API from Silna — 1 operation(s) for v1payorplansresource.
  name: Silna V1PayorPlansResource API
  phrasing_intents:
  - id: V1PayorPlansResource.get
    intent: List a payor's plans
    question: Which plans are available to a payor?
  phrasing_ops: 1
  slug: silna-v1payorplansresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PayorsResource API from Silna — 1 operation(s) for v1payorsresource.
  name: Silna V1PayorsResource API
  phrasing_intents:
  - id: V1PayorsResource.get
    intent: List payors
    question: Which payors have been set up in Silna?
  phrasing_ops: 1
  slug: silna-v1payorsresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PriorAuthorizationCompletedResource API from Silna — 1 operation(s) for v1priorauthorizationcompletedresource.
  name: Silna V1PriorAuthorizationCompletedResource API
  phrasing_intents:
  - id: V1PriorAuthorizationCompletedResource.post
    intent: Record a completed prior authorization
    question: How do I mark a prior authorization as completed?
  phrasing_ops: 1
  slug: silna-v1priorauthorizationcompletedresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PriorAuthorizationCompleteRequestResource API from Silna — 1 operation(s) for v1priorauthorizationcompleterequestresource.
  name: Silna V1PriorAuthorizationCompleteRequestResource API
  phrasing_intents:
  - id: V1PriorAuthorizationCompleteRequestResource.post
    intent: Complete a prior authorization
    question: How do I mark a prior authorization as complete?
  phrasing_ops: 1
  slug: silna-v1priorauthorizationcompleterequestresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PriorAuthorizationRecordApprovalResource API from Silna — 1 operation(s) for v1priorauthorizationrecordapprovalresource.
  name: Silna V1PriorAuthorizationRecordApprovalResource API
  phrasing_intents:
  - id: V1PriorAuthorizationRecordApprovalResource.post
    intent: Record approval for a prior authorization
    question: How do I record that a prior authorization has been approved?
  phrasing_ops: 1
  slug: silna-v1priorauthorizationrecordapprovalresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1PriorAuthorizationResource API from Silna — 2 operation(s) for v1priorauthorizationresource.
  name: Silna V1PriorAuthorizationResource API
  phrasing_intents:
  - id: V1PriorAuthorizationResource.get
    intent: Get a prior authorization
    question: What is the status of a prior authorization I requested?
  - id: V1PriorAuthorizationResource.patch
    intent: Update a prior authorization
    question: Can I change the treatment codes on a prior authorization?
  - id: V1PriorAuthorizationResource.delete
    intent: Abort a prior authorization
    question: How do I cancel a prior authorization request?
  - id: V1PriorAuthorizationResource.post
    intent: Request a prior authorization
    question: How do I request a prior authorization for a patient?
  phrasing_ops: 4
  slug: silna-v1priorauthorizationresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ProviderGroupResource API from Silna — 1 operation(s) for v1providergroupresource.
  name: Silna V1ProviderGroupResource API
  phrasing_intents:
  - id: V1ProviderGroupResource.get
    intent: Get a provider group
    question: What does a provider group contain?
  phrasing_ops: 1
  slug: silna-v1providergroupresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ProviderGroupsResource API from Silna — 1 operation(s) for v1providergroupsresource.
  name: Silna V1ProviderGroupsResource API
  phrasing_intents:
  - id: V1ProviderGroupsResource.get
    intent: List provider groups
    question: Which provider groups exist in Silna?
  phrasing_ops: 1
  slug: silna-v1providergroupsresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ProviderPayorsResource API from Silna — 1 operation(s) for v1providerpayorsresource.
  name: Silna V1ProviderPayorsResource API
  phrasing_intents:
  - id: V1ProviderPayorsResource.get
    intent: List provider payors
    question: Which payors are contracted with my provider?
  phrasing_ops: 1
  slug: silna-v1providerpayorsresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ProviderPlaceOfServicesResource API from Silna — 1 operation(s) for v1providerplaceofservicesresource.
  name: Silna V1ProviderPlaceOfServicesResource API
  phrasing_intents:
  - id: V1ProviderPlaceOfServicesResource.get
    intent: Get a provider place of service
    question: What is the name and address of a provider's place of service?
  phrasing_ops: 1
  slug: silna-v1providerplaceofservicesresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ProviderResource API from Silna — 1 operation(s) for v1providerresource.
  name: Silna V1ProviderResource API
  phrasing_intents:
  - id: V1ProviderResource.get
    intent: Get a provider
    question: How do I look up a provider by ID?
  phrasing_ops: 1
  slug: silna-v1providerresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ProviderServiceLocationsResource API from Silna — 1 operation(s) for v1providerservicelocationsresource.
  name: Silna V1ProviderServiceLocationsResource API
  phrasing_intents:
  - id: V1ProviderServiceLocationsResource.get
    intent: List a provider's service locations
    question: Which service locations does a provider operate?
  phrasing_ops: 1
  slug: silna-v1providerservicelocationsresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ProvidersResource API from Silna — 1 operation(s) for v1providersresource.
  name: Silna V1ProvidersResource API
  phrasing_intents:
  - id: V1ProvidersResource.get
    intent: List payment providers
    question: Which payment providers are available?
  phrasing_ops: 1
  slug: silna-v1providersresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ServiceLocationByIdResource API from Silna — 1 operation(s) for v1servicelocationbyidresource.
  name: Silna V1ServiceLocationByIdResource API
  phrasing_intents:
  - id: V1ServiceLocationByIdResource.get
    intent: Get a service location
    question: What details are stored for one service location?
  phrasing_ops: 1
  slug: silna-v1servicelocationbyidresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ServiceLocationProviderPlaceOfServicesResource API from Silna — 1 operation(s) for v1servicelocationproviderplaceofservicesresource.
  name: Silna V1ServiceLocationProviderPlaceOfServicesResource API
  phrasing_intents:
  - id: V1ServiceLocationProviderPlaceOfServicesResource.get
    intent: List a service location's provider places of service
    question: Which places of service does a provider offer at a service location?
  phrasing_ops: 1
  slug: silna-v1servicelocationproviderplaceofservicesresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V1ServiceLocationsResource API from Silna — 1 operation(s) for v1servicelocationsresource.
  name: Silna V1ServiceLocationsResource API
  phrasing_intents:
  - id: V1ServiceLocationsResource.post
    intent: Create a service location
    question: How do I add a new service location for a provider?
  phrasing_ops: 1
  slug: silna-v1servicelocationsresource-api
- baseURL: https://app.silnahealth.com/api
  baseurl_source: declared
  description: The V2BenefitsCheckResource API from Silna — 1 operation(s) for v2benefitscheckresource.
  name: Silna V2BenefitsCheckResource API
  phrasing_intents:
  - id: V2BenefitsCheckResource.get
    intent: Get a benefits check
    question: How do I retrieve a benefits check by its ID?
  phrasing_ops: 1
  slug: silna-v2benefitscheckresource-api
artifact_total: 91
collections:
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource API
  slug: open-silna-oldv1priorauthorizationresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1BenefitsCheckReportResource API
  slug: open-silna-v1benefitscheckreportresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1BenefitsCheckResource API
  slug: open-silna-v1benefitscheckresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1BenefitsCheckTemplatesResource API
  slug: open-silna-v1benefitschecktemplatesresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1BulkExportResource API
  slug: open-silna-v1bulkexportresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1CliniciansResource API
  slug: open-silna-v1cliniciansresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ContractResource API
  slug: open-silna-v1contractresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ContractsResource API
  slug: open-silna-v1contractsresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1DocumentValidationBatchDocumentValidationsResource API
  slug: open-silna-v1documentvalidationbatchdocumentvalidationsresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1DocumentValidationBatchResource API
  slug: open-silna-v1documentvalidationbatchresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1DocumentValidationResource API
  slug: open-silna-v1documentvalidationresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1EscalationsResource API
  slug: open-silna-v1escalationsresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1FileResource API
  slug: open-silna-v1fileresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1GetPayorResource API
  slug: open-silna-v1getpayorresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PatientDiagnosisResource API
  slug: open-silna-v1patientdiagnosisresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PatientNotesResource API
  slug: open-silna-v1patientnotesresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PatientPlaceOfServicesResource API
  slug: open-silna-v1patientplaceofservicesresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PatientPlanBenefitsChecksResource API
  slug: open-silna-v1patientplanbenefitschecksresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PatientPlanPriorAuthorizationsResource API
  slug: open-silna-v1patientplanpriorauthorizationsresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PatientPlanResource API
  slug: open-silna-v1patientplanresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PatientPlansResource API
  slug: open-silna-v1patientplansresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PatientResource API
  slug: open-silna-v1patientresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PatientsResource API
  slug: open-silna-v1patientsresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PayorDetectionRunResource API
  slug: open-silna-v1payordetectionrunresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PayorInferenceResource API
  slug: open-silna-v1payorinferenceresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PayorPlansResource API
  slug: open-silna-v1payorplansresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PayorsResource API
  slug: open-silna-v1payorsresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PriorAuthorizationCompletedResource API
  slug: open-silna-v1priorauthorizationcompletedresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PriorAuthorizationCompleteRequestResource API
  slug: open-silna-v1priorauthorizationcompleterequestresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PriorAuthorizationRecordApprovalResource API
  slug: open-silna-v1priorauthorizationrecordapprovalresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1PriorAuthorizationResource API
  slug: open-silna-v1priorauthorizationresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ProviderGroupResource API
  slug: open-silna-v1providergroupresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ProviderGroupsResource API
  slug: open-silna-v1providergroupsresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ProviderPayorsResource API
  slug: open-silna-v1providerpayorsresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ProviderPlaceOfServicesResource API
  slug: open-silna-v1providerplaceofservicesresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ProviderResource API
  slug: open-silna-v1providerresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ProviderServiceLocationsResource API
  slug: open-silna-v1providerservicelocationsresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ProvidersResource API
  slug: open-silna-v1providersresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ServiceLocationByIdResource API
  slug: open-silna-v1servicelocationbyidresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ServiceLocationProviderPlaceOfServicesResource API
  slug: open-silna-v1servicelocationproviderplaceofservicesresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V1ServiceLocationsResource API
  slug: open-silna-v1servicelocationsresource-api
- collection_type: open
  name: Silna Public OldV1PriorAuthorizationResource V2BenefitsCheckResource API
  slug: open-silna-v2benefitscheckresource-api
common:
- group: other
  href: https://artifacts.apis.io/silna/capabilities/silna-capability-edges.yml
  title: Silna Business Capability Map
  type: CapabilityMap
  url: capabilities/silna-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/silna/security/silna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silna-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/silna/authentication/silna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/silna-authentication.yml
- group: design
  href: https://artifacts.apis.io/silna/errors/silna-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/silna-problem-types.yml
- group: design
  href: https://artifacts.apis.io/silna/conventions/silna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/silna-conventions.yml
- group: design
  href: https://artifacts.apis.io/silna/conventions/silna-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/silna-conventions.yml
- group: operate
  href: https://artifacts.apis.io/silna/rate-limits/silna-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/silna-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/silna/lifecycle/silna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/silna-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/silna/conformance/silna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silna-conformance.yml
- group: auth
  href: https://artifacts.apis.io/silna/conformance/silna-conformance.yml
  title: ''
  type: Compliance
  url: conformance/silna-conformance.yml
- group: auth
  href: https://artifacts.apis.io/silna/security/silna-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/silna-trust-center.yml
- group: design
  href: https://artifacts.apis.io/silna/data-model/silna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/silna-data-model.yml
- group: agent
  href: https://artifacts.apis.io/silna/mcp/silna-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/silna-mcp.yml
- group: agent
  href: https://artifacts.apis.io/silna/well-known/silna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/silna-well-known.yml
- group: other
  href: https://artifacts.apis.io/silna/overlays/silna-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/silna-openapi-overlay.yaml
- group: start
  href: https://artifacts.apis.io/silna/sandbox/silna-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/silna-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/silna/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silna-health
- group: company
  title: ''
  type: Website
  url: https://www.silnahealth.com/
- group: start
  title: ''
  type: Portal
  url: https://app.silnahealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.silnahealth.com/api-reference/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silnahealth.com/api-reference/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.silnahealth.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.silnahealth.com/api-reference/overview
- group: start
  title: ''
  type: SignUp
  url: https://app.silnahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://engineering.silnahealth.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.silnahealth.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silnahealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.silnahealth.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: mailto:support@silnahealth.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/silna-health
- group: company
  title: ''
  type: Twitter
  url: https://x.com/SilnaHealth/
- group: commercial
  href: https://artifacts.apis.io/silna/terms/silna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/silna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/silna/privacy/silna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/silna/eligibility/silna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/silna-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/silna/ai-preferences/silna-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/silna-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/silna/data-license/silna-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/silna-data-license.yml
created: '2026-07-17'
description: Silna Health is a healthcare automation platform that handles prior authorizations, benefit checks, eligibility verification, and insurance monitoring upfront so providers can confirm patients are clear to receive care. Its Public API (OpenAPI 3.0.2, Bearer-authenticated) exposes patients, patient plans, payors, providers, service locations, benefits checks, eligibility, prior authorizations, document validation, payor detection, escalations, and bulk export across 63 operations, with cursor pagination, idempotency keys, source ids, and per-minute rate limiting. Silna is SOC 2 Type II certified (via Vanta) and HIPAA compliant, and was surfaced as a portfolio company of Accel and Bain Capital Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/silna.png
layout: provider
modified: '2026-07-21'
name: Silna
nav: Providers
network: true
overview: 'Silna publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including OldV1PriorAuthorizationResource API, V1BenefitsCheckReportResource API, V1BenefitsCheckResource API, and 39 more. Tagged areas include Company, Automation, Healthcare, Prior Authorization, and Benefits Check.


  The Silna catalog on APIs.io includes 1 Spectral governance ruleset.


  Silna''s developer surface includes authentication, sandbox, developer portal, documentation, API reference, getting-started guide, signup flow, and 30 more developer resources.'
random_paper: 15
rate_limits:
- limit_count: 2
  name: Silna Rate Limits
  slug: silna-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Silna API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 7
  slug: silna-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 16.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.02
  coverage:
    artifact_dirs: 33
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 56.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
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
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/silna/silna-2026-08-17T081856.png
security:
- kind: authentication
  name: Silna Authentication
  slug: silna-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Silna Domain Security
  slug: silna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Silna Trust Center
  slug: silna-trust-center
  summary_line: SOC 2 Type II, HIPAA
skill_count: 2
skills:
- name: silna-run-benefits-check
  slug: silna-run-benefits-check
  url: https://artifacts.apis.io/silna/skills/silna-run-benefits-check.md
- name: silna-submit-prior-authorization
  slug: silna-submit-prior-authorization
  url: https://artifacts.apis.io/silna/skills/silna-submit-prior-authorization.md
slug: silna
tags:
- Company
- Automation
- Healthcare
- Prior Authorization
- Benefits Check
- Eligibility
- Insurance
- Revenue Cycle
website: https://www.silnahealth.com/
---
