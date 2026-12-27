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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 153
  human_in_the_loop: 2
  name: Loadsmart Agentic Access
  operation_count: 290
  slug: loadsmart-agentic-access
  summary_line: 290 operations · 153 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Appointments API from Loadsmart — 10 operation(s) for appointments.
  name: Loadsmart Appointments API
  phrasing_intents:
  - id: getManyBaseAppointmentControllerAppointment
    intent: List dock appointments
    question: What appointments are scheduled at a yard this week?
  - id: createOneBaseAppointmentControllerAppointment
    intent: Schedule a dock appointment
    question: How do I book a truck appointment at a dock?
  - id: AppointmentController_getAppointmentRequirements
    intent: Check appointment scheduling requirements
    question: What do I need to know before scheduling an appointment at a warehouse?
  - id: getOneBaseAppointmentControllerAppointment
    intent: Get a dock appointment
    question: What are the details of one dock appointment?
  - id: deleteOneBaseAppointmentControllerAppointment
    intent: Delete a dock appointment
    question: How do I cancel a scheduled dock appointment?
  - id: updateOneBaseAppointmentControllerAppointment
    intent: Update a dock appointment
    question: Can I change the start time of an existing appointment?
  - id: AppointmentController_getPublicAppointmentDetails
    intent: Get public appointment details
    question: Can a carrier view an appointment's public details?
  - id: AppointmentController_setEta
    intent: Set an appointment's estimated arrival time
    question: How do I update a carrier's estimated time of arrival?
  phrasing_ops: 15
  slug: loadsmart-appointments-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Asset Container API from Loadsmart — 5 operation(s) for asset container.
  name: Loadsmart Asset Container API
  phrasing_intents:
  - id: getOneBaseAssetContainerControllerAssetContainer
    intent: Get an asset container
    question: What is the type and state of a container?
  - id: updateOneBaseAssetContainerControllerAssetContainer
    intent: Update an asset container
    question: Can I change the type or state of a container?
  - id: deleteOneBaseAssetContainerControllerAssetContainer
    intent: Delete an asset container
    question: How do I remove a container from the yard?
  - id: getManyBaseAssetContainerControllerAssetContainer
    intent: List asset containers
    question: Which containers are still in the yard?
  - id: createOneBaseAssetContainerControllerAssetContainer
    intent: Create an asset container
    question: How do I add a new container to a yard?
  - id: AssetContainerController_getEvents
    intent: List events on a container
    question: What events have happened on a container?
  - id: AssetContainerController_getYardEvents
    intent: List yard events for a container
    question: What yard events are recorded for a container?
  - id: AssetContainerController_createEvent
    intent: Record an event on a container
    question: How do I log an event on a container?
  phrasing_ops: 8
  slug: loadsmart-asset-container-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Asset Visit API from Loadsmart — 10 operation(s) for asset visit.
  name: Loadsmart Asset Visit API
  phrasing_intents:
  - id: createOneBaseAssetVisitControllerAssetVisit
    intent: Schedule a trailer appointment
    question: How do I schedule a trailer appointment at a warehouse?
  - id: getManyBaseAssetVisitControllerAssetVisit
    intent: List asset visits for a container
    question: What appointments are scheduled for a trailer or container at a warehouse?
  - id: updateOneBaseAssetVisitControllerAssetVisit
    intent: Update an asset visit
    question: Can I change the license plate or DOT number on a visit?
  - id: getOneBaseAssetVisitControllerAssetVisit
    intent: Get one asset visit
    question: What are the details of a single trailer appointment?
  - id: deleteOneBaseAssetVisitControllerAssetVisit
    intent: Delete an asset visit
    question: How do I cancel a trailer appointment?
  - id: AssetVisitController_createAssetVisitEvent
    intent: Record an asset visit event
    question: How do I log a trailer's arrival or departure from a facility dock?
  - id: AssetVisitController_getAssetVisitEvents
    intent: List events for a visit
    question: What events have happened on a trailer visit?
  - id: AssetVisitController_getArrivalAssetContainerForVisit
    intent: Get the trailer that arrived for a visit
    question: Which trailer actually arrived for a visit?
  phrasing_ops: 13
  slug: loadsmart-asset-visit-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Audit Log API from Loadsmart — 1 operation(s) for audit log.
  name: Loadsmart Audit Log API
  phrasing_intents:
  - id: AuditLogController_search
    intent: Get the audit log for an object
    question: Who changed a shipment or facility recently?
  phrasing_ops: 1
  slug: loadsmart-audit-log-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Authentication API from Loadsmart — 4 operation(s) for authentication.
  name: Loadsmart Authentication API
  phrasing_intents:
  - id: AuthController_login
    intent: Log in to the authentication API
    question: How do I authenticate a user against the Opendock Nova auth API?
  - id: AuthController_refresh
    intent: Refresh the authentication token
    question: How do I get a new access token without resending my password?
  - id: AuthController_getProfile
    intent: Get the logged-in user's profile
    question: What profile details are available for the user I'm logged in as?
  - id: getAuthMe
    intent: Get the current user's authentication details
    question: Which user am I authenticated as right now?
  phrasing_ops: 4
  slug: loadsmart-authentication-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: This API allows third parties to create, list, retrieve and accept bids.
  name: Loadsmart Bids API
  phrasing_intents:
  - id: getApiV2LoadOffersBids
    intent: List bids on load offers
    question: Which bids have been made on a load offer?
  - id: postApiV2LoadOffersBids
    intent: Bid on a load offer
    question: How do I bid on a load offer?
  - id: getApiV2LoadOffersBidsByBidId
    intent: Get one bid on a load offer
    question: What price did a particular bid on a load offer offer?
  - id: postApiV2LoadOffersBidsByBidIdAccept
    intent: Accept a bid on a load offer
    question: How do I accept a bid a carrier made on a load offer?
  phrasing_ops: 4
  slug: loadsmart-bids-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The BOL API from Loadsmart — 3 operation(s) for bol.
  name: Loadsmart BOL API
  phrasing_intents:
  - id: BolController_create
    intent: Create a bill of lading for an appointment
    question: How do I create a bill of lading for a scheduled appointment?
  - id: BolController_getByAppointmentId
    intent: Get a bill of lading by appointment
    question: What bill of lading was issued for a given appointment?
  - id: BolController_get
    intent: Get a bill of lading by ID
    question: How do I fetch a bill of lading using its ID?
  phrasing_ops: 3
  slug: loadsmart-bol-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: Manages new capacity. A capacity is a truck that is empty and it's location.
  name: Loadsmart Capacity API
  phrasing_intents:
  - id: postApiV2Capacity
    intent: Record available truck capacity
    question: How do I tell Loadsmart how many empty truck positions I have?
  - id: deleteApiV2CapacityByCapacityRefNumber
    intent: Delete a capacity record
    question: How do I remove a capacity record I reported?
  phrasing_ops: 2
  slug: loadsmart-capacity-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: This API allows partners to request integration for Carriers and also manage Carrier's information. The usage of this API is detailed at https://developer.loadsmart.com/carrier-integrations/how-tos/ho
  name: Loadsmart Carrier API
  phrasing_intents:
  - id: getApiV2CarrierSearch
    intent: Search a carrier by MC or DOT number
    question: How do I look up a carrier's details using its MC number?
  - id: getApiV2CarrierIntegrations
    intent: List a carrier's Loadsmart integrations
    question: Which Loadsmart integrations has my carrier account set up?
  - id: postApiV2CarrierIntegrationRequest
    intent: Request integration for a carrier
    question: How do I integrate a new carrier into Loadsmart?
  - id: getApiV2CarrierIntegrationRequest
    intent: Check a carrier integration request
    question: Has my carrier integration request been approved yet?
  - id: getApiV2CarrierIntegrationRequestById
    intent: Check a carrier integration request
    question: Has my carrier integration request been accepted?
  - id: postApiV2CarrierDocuments
    intent: Upload a carrier document
    question: How do I upload a W9 or insurance certificate for a carrier?
  - id: getApiV2CarrierDrivers
    intent: List a carrier's drivers
    question: Who are the drivers on my carrier account?
  - id: postApiV2CarrierDrivers
    intent: Add a driver to a carrier
    question: How do I add a new driver to a carrier account?
  phrasing_ops: 11
  slug: loadsmart-carrier-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Carrier Companies API from Loadsmart — 2 operation(s) for carrier companies.
  name: Loadsmart Carrier Companies API
  phrasing_intents:
  - id: getManyBaseCompanyControllerCompany
    intent: List carrier companies
    question: Which motor carriers and freight brokers are in my LoadSmart account?
  - id: createOneBaseCompanyControllerCompany
    intent: Create a carrier company record
    question: How do I add a new carrier company to my Opendock account?
  - id: getOneBaseCompanyControllerCompany
    intent: Get a carrier company
    question: What details are stored for one carrier company?
  phrasing_ops: 3
  slug: loadsmart-carrier-companies-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Carrier Users API from Loadsmart — 8 operation(s) for carrier users.
  name: Loadsmart Carrier Users API
  phrasing_intents:
  - id: getManyBaseCarrierControllerUser
    intent: List carriers
    question: Which carriers are on my favorite list?
  - id: createOneBaseCarrierControllerUser
    intent: Add a carrier user
    question: How do I add a new carrier user to my account?
  - id: CarrierController_getManyBooked
    intent: List carriers booked on my schedule
    question: Which carriers are booked on my schedule right now?
  - id: CarrierController_getOrgCarrierSettingsOrg
    intent: Get org carrier settings for a carrier
    question: What org carrier settings are configured for a carrier?
  - id: CarrierController_updateOrgCarrierSettings
    intent: Update org carrier settings for a carrier
    question: How do I change the org carrier settings for a carrier?
  - id: CarrierController_getOrgCarrierSettingsCarrier
    intent: Get a carrier user's settings
    question: Can I read the user settings for a carrier user ID?
  - id: CarrierController_getCarrierPreviewToken
    intent: Get a preview token for a carrier
    question: How do I get a preview token for a carrier?
  - id: CarrierController_getCarrierSettings
    intent: Get my carrier settings
    question: What are my carrier settings?
  phrasing_ops: 12
  slug: loadsmart-carrier-users-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: Data entities store the actual values submitted through Forms. Each form submission creates multiple Data records - one for each Form Field with a value. These records maintain the relationship betwee
  name: Loadsmart Custom Forms - Data API
  phrasing_intents:
  - id: getOneBaseCustomFormDataControllerCustomFormData
    intent: Get one custom form submission
    question: How do I read a single custom form submission by ID?
  - id: updateOneBaseCustomFormDataControllerCustomFormData
    intent: Update a custom form submission
    question: How do I change the value stored in a custom form submission?
  - id: deleteOneBaseCustomFormDataControllerCustomFormData
    intent: Delete a custom form submission
    question: How do I delete a custom form submission?
  - id: getManyBaseCustomFormDataControllerCustomFormData
    intent: List custom form data
    question: Can I list form data for custom forms submitted by drivers?
  - id: createOneBaseCustomFormDataControllerCustomFormData
    intent: Submit a custom form value
    question: How do I submit a value for a custom form field on an object?
  - id: createManyBaseCustomFormDataControllerCustomFormData
    intent: Submit many custom form values at once
    question: Can I submit several custom form values in one request?
  phrasing_ops: 6
  slug: loadsmart-custom-forms-data-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: 'Fields are global definitions that specify fundamental attributes like data type (text, number, dropdown, etc.), validation rules, and base properties. Fields are organization-wide resources that can '
  name: Loadsmart Custom Forms - Fields API
  phrasing_intents:
  - id: createOneBaseFieldControllerField
    intent: Create a custom form field
    question: How do I add a custom text field to a LoadSmart custom form?
  - id: getManyBaseFieldControllerField
    intent: List custom form fields
    question: What fields are defined on my custom forms?
  - id: updateOneBaseFieldControllerField
    intent: Update a custom form field
    question: How do I rename or change the type of an existing form field?
  - id: getOneBaseFieldControllerField
    intent: Get a custom form field
    question: How do I look up one custom form field by ID?
  - id: deleteOneBaseFieldControllerField
    intent: Delete a custom form field
    question: How do I remove a field from a custom form?
  phrasing_ops: 5
  slug: loadsmart-custom-forms-fields-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: Flows define the sequence and logic of form presentation. Each Flow must have a primary "fromForm" and may optionally include a secondary "formTo" that appears after the first form is completed. Flows
  name: Loadsmart Custom Forms - Flows API
  phrasing_intents:
  - id: createOneBaseFlowControllerFlow
    intent: Create a custom form flow
    question: How do I create a new flow that starts from a specific form?
  - id: getManyBaseFlowControllerFlow
    intent: List custom form flows
    question: Which custom form flows are set up for my warehouse?
  - id: updateOneBaseFlowControllerFlow
    intent: Update a custom form flow
    question: Can I change the form a flow starts from?
  - id: getOneBaseFlowControllerFlow
    intent: Get a custom form flow
    question: What form does a particular flow start from?
  - id: deleteOneBaseFlowControllerFlow
    intent: Delete a custom form flow
    question: Can I delete a custom form flow I no longer use?
  phrasing_ops: 5
  slug: loadsmart-custom-forms-flows-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: Form Fields are instances of global Field definitions within a specific Form. While Fields define the data type and general properties, Form Fields customize these instances with form-specific attribu
  name: Loadsmart Custom Forms - Form Fields API
  phrasing_intents:
  - id: createOneBaseFormFieldControllerFormField
    intent: Add a field to a custom form
    question: How do I add a new field to a custom form?
  - id: getManyBaseFormFieldControllerFormField
    intent: List form fields for custom forms
    question: How do I list all the fields in a customer's custom form?
  - id: updateOneBaseFormFieldControllerFormField
    intent: Update a field on a custom form
    question: Can I change the label of a field on a custom form?
  - id: getOneBaseFormFieldControllerFormField
    intent: Get one field on a custom form
    question: What is the label of one field on a custom form?
  - id: deleteOneBaseFormFieldControllerFormField
    intent: Remove a field from a custom form
    question: How do I remove a field from a custom form?
  phrasing_ops: 5
  slug: loadsmart-custom-forms-form-fields-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: 'Forms are collections of form fields that represent a complete data entry interface. Each Form belongs to a Flow and captures related data points in a structured way. Forms provide the user interface '
  name: Loadsmart Custom Forms - Forms API
  phrasing_intents:
  - id: createOneBaseFormControllerForm
    intent: Create a custom form
    question: How do I create a custom form for a warehouse?
  - id: getManyBaseFormControllerForm
    intent: List custom forms
    question: Which custom forms have I created for my warehouse?
  - id: updateOneBaseFormControllerForm
    intent: Update a custom form
    question: Can I rename or redescribe an existing custom form?
  - id: getOneBaseFormControllerForm
    intent: Get a custom form
    question: What fields does one of my custom forms have?
  - id: deleteOneBaseFormControllerForm
    intent: Delete a custom form
    question: How do I delete a custom form I no longer use?
  - id: FormController_sortFormFields
    intent: Reorder fields in a custom form
    question: How do I change the order of fields in a custom form?
  phrasing_ops: 6
  slug: loadsmart-custom-forms-forms-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: Triggers are event listeners that activate on specific API or UI events. Each Trigger is associated with exactly one Flow. When a Trigger fires, it initiates its associated Flow, which in turn present
  name: Loadsmart Custom Forms - Triggers API
  phrasing_intents:
  - id: WarehouseController_updateLoadTypesCustomForms
    intent: Update custom forms for load types
    question: Can I rename a custom form that triggers on load types?
  - id: WarehouseController_createLoadTypesCustomForms
    intent: Create custom forms for load types
    question: How do I make a custom form appear when a carrier books an appointment for a load type?
  - id: getManyBaseTriggerControllerTrigger
    intent: List custom form triggers
    question: Which custom form triggers are set up for my warehouse?
  - id: createOneBaseTriggerControllerTrigger
    intent: Create a custom form trigger
    question: How do I make a custom form show up when an appointment is booked?
  - id: updateOneBaseTriggerControllerTrigger
    intent: Update a custom form trigger
    question: Can I change the event category a custom form trigger fires on?
  - id: deleteOneBaseTriggerControllerTrigger
    intent: Delete a custom form trigger
    question: How do I stop a custom form trigger from firing?
  - id: getOneBaseTriggerControllerTrigger
    intent: Get a custom form trigger
    question: When is a custom form trigger fired?
  phrasing_ops: 7
  slug: loadsmart-custom-forms-triggers-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Docks API from Loadsmart — 8 operation(s) for docks.
  name: Loadsmart Docks API
  phrasing_intents:
  - id: createOneBaseDockControllerDock
    intent: Create a dock at a facility
    question: How do I add a new dock door to a warehouse's schedule?
  - id: getManyBaseDockControllerDock
    intent: List docks
    question: Which docks are set up at a warehouse?
  - id: updateOneBaseDockControllerDock
    intent: Update a dock
    question: How do I change the instructions or carrier lead time on an existing dock?
  - id: deleteOneBaseDockControllerDock
    intent: Delete a dock
    question: How do I remove a dock I no longer use?
  - id: getOneBaseDockControllerDock
    intent: Get a dock
    question: What are the settings of one specific dock?
  - id: DockController_updateSort
    intent: Save the sort order of docks
    question: How do I reorder the docks in a facility?
  - id: DockController_availability
    intent: Compute a dock's availability
    question: When is a dock open for appointments between two dates?
  - id: postDockByIdGetAvailability
    intent: Check a dock's availability
    question: Is a dock available at a particular time?
  phrasing_ops: 11
  slug: loadsmart-docks-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Documents API from Loadsmart — 2 operation(s) for documents.
  name: Loadsmart Documents API
  phrasing_intents:
  - id: DocumentController_list
    intent: List documents attached to a record
    question: Which documents are attached to a shipment or invoice?
  - id: DocumentController_download
    intent: Download a document
    question: How do I download a document by its ID?
  phrasing_ops: 2
  slug: loadsmart-documents-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Gates API from Loadsmart — 1 operation(s) for gates.
  name: Loadsmart Gates API
  phrasing_intents:
  - id: GatesController_listGatesByWarehouse
    intent: List a warehouse's gates
    question: Which gates are available at a warehouse?
  phrasing_ops: 1
  slug: loadsmart-gates-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  conformant_ops: 1
  description: The General API from Loadsmart — 3 operation(s) for general.
  name: Loadsmart General API
  phrasing_intents:
  - id: AppController_getBase
    intent: Get the Nova welcome message
    question: What greeting does the Nova API return on the root path?
  - id: AppController_getVersion
    intent: Get the Nova version
    question: Which version of Nova is the server running?
  - id: AppController_getAppEnvironment
    intent: Get public app environment data
    question: What public environment data does the Nova app expose?
  phrasing_ops: 3
  slug: loadsmart-general-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: 'This API allows third parties to search and accept available Offers. ## Webhook events There are few webhook events that can be triggered related to Load Offers API. The following example refers to th'
  name: Loadsmart Load Offers API
  phrasing_intents:
  - id: getApiV2LoadOffersOffers
    intent: Search load offers
    question: Which loads are available to carriers in a given radius of a city?
  - id: getApiV2LoadOffersOffersByOfferId
    intent: Retrieve a load offer
    question: What details are in one load offer?
  - id: postApiV2LoadOffersOffersByOfferIdAccept
    intent: Accept a load offer
    question: How do I accept a load offer as a carrier?
  - id: getApiV2LoadOffersOffersByOfferIdRelated
    intent: Search offers related to another offer
    question: What other offers are related to a load offer?
  - id: getApiV2LoadOffersLoads
    intent: List accepted loads
    question: Which loads have I accepted?
  - id: getApiV2LoadOffersLoadsByLoadId
    intent: Retrieve an accepted load
    question: What are the details of one load I accepted?
  - id: deleteApiV2LoadOffersLoadsByLoadId
    intent: Drop an accepted load
    question: How do I drop a load I already accepted?
  - id: getApiV2LoadOffersLoadsByLoadIdRateConfirmation
    intent: Download a load's rate confirmation
    question: Where do I get the rate confirmation PDF for a load?
  phrasing_ops: 14
  slug: loadsmart-load-offers-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Load Type Groups API from Loadsmart — 2 operation(s) for load type groups.
  name: Loadsmart Load Type Groups API
  phrasing_intents:
  - id: LoadTypeGroupController_createLoadTypeGroup
    intent: Create a load type group
    question: How do I group several load types together for unit limits?
  - id: LoadTypeGroupController_getLoadTypeGroups
    intent: List load type groups
    question: Which load type groups exist for my warehouse?
  - id: LoadTypeGroupController_updateLoadTypeGroup
    intent: Update a load type group
    question: Can I change which load types are in a group?
  - id: LoadTypeGroupController_deleteLoadTypeGroup
    intent: Delete a load type group
    question: How do I remove a load type group?
  phrasing_ops: 4
  slug: loadsmart-load-type-groups-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Load Types API from Loadsmart — 4 operation(s) for load types.
  name: Loadsmart Load Types API
  phrasing_intents:
  - id: createOneBaseLoadTypeControllerLoadType
    intent: Create a load type
    question: How do I add a new load type for a warehouse?
  - id: getManyBaseLoadTypeControllerLoadType
    intent: List load types
    question: What load types are available for a warehouse?
  - id: deleteOneBaseLoadTypeControllerLoadType
    intent: Delete a load type
    question: How do I remove a load type we are no longer shipping?
  - id: getOneBaseLoadTypeControllerLoadType
    intent: Get a load type
    question: What equipment and schedule settings does a load type have?
  - id: updateOneBaseLoadTypeControllerLoadType
    intent: Update a load type
    question: Can I change the duration of a load type?
  - id: LoadTypeController_availability
    intent: Check load type availability
    question: When is a load type available for appointments?
  - id: LoadTypeController_getAppointmentCount
    intent: Count appointments per warehouse for a load type
    question: How many appointments are scheduled for a load type at each warehouse?
  phrasing_ops: 7
  slug: loadsmart-load-types-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: This endpoint will be the entrypoint for our integrations. It will receive loads.
  name: Loadsmart Loads API
  phrasing_intents:
  - id: getApiV2LoadsByLoadIdEvents
    intent: List events for a tendered load
    question: Did Loadsmart accept or reject the load I tendered?
  - id: postApiV2LoadsTender
    intent: Tender a load to Loadsmart
    question: How do I tender a spot load to Loadsmart?
  phrasing_ops: 2
  slug: loadsmart-loads-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Metrics API from Loadsmart — 23 operation(s) for metrics.
  name: Loadsmart Metrics API
  phrasing_intents:
  - id: MetricsController_getLoadTypeVolume
    intent: Appointment volume by load type and day
    question: How many appointments are scheduled by load type each day of the week?
  - id: MetricsController_getTimeOfDayVolume
    intent: Appointment volume by time of day
    question: When during the day do most appointments happen?
  - id: MetricsController_getDateVolume
    intent: Appointment volume by date
    question: How many appointments are scheduled on each day?
  - id: MetricsController_getCarrierVolume
    intent: Appointment volume by carrier
    question: Which carriers have the most appointments?
  - id: MetricsController_getAverageDurationByLoadType
    intent: Average appointment duration by load type
    question: How long do appointments typically take for each load type?
  - id: MetricsController_getDayOfWeekVolume
    intent: Average appointment duration by dock and day
    question: How long do appointments take on each day of the week at each dock?
  - id: MetricsController_getStatusVolume
    intent: Average appointment duration by status
    question: How long do appointments spend in each status on average?
  - id: MetricsController_getStatusByDockVolume
    intent: Average appointment duration by dock and status
    question: How long do appointments in each status take at each dock?
  phrasing_ops: 23
  slug: loadsmart-metrics-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Observations API from Loadsmart — 3 operation(s) for observations.
  name: Loadsmart Observations API
  phrasing_intents:
  - id: ObservationController_getObservations
    intent: List observations
    question: What observations have been recorded?
  - id: ObservationController_getObservation
    intent: Get an observation
    question: How do I read one observation?
  - id: ObservationController_createAssetVisit
    intent: Record an asset visit on an observation
    question: How do I record that a trailer arrived at a facility?
  phrasing_ops: 3
  slug: loadsmart-observations-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Orgs API from Loadsmart — 5 operation(s) for orgs.
  name: Loadsmart Orgs API
  phrasing_intents:
  - id: getOneBaseOrgControllerOrg
    intent: Get an organization
    question: How do I look up one organization's details by ID?
  - id: updateOneBaseOrgControllerOrg
    intent: Update an organization
    question: How do I rename an organization or change its settings?
  - id: OrgController_createReportSearch
    intent: Save a new report search for an organization
    question: How do I save a new report search for my organization?
  - id: OrgController_getAllReportSearches
    intent: List an organization's saved report searches
    question: Which saved report searches exist for my organization?
  - id: OrgController_updateReportSearch
    intent: Edit a saved report search
    question: How do I change the name or settings of a saved report search?
  - id: OrgController_deleteReportSearch
    intent: Delete a saved report search
    question: How do I remove a saved report search from my organization?
  - id: OrgController_updateFavoriteCarriers
    intent: Set favorite carriers for an organization
    question: How do I set which carriers are my organization's favorites?
  - id: OrgController_updateCustomTags
    intent: Update an organization's custom tags
    question: How do I add or change custom tags on an organization?
  phrasing_ops: 8
  slug: loadsmart-orgs-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: Quotes provide the price and conditions for a future shipment. To create a shipment, you need first to request a valid quote.
  name: Loadsmart Quotes API
  phrasing_intents:
  - id: postApiV2QuotesRequest
    intent: Request quotes for a future shipment
    question: How do I get freight quotes for a load I haven't shipped yet?
  - id: getApiV2QuotesRequestByUuid
    intent: Check the result of a quote request
    question: Has my freight quote request been accepted or rejected?
  phrasing_ops: 2
  slug: loadsmart-quotes-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: Provides information about routing
  name: Loadsmart Routes API
  phrasing_intents:
  - id: getApiV2RoutesEstimateTripDuration
    intent: Estimate trip duration and distance
    question: How long will a trip take and how far is it between two addresses?
  phrasing_ops: 1
  slug: loadsmart-routes-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The SAML API from Loadsmart — 5 operation(s) for saml.
  name: Loadsmart SAML API
  phrasing_intents:
  - id: SamlController_getConfig
    intent: Get the SAML configuration
    question: What SAML settings are configured for my organization?
  - id: SamlController_updateConfig
    intent: Update the SAML configuration
    question: How do I change the SAML settings for my organization?
  - id: SamlController_resetConfig
    intent: Reset the SAML configuration
    question: How do I clear the SAML configuration back to defaults?
  - id: SamlController_getSpMetadataUrl
    intent: Get the SAML SP metadata URL
    question: Where do I get the SAML service provider metadata URL?
  - id: SamlController_samlAssertionConsumer
    intent: Consume a SAML assertion
    question: How does the SSO login flow finish with a SAML assertion?
  - id: SamlController_samlLogin
    intent: Start a SAML login for an organization
    question: How do I send users to their identity provider for SSO login?
  - id: SamlController_getSpMetadata
    intent: Get the SAML SP metadata
    question: Where do I download the service provider metadata for SSO?
  phrasing_ops: 7
  slug: loadsmart-saml-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Settings Metadata API from Loadsmart — 3 operation(s) for settings metadata.
  name: Loadsmart Settings Metadata API
  phrasing_intents:
  - id: SettingsMetadataController_getAll
    intent: Get all settings metadata for an entity type
    question: What settings metadata is defined for a given entity type?
  - id: SettingsMetadataController_getOne
    intent: Get one setting metadata entry
    question: What metadata is defined for a specific setting key on an entity type?
  - id: SettingsMetadataController_validateSetting
    intent: Validate a setting against its metadata
    question: Can I check whether a setting value is valid for an entity type before saving it?
  phrasing_ops: 3
  slug: loadsmart-settings-metadata-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: 'Our API supports fetch and change of a variety of shipments status, the main ones are responsible to move the shipment from booked to in transit and delivered, They must obey the following order: * **'
  name: Loadsmart Shipment Events API
  phrasing_intents:
  - id: postApiV2ShipmentsByShipmentIdEvents
    intent: Record an event on a shipment
    question: How do I mark a shipment as en route to pickup?
  - id: getApiV2ShipmentsByShipmentIdEvents
    intent: List events for a shipment
    question: What events have happened on a shipment so far?
  phrasing_ops: 2
  slug: loadsmart-shipment-events-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: Stops of a shipment
  name: Loadsmart Shipment Stops API
  phrasing_intents:
  - id: putApiV2ShipmentsByShipmentIdStopsByStopIdConfirmAppointment
    intent: Confirm a stop appointment
    question: How do I confirm the appointment time for a stop on a shipment?
  phrasing_ops: 1
  slug: loadsmart-shipment-stops-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: Manage shipments
  name: Loadsmart Shipments API
  phrasing_intents:
  - id: postApiV2ShipmentsByShipmentIdEmptyLocation
    intent: Record where a truck is empty
    question: How do I tell Loadsmart where a truck is available after unloading?
  - id: postApiV2ShipmentsByShipmentIdAssignDriver
    intent: Assign a driver to a load
    question: How do I assign a driver to a load I took?
  - id: deleteApiV2ShipmentsByShipmentId
    intent: Cancel a shipment
    question: How do I cancel a load I took?
  - id: getApiV2ShipmentsByShipmentId
    intent: Get a shipment's details
    question: What are the details of a load I took?
  - id: postApiV2ShipmentsByShipmentIdInterested
    intent: Show interest in a shipment
    question: How do I tell Loadsmart I'm interested in a load?
  - id: postApiV2ShipmentsByShipmentIdActionLogs
    intent: Log an action on a shipment
    question: How do I record an action taken on a load?
  - id: postApiV2ShipmentDocuments
    intent: Upload a shipment document
    question: How do I upload a proof of delivery for a load?
  - id: getApiV2ShipmentDocuments?shipment=${shipment}
    intent: List a shipment's documents
    question: What documents have been uploaded for a load?
  phrasing_ops: 9
  slug: loadsmart-shipments-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: The Shipper Accounting Info API from Loadsmart — 1 operation(s) for shipper accounting info.
  name: Loadsmart Shipper Accounting Info API
  phrasing_intents:
  - id: postApiV2ShippersByShipperIdInfo
    intent: Create a shipper's billing information
    question: How do I add billing and contact details for a new shipper?
  - id: getApiV2ShippersByShipperIdInfo
    intent: Get a shipper's billing info
    question: What billing name and contact details are on file for a shipper?
  - id: putApiV2ShippersByShipperIdInfo
    intent: Update a shipper's billing information
    question: Can I change the billing address and tax ID on an existing shipper's account?
  phrasing_ops: 3
  slug: loadsmart-shipper-accounting-info-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: Manage the accounts associated with shippers. An account represents an user.
  name: Loadsmart Shipper Accounts API
  phrasing_intents:
  - id: postApiV2ShippersAccounts
    intent: Create a shipper account
    question: How do I create a user account for a shipper?
  - id: getApiV2ShippersAccountsByAccountId
    intent: Get a shipper account
    question: What are the details of a shipper account?
  - id: patchApiV2ShippersAccountsByAccountId
    intent: Update a shipper account
    question: How do I change the phone number on a shipper account?
  phrasing_ops: 3
  slug: loadsmart-shipper-accounts-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: Manage shippers. A shipper is a company that creates and manages loads on Loadsmart platform.
  name: Loadsmart Shippers API
  phrasing_intents:
  - id: postApiV2Shippers
    intent: Create a shipper
    question: How do I add a new shipper to my LoadSmart account?
  - id: patchApiV2ShippersByShipperId
    intent: Update a shipper
    question: How do I change a shipper's company name?
  phrasing_ops: 2
  slug: loadsmart-shippers-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Storage API from Loadsmart — 2 operation(s) for storage.
  name: Loadsmart Storage API
  phrasing_intents:
  - id: StorageController_saveFile
    intent: Save a single file to storage
    question: How do I upload one file to Opendock Nova storage?
  - id: StorageController_saveFiles
    intent: Save several files to storage
    question: Can I upload multiple files in one request?
  phrasing_ops: 2
  slug: loadsmart-storage-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Unit Limiter API from Loadsmart — 5 operation(s) for unit limiter.
  name: Loadsmart Unit Limiter API
  phrasing_intents:
  - id: LoadTypeGroupController_createLoadTypeGroup
    intent: Create a load type group
    question: How do I group several load types so I can limit units on them together?
  - id: LoadTypeGroupController_getLoadTypeGroups
    intent: List load type groups
    question: Which load type groups exist for my warehouse?
  - id: LoadTypeGroupController_updateLoadTypeGroup
    intent: Update a load type group
    question: Can I change which load types belong to an existing load type group?
  - id: LoadTypeGroupController_deleteLoadTypeGroup
    intent: Delete a load type group
    question: What happens to the load types inside a load type group when I delete the group?
  - id: UnitLimitController_setUpConfiguration
    intent: Create or update unit limits
    question: How do I set a maximum number of units scheduled on a dock?
  - id: UnitLimitController_getConfiguration
    intent: List unit limit configurations
    question: What unit limits are configured for my warehouse?
  - id: UnitLimitController_getCount
    intent: Get unit counts against limits
    question: How many units are already scheduled against each of my unit limits?
  - id: UnitLimitController_validateUnitLimit
    intent: Check if scheduling would breach limits
    question: Will scheduling a load on a dock breach my unit limits?
  phrasing_ops: 8
  slug: loadsmart-unit-limiter-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Users API from Loadsmart — 6 operation(s) for users.
  name: Loadsmart Users API
  phrasing_intents:
  - id: UserController_invite
    intent: Invite a new user to the platform
    question: How do I invite a new person to use LoadSmart?
  - id: getOneBaseUserControllerUser
    intent: Get a single user
    question: What role and phone number does a particular user have?
  - id: deleteOneBaseUserControllerUser
    intent: Delete a user
    question: How do I remove a user from the platform?
  - id: updateOneBaseUserControllerUser
    intent: Update a user's details
    question: How do I change a user's phone number or role?
  - id: getManyBaseUserControllerUser
    intent: List users
    question: Who are all the users on the platform?
  - id: UserController_isEmailAvailable
    intent: Check if an email is available for a new user
    question: Is a given email address still free to use for a new user?
  - id: UserController_changePassword
    intent: Change a user's password
    question: How does a user reset their own password?
  - id: UserController_acceptTC
    intent: Accept the terms and conditions
    question: How does a user accept the terms and conditions?
  phrasing_ops: 8
  slug: loadsmart-users-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Warehouse Groups API from Loadsmart — 2 operation(s) for warehouse groups.
  name: Loadsmart Warehouse Groups API
  phrasing_intents:
  - id: getOneBaseWarehouseGroupControllerWarehouseGroup
    intent: Get a warehouse group
    question: Which warehouses belong to a particular warehouse group?
  - id: deleteOneBaseWarehouseGroupControllerWarehouseGroup
    intent: Delete a warehouse group
    question: How do I remove a warehouse group?
  - id: updateOneBaseWarehouseGroupControllerWarehouseGroup
    intent: Rename or reassign warehouses in a group
    question: Can I rename a warehouse group?
  - id: getManyBaseWarehouseGroupControllerWarehouseGroup
    intent: List warehouse groups
    question: Which warehouse groups exist?
  - id: createOneBaseWarehouseGroupControllerWarehouseGroup
    intent: Create a warehouse group
    question: How do I group several warehouses together?
  phrasing_ops: 5
  slug: loadsmart-warehouse-groups-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The Warehouses API from Loadsmart — 4 operation(s) for warehouses.
  name: Loadsmart Warehouses API
  phrasing_intents:
  - id: getOneBaseWarehouseControllerWarehouse
    intent: Get one warehouse's details
    question: How do I look up one warehouse's details by its ID?
  - id: updateOneBaseWarehouseControllerWarehouse
    intent: Update a warehouse
    question: Can I change a warehouse's contact phone number or email?
  - id: deleteOneBaseWarehouseControllerWarehouse
    intent: Delete a warehouse
    question: How do I delete a warehouse I no longer use?
  - id: getManyBaseWarehouseControllerWarehouse
    intent: List warehouses
    question: Which warehouses are set up in Loadsmart?
  - id: createOneBaseWarehouseControllerWarehouse
    intent: Create a warehouse
    question: How do I add a new warehouse to the system?
  - id: WarehouseController_updateLoadTypesCustomForms
    intent: Update custom forms for load types
    question: Can I rename a custom form that carriers see for specific load types?
  - id: WarehouseController_createLoadTypesCustomForms
    intent: Create custom forms for load types
    question: How do I get forms shown to carriers when appointments are booked with certain load types?
  - id: WarehouseController_getHOOPs
    intent: Get open hours for warehouse docks
    question: What hours is each dock at a warehouse open?
  phrasing_ops: 8
  slug: loadsmart-warehouses-api
- baseURL: https://api.loadsmart.com
  baseurl_source: declared
  description: Webhooks allow you to receive certain events from Loadsmart. When one of those events is triggered, we'll send an HTTP POST request to the webhook's configured URL(s). This URL(s) should be sent to Lo
  name: Loadsmart Webhooks API
  phrasing_intents:
  - id: getApiV2WebhooksUrl
    intent: List my registered webhooks
    question: Which webhook URLs have I registered for Loadsmart events?
  - id: postApiV2WebhooksUrl
    intent: Register a webhook URL
    question: How do I start receiving Loadsmart events at my own URL?
  - id: getApiV2WebhooksUrlByUuid
    intent: Retrieve a webhook configuration
    question: What events and URL does a specific webhook use?
  - id: putApiV2WebhooksUrlByUuid
    intent: Update a webhook URL
    question: How do I change the URL a webhook posts to?
  - id: deleteApiV2WebhooksUrlByUuid
    intent: Delete a webhook
    question: How do I stop receiving events at a URL I no longer use?
  - id: postQuoteWebhooks
    intent: Send quote event notifications
    question: How do I get notified when a quote is booked or rejected?
  - id: postShipmentWebhooks
    intent: Send shipment event notifications
    question: How do I get notified when a shipment's appointment or location changes?
  - id: postLoadWebhooks
    intent: Send load event notifications
    question: How do I get notified about load events before it becomes a shipment?
  phrasing_ops: 11
  slug: loadsmart-webhooks-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The YMS - Spot API from Loadsmart — 8 operation(s) for yms - spot.
  name: Loadsmart YMS - Spot API
  phrasing_intents:
  - id: getManyBaseSpotControllerSpot
    intent: List yard spots
    question: Which spots are available in my yard?
  - id: createOneBaseSpotControllerSpot
    intent: Create a yard spot
    question: How do I add a new spot to my yard?
  - id: SpotController_generate
    intent: Generate yard spots
    question: Can I generate a batch of spots in one call?
  - id: updateOneBaseSpotControllerSpot
    intent: Update a yard spot
    question: Can I change the code or type of an existing spot?
  - id: deleteOneBaseSpotControllerSpot
    intent: Delete a yard spot
    question: How do I remove a single spot from my yard?
  - id: getOneBaseSpotControllerSpot
    intent: Get a yard spot
    question: What are the details of one yard spot?
  - id: SpotController_bulkDelete
    intent: Delete several yard spots
    question: Can I delete multiple spots at once?
  - id: SpotController_closeSpot
    intent: Close a yard spot
    question: How do I close a spot so no more assignments go to it?
  phrasing_ops: 11
  slug: loadsmart-yms-spot-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The YMS - Spot Area API from Loadsmart — 2 operation(s) for yms - spot area.
  name: Loadsmart YMS - Spot Area API
  phrasing_intents:
  - id: createOneBaseSpotAreaControllerSpotArea
    intent: Create a yard spot area
    question: How do I add a new spot area to a warehouse yard?
  - id: getManyBaseSpotAreaControllerSpotArea
    intent: List yard spot areas
    question: Which yard spot areas exist in a warehouse?
  - id: updateOneBaseSpotAreaControllerSpotArea
    intent: Update a yard spot area
    question: Can I rename an existing spot area?
  - id: deleteOneBaseSpotAreaControllerSpotArea
    intent: Delete a yard spot area
    question: How do I remove a spot area from a yard?
  - id: getOneBaseSpotAreaControllerSpotArea
    intent: Get a yard spot area
    question: What are the details of one spot area?
  phrasing_ops: 5
  slug: loadsmart-yms-spot-area-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The YMS - Spot Assignment API from Loadsmart — 4 operation(s) for yms - spot assignment.
  name: Loadsmart YMS - Spot Assignment API
  phrasing_intents:
  - id: createOneBaseSpotAssignmentControllerSpotAssignment
    intent: Assign a yard spot to a trailer
    question: How do I assign a trailer to a yard spot?
  - id: getManyBaseSpotAssignmentControllerSpotAssignment
    intent: List yard spot assignments
    question: Which yard spots are assigned to trailers right now?
  - id: updateOneBaseSpotAssignmentControllerSpotAssignment
    intent: Update a yard spot assignment
    question: Can I change the observation on an existing yard spot assignment?
  - id: deleteOneBaseSpotAssignmentControllerSpotAssignment
    intent: Remove a yard spot assignment
    question: How do I remove a trailer from a yard spot?
  - id: getOneBaseSpotAssignmentControllerSpotAssignment
    intent: Get a yard spot assignment
    question: What trailer is assigned to a specific yard spot?
  - id: SpotAssignmentController_depart
    intent: Depart a yard spot assignment
    question: How do I record that a trailer has left a yard spot?
  - id: SpotAssignmentController_reassignSpot
    intent: Reassign a yard spot assignment to another spot
    question: Can I move a trailer to a different yard spot?
  phrasing_ops: 7
  slug: loadsmart-yms-spot-assignment-api
- baseURL: https://neutron.opendock.com
  baseurl_source: contract
  description: The YMS - Yard View API from Loadsmart — 4 operation(s) for yms - yard view.
  name: Loadsmart YMS - Yard View API
  phrasing_intents:
  - id: YardViewController_getSpotGrid
    intent: Get the yard spot grid for a warehouse
    question: What spots are assigned and free in a warehouse yard?
  - id: YardViewController_getWaitingAssets
    intent: List assets waiting for yard spots
    question: Which containers and trailers are waiting for a yard spot?
  - id: YardViewController_getListViewRows
    intent: List yard containers and trucks
    question: Can I get one row per container or truckless visit in the yard?
  - id: YardViewController_getSpotDetail
    intent: Get full details of a yard spot
    question: What task and assignment are on a specific yard spot?
  phrasing_ops: 4
  slug: loadsmart-yms-yard-view-api
artifact_total: 244
asyncapis:
- description: ''
  name: Loadsmart Webhooks
  slug: loadsmart-webhooks
collections:
- collection_type: open
  name: Opendock Nova API Documentation Appointments API
  slug: open-loadsmart-appointments-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Asset Container API
  slug: open-loadsmart-asset-container-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Asset Visit API
  slug: open-loadsmart-asset-visit-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Audit Log API
  slug: open-loadsmart-audit-log-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Authentication API
  slug: open-loadsmart-authentication-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Bids API
  slug: open-loadsmart-bids-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments BOL API
  slug: open-loadsmart-bol-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Capacity API
  slug: open-loadsmart-capacity-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Carrier API
  slug: open-loadsmart-carrier-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Carrier Companies API
  slug: open-loadsmart-carrier-companies-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Carrier Users API
  slug: open-loadsmart-carrier-users-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Custom Forms - Data API
  slug: open-loadsmart-custom-forms-data-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Custom Forms - Fields API
  slug: open-loadsmart-custom-forms-fields-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Custom Forms - Flows API
  slug: open-loadsmart-custom-forms-flows-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Custom Forms - Form Fields API
  slug: open-loadsmart-custom-forms-form-fields-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Custom Forms - Forms API
  slug: open-loadsmart-custom-forms-forms-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Custom Forms - Triggers API
  slug: open-loadsmart-custom-forms-triggers-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Docks API
  slug: open-loadsmart-docks-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Documents API
  slug: open-loadsmart-documents-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Gates API
  slug: open-loadsmart-gates-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments General API
  slug: open-loadsmart-general-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Load Offers API
  slug: open-loadsmart-load-offers-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Load Type Groups API
  slug: open-loadsmart-load-type-groups-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Load Types API
  slug: open-loadsmart-load-types-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Loads API
  slug: open-loadsmart-loads-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Metrics API
  slug: open-loadsmart-metrics-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Observations API
  slug: open-loadsmart-observations-api
- collection_type: open
  name: Opendock Nova API Documentation
  slug: open-loadsmart-opendock
- collection_type: open
  name: Opendock Nova API Documentation Appointments Orgs API
  slug: open-loadsmart-orgs-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Quotes API
  slug: open-loadsmart-quotes-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Routes API
  slug: open-loadsmart-routes-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments SAML API
  slug: open-loadsmart-saml-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Settings Metadata API
  slug: open-loadsmart-settings-metadata-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Shipment Events API
  slug: open-loadsmart-shipment-events-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Shipment Stops API
  slug: open-loadsmart-shipment-stops-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Shipments API
  slug: open-loadsmart-shipments-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Shipper Accounting Info API
  slug: open-loadsmart-shipper-accounting-info-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Shipper Accounts API
  slug: open-loadsmart-shipper-accounts-api
- collection_type: open
  name: Loadsmart API
  slug: open-loadsmart-shipperguide
- collection_type: open
  name: Opendock Nova API Documentation Appointments Shippers API
  slug: open-loadsmart-shippers-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Storage API
  slug: open-loadsmart-storage-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Unit Limiter API
  slug: open-loadsmart-unit-limiter-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Users API
  slug: open-loadsmart-users-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Warehouse Groups API
  slug: open-loadsmart-warehouse-groups-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Warehouses API
  slug: open-loadsmart-warehouses-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments Webhooks API
  slug: open-loadsmart-webhooks-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments YMS - Spot API
  slug: open-loadsmart-yms-spot-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments YMS - Spot Area API
  slug: open-loadsmart-yms-spot-area-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments YMS - Spot Assignment API
  slug: open-loadsmart-yms-spot-assignment-api
- collection_type: open
  name: Opendock Nova API Documentation Appointments YMS - Yard View API
  slug: open-loadsmart-yms-yard-view-api
common:
- group: design
  href: https://artifacts.apis.io/loadsmart/rules/loadsmart-rules.yml
  title: ''
  type: Spectral
  url: rules/loadsmart-rules.yml
- group: design
  href: https://artifacts.apis.io/loadsmart/json-ld/loadsmart-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loadsmart-context.jsonld
- group: design
  href: https://artifacts.apis.io/loadsmart/vocabulary/loadsmart-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loadsmart-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loadsmart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loadsmart/asyncapi/loadsmart-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/loadsmart-webhooks.yml
- group: design
  href: https://artifacts.apis.io/loadsmart/data-model/loadsmart-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loadsmart-data-model.yml
- group: operate
  href: https://artifacts.apis.io/loadsmart/changelog/loadsmart-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/loadsmart-changelog.yml
- group: design
  href: https://artifacts.apis.io/loadsmart/errors/loadsmart-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loadsmart-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loadsmart/conformance/loadsmart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loadsmart-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loadsmart/llms/loadsmart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loadsmart-llms.txt
- group: agent
  href: https://artifacts.apis.io/loadsmart/mcp/loadsmart-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loadsmart-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loadsmart/well-known/loadsmart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loadsmart-well-known.yml
- group: other
  href: https://artifacts.apis.io/loadsmart/hosts/loadsmart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loadsmart-hosts.yml
- group: other
  href: https://artifacts.apis.io/loadsmart/vendors/loadsmart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loadsmart-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.loadsmart.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://subscriptions.statuspage.io/slack_authentication/kickoff?page_code=v03v69pvxm8n
- group: auth
  title: ''
  type: Security
  url: https://lp.loadsmart.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loadsmart.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://loadsmart.com/login/
- group: other
  href: https://artifacts.apis.io/loadsmart/capabilities/loadsmart-capability-edges.yml
  title: Loadsmart Business Capability Map
  type: CapabilityMap
  url: capabilities/loadsmart-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/loadsmart/agentic-access/loadsmart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loadsmart-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/loadsmart/security/loadsmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loadsmart-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/loadsmart/authentication/loadsmart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loadsmart-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://loadsmart.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.loadsmart.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.loadsmart.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.loadsmart.com/docs/shipperguide/api-reference
- group: docs
  title: ''
  type: OpenAPI
  url: https://developer.loadsmart.com/api/openapi.yaml
- group: company
  title: ''
  type: About
  url: https://loadsmart.com/about/
- group: company
  title: ''
  type: Careers
  url: https://loadsmart.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://loadsmart.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://blog.loadsmart.com/
- group: operate
  title: ''
  type: Community
  url: https://community.loadsmart.com/
- group: docs
  title: ''
  type: ShipperGuide
  url: https://loadsmart.com/shippers/shipperguide-tms/
- group: other
  title: ''
  type: ManagedTransportation
  url: https://loadsmart.com/shippers/managed-transportation/
- group: other
  title: ''
  type: FreightIntelAI
  url: https://loadsmart.com/freightintel-ai/
- group: other
  title: ''
  type: PrivateFleetOptimizer
  url: https://loadsmart.com/shippers/private-fleet-optimizer/
- group: other
  title: ''
  type: FlatbedMessenger
  url: https://loadsmart.com/flatbed-messenger/
- group: other
  title: ''
  type: CarrierLoadboard
  url: https://loadsmart.com/carriers/loadboard/
- group: docs
  title: ''
  type: CarrierGuide
  url: https://loadsmart.com/carriers/carrierguide-tms/
- group: other
  title: ''
  type: Factoring
  url: https://loadsmart.com/carriers/factoring/
- group: other
  title: ''
  type: Opendock
  url: https://opendock.com/
- group: other
  title: ''
  type: NavTrac
  url: https://loadsmart.com/warehouse/navtrac/
- group: build
  title: ''
  type: Integrations
  url: https://loadsmart.com/integrations/
- group: build
  title: ''
  type: OracleIntegration
  url: https://loadsmart.com/integrations/oracle/
- group: build
  title: ''
  type: MercuryGateIntegration
  url: https://loadsmart.com/integrations/mercury-gate/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loadsmart
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/LoadSmartUS
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/loadsmart
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCN-pkKcoMargmyL0Br3-H5w
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/loadsmart
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/loadsmartUS
- group: commercial
  href: https://artifacts.apis.io/loadsmart/plans/loadsmart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loadsmart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/loadsmart/rate-limits/loadsmart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loadsmart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loadsmart/finops/loadsmart-finops.yml
  title: ''
  type: FinOps
  url: finops/loadsmart-finops.yml
- group: other
  href: https://artifacts.apis.io/loadsmart/privacy/loadsmart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loadsmart-privacy-policy.yml
created: '2026-05-25'
description: Loadsmart is a digital freight technology company and 4PL that connects shippers, carriers, warehouses, and dock operations on a single platform. Founded in 2014 by Felipe Capella and Ricardo Salgado and headquartered in Chicago (with significant New York presence), Loadsmart raised more than $346M from investors including BlackRock, SoftBank Latin America Fund, Maersk Growth, TFI International, CSX, Ports America, and Connor Capital, reaching a reported $1.3B valuation. The platform spans full and partial truckload, less-than-truckload, drayage, expedited, flatbed (via Flatbed Messenger), and multimodal freight, plus the ShipperGuide TMS for procurement, planning, and execution; CarrierGuide TMS and a carrier loadboard with factoring; Opendock for dock appointment scheduling and the Nova warehouse API; and NavTrac for yard management and computer-vision gate/yard visibility. FreightIntel AI provides machine-learning powered freight recommendations across the suite. Loadsmart
  exposes a public Developer Portal with two production OpenAPI surfaces — the ShipperGuide API (api.loadsmart.com, JWT/RS256 authentication, with quote, book, tender, track, and webhook lanes) and the Opendock Nova / Neutron API (neutron.opendock.com, JWT bearer authentication) — and ships a Postman collection plus partner integrations with Oracle Transportation Management, MercuryGate, Blue Yonder, SAP, NetSuite, and other TMS/ERP platforms.
features:
- ShipperGuide TMS for freight procurement, planning, and execution across modes
- Managed Transportation (4PL) services for enterprise shippers
- FreightIntel AI machine-learning recommendations for rate, mode, and lane decisions
- Private Fleet Optimizer for fleet-running shippers
- Flatbed Messenger marketplace for flatbed freight
- CarrierGuide TMS, Carrier Loadboard, and Factoring services for motor carriers
- Opendock Nova for dock appointment scheduling, hours of operation, gates, and yards
- Subspace real-time WebSocket API streaming dock appointment events
- Appointment Validation API for verifying PO numbers before scheduling
- NavTrac yard management and computer-vision asset tracking
- Public ShipperGuide REST API (50 paths) for quote, book, tender, track, and webhooks
- Public Opendock Nova/Neutron REST API (151 paths) for warehouse, dock, and appointment ops
- JWT/RS256 authentication for ShipperGuide; JWT bearer for Opendock Nova
- Sandbox environments for both API surfaces
- Webhook surface for quote, shipment, load, bid, and carrier lifecycle events
- Integrations with Oracle Transportation Management, MercuryGate, and other TMS/ERPs
- Postman collections for both ShipperGuide and Opendock Nova
finops:
- has_sources: true
  method: generated
  name: Loadsmart Finops
  primary_unit: shipment
  service_category: Logistics and Supply Chain
  slug: loadsmart-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loadsmart.png
json_schemas:
- name: AddCarrierFavoriteWarehouseDto
  property_count: 0
  slug: loadsmart-add-carrier-favorite-warehouse-dto
- name: AppEnvironmentDto
  property_count: 3
  slug: loadsmart-app-environment-dto
- name: AppointmentCountResponseDto
  property_count: 0
  slug: loadsmart-appointment-count-response-dto
- name: AppointmentListItemDto
  property_count: 33
  slug: loadsmart-appointment-list-item-dto
- name: AppointmentMetricsListDto
  property_count: 10
  slug: loadsmart-appointment-metrics-list-dto
- name: AppointmentMetricsListV2Dto
  property_count: 9
  slug: loadsmart-appointment-metrics-list-v2-dto
- name: AssetContainerEvent
  property_count: 7
  slug: loadsmart-asset-container-event
- name: AssetContainer
  property_count: 15
  slug: loadsmart-asset-container
- name: AssetVisitExcelExportDto
  property_count: 7
  slug: loadsmart-asset-visit-excel-export-dto
- name: AssetVisitMetricsListDto
  property_count: 9
  slug: loadsmart-asset-visit-metrics-list-dto
- name: AssetVisit
  property_count: 17
  slug: loadsmart-asset-visit
- name: AuditLog
  property_count: 0
  slug: loadsmart-audit-log
- name: AuthProfileResponseDto
  property_count: 26
  slug: loadsmart-auth-profile-response-dto
- name: AvailabilityDto
  property_count: 2
  slug: loadsmart-availability-dto
- name: AvailabilityFromLoadTypeDto
  property_count: 2
  slug: loadsmart-availability-from-load-type-dto
- name: ChangePasswordDto
  property_count: 0
  slug: loadsmart-change-password-dto
- name: Company
  property_count: 4
  slug: loadsmart-company
- name: CreateAppointmentDto
  property_count: 15
  slug: loadsmart-create-appointment-dto
- name: CreateAssetContainerDto
  property_count: 10
  slug: loadsmart-create-asset-container-dto
- name: CreateAssetContainerEventDto
  property_count: 4
  slug: loadsmart-create-asset-container-event-dto
- name: CreateAssetVisitDto
  property_count: 15
  slug: loadsmart-create-asset-visit-dto
- name: CreateBolRequestDto
  property_count: 2
  slug: loadsmart-create-bol-request-dto
- name: CreateBolResponseDto
  property_count: 1
  slug: loadsmart-create-bol-response-dto
- name: CreateCarrierDto
  property_count: 3
  slug: loadsmart-create-carrier-dto
- name: CreateCompanyDto
  property_count: 5
  slug: loadsmart-create-company-dto
- name: CreateDockDto
  property_count: 12
  slug: loadsmart-create-dock-dto
- name: CreateFieldDto
  property_count: 6
  slug: loadsmart-create-field-dto
- name: CreateFlowDto
  property_count: 5
  slug: loadsmart-create-flow-dto
- name: CreateFormDto
  property_count: 4
  slug: loadsmart-create-form-dto
- name: CreateFormFieldDto
  property_count: 6
  slug: loadsmart-create-form-field-dto
- name: CreateLoadTypeDto
  property_count: 11
  slug: loadsmart-create-load-type-dto
- name: CreateLoadTypeGroupDto
  property_count: 1
  slug: loadsmart-create-load-type-group-dto
- name: CreateLoadTypesCustomFormsDto
  property_count: 3
  slug: loadsmart-create-load-types-custom-forms-dto
- name: CreateManyCustomFormDataDto
  property_count: 1
  slug: loadsmart-create-many-custom-form-data-dto
- name: CreateRecurringAppointmentsDto
  property_count: 5
  slug: loadsmart-create-recurring-appointments-dto
- name: CreateReportSearchDto
  property_count: 0
  slug: loadsmart-create-report-search-dto
- name: CreateReserveDto
  property_count: 4
  slug: loadsmart-create-reserve-dto
- name: CreateSingleCustomFormDataDto
  property_count: 6
  slug: loadsmart-create-single-custom-form-data-dto
- name: CreateSpotAreaDto
  property_count: 4
  slug: loadsmart-create-spot-area-dto
- name: CreateSpotDto
  property_count: 5
  slug: loadsmart-create-spot-dto
- name: CreateSpotManyDto
  property_count: 6
  slug: loadsmart-create-spot-many-dto
- name: CreateTriggerDto
  property_count: 7
  slug: loadsmart-create-trigger-dto
- name: CreateWarehouseDto
  property_count: 22
  slug: loadsmart-create-warehouse-dto
- name: CreateWarehouseGroupDto
  property_count: 3
  slug: loadsmart-create-warehouse-group-dto
- name: CustomFormData
  property_count: 12
  slug: loadsmart-custom-form-data
- name: DeleteLoadTypeGroupDto
  property_count: 1
  slug: loadsmart-delete-load-type-group-dto
- name: Dock
  property_count: 19
  slug: loadsmart-dock
- name: DockSortResponseDto
  property_count: 3
  slug: loadsmart-dock-sort-response-dto
- name: DocumentListDto
  property_count: 2
  slug: loadsmart-document-list-dto
- name: Field
  property_count: 10
  slug: loadsmart-field
- name: Flow
  property_count: 12
  slug: loadsmart-flow
- name: FormField
  property_count: 9
  slug: loadsmart-form-field
- name: Form
  property_count: 6
  slug: loadsmart-form
- name: GatesByWarehouseDto
  property_count: 1
  slug: loadsmart-gates-by-warehouse-dto
- name: GetBolResponseDto
  property_count: 4
  slug: loadsmart-get-bol-response-dto
- name: GetManyFieldResponseDto
  property_count: 5
  slug: loadsmart-get-many-field-response-dto
- name: GetManyFlowResponseDto
  property_count: 5
  slug: loadsmart-get-many-flow-response-dto
- name: GetManyFormFieldResponseDto
  property_count: 5
  slug: loadsmart-get-many-form-field-response-dto
- name: GetManyFormResponseDto
  property_count: 5
  slug: loadsmart-get-many-form-response-dto
- name: GetManySpotAreaResponseDto
  property_count: 5
  slug: loadsmart-get-many-spot-area-response-dto
- name: GetManySpotAssignmentResponseDto
  property_count: 5
  slug: loadsmart-get-many-spot-assignment-response-dto
- name: GetPreviewAsCarrierResponseDto
  property_count: 0
  slug: loadsmart-get-preview-as-carrier-response-dto
- name: InviteDto
  property_count: 0
  slug: loadsmart-invite-dto
- name: LinkUnplannedCheckinToAppointmentDto
  property_count: 4
  slug: loadsmart-link-unplanned-checkin-to-appointment-dto
- name: ListSpotDto
  property_count: 3
  slug: loadsmart-list-spot-dto
- name: LoadType
  property_count: 14
  slug: loadsmart-load-type
- name: LoginDto
  property_count: 2
  slug: loadsmart-login-dto
- name: LoginResponseDto
  property_count: 2
  slug: loadsmart-login-response-dto
- name: MetricsAppointmentVolumeByLoadTypeResponse
  property_count: 1
  slug: loadsmart-metrics-appointment-volume-by-load-type-response
- name: MetricsCarrierStatusPercentageResponse
  property_count: 1
  slug: loadsmart-metrics-carrier-status-percentage-response
- name: ObservationCreateAssetVisitDto
  property_count: 1
  slug: loadsmart-observation-create-asset-visit-dto
- name: ObservationCreateAssetVisitResponse
  property_count: 0
  slug: loadsmart-observation-create-asset-visit-response
- name: OrgCarrierSettingsDto
  property_count: 0
  slug: loadsmart-org-carrier-settings-dto
- name: Org
  property_count: 10
  slug: loadsmart-org
- name: PaginatedDto
  property_count: 7
  slug: loadsmart-paginated-dto
- name: ReassignSpotDto
  property_count: 5
  slug: loadsmart-reassign-spot-dto
- name: ReportSearchResponseDto
  property_count: 0
  slug: loadsmart-report-search-response-dto
- name: ResponseLoadTypeGroupDto
  property_count: 0
  slug: loadsmart-response-load-type-group-dto
- name: SortFormFieldDto
  property_count: 1
  slug: loadsmart-sort-form-field-dto
- name: SpotArea
  property_count: 5
  slug: loadsmart-spot-area
- name: SpotAssignment
  property_count: 8
  slug: loadsmart-spot-assignment
- name: SpotEvent
  property_count: 10
  slug: loadsmart-spot-event
- name: Spot
  property_count: 8
  slug: loadsmart-spot
- name: StorageDto
  property_count: 2
  slug: loadsmart-storage-dto
- name: ToggleSpotReserveDto
  property_count: 5
  slug: loadsmart-toggle-spot-reserve-dto
- name: Trigger
  property_count: 11
  slug: loadsmart-trigger
- name: UnitLimitConfigurationWriteDTO
  property_count: 1
  slug: loadsmart-unit-limit-configuration-write-dto
- name: UnitLimitCount
  property_count: 4
  slug: loadsmart-unit-limit-count
- name: UnitLimit
  property_count: 4
  slug: loadsmart-unit-limit
- name: UnitLimitValidateDTO
  property_count: 7
  slug: loadsmart-unit-limit-validate-dto
- name: UpdateAppointmentDto
  property_count: 18
  slug: loadsmart-update-appointment-dto
- name: UpdateAssetContainerDto
  property_count: 9
  slug: loadsmart-update-asset-container-dto
- name: UpdateAssetVisitDto
  property_count: 7
  slug: loadsmart-update-asset-visit-dto
- name: UpdateCustomFormDataDto
  property_count: 2
  slug: loadsmart-update-custom-form-data-dto
- name: UpdateCustomTagsDto
  property_count: 0
  slug: loadsmart-update-custom-tags-dto
- name: UpdateDockDto
  property_count: 15
  slug: loadsmart-update-dock-dto
- name: UpdateFieldDto
  property_count: 7
  slug: loadsmart-update-field-dto
- name: UpdateFlowDto
  property_count: 4
  slug: loadsmart-update-flow-dto
- name: UpdateFormDto
  property_count: 3
  slug: loadsmart-update-form-dto
- name: UpdateFormFieldDto
  property_count: 5
  slug: loadsmart-update-form-field-dto
- name: UpdateLoadTypeDto
  property_count: 13
  slug: loadsmart-update-load-type-dto
- name: UpdateLoadTypeGroupDto
  property_count: 1
  slug: loadsmart-update-load-type-group-dto
- name: UpdateLoadTypesCustomFormsDto
  property_count: 3
  slug: loadsmart-update-load-types-custom-forms-dto
- name: UpdateOrgDto
  property_count: 4
  slug: loadsmart-update-org-dto
- name: UpdateReportSearchDto
  property_count: 0
  slug: loadsmart-update-report-search-dto
- name: UpdateSamlConfigDto
  property_count: 0
  slug: loadsmart-update-saml-config-dto
- name: UpdateSpotAreaDto
  property_count: 2
  slug: loadsmart-update-spot-area-dto
- name: UpdateTriggerDto
  property_count: 7
  slug: loadsmart-update-trigger-dto
- name: UpdateUserDto
  property_count: 9
  slug: loadsmart-update-user-dto
- name: UpdateWarehouseDto
  property_count: 26
  slug: loadsmart-update-warehouse-dto
- name: UpdateWarehouseGroupDto
  property_count: 3
  slug: loadsmart-update-warehouse-group-dto
- name: User
  property_count: 11
  slug: loadsmart-user
- name: VehicleObservation
  property_count: 4
  slug: loadsmart-vehicle-observation
- name: VersionDto
  property_count: 4
  slug: loadsmart-version-dto
- name: WarehouseGroup
  property_count: 4
  slug: loadsmart-warehouse-group
- name: Warehouse
  property_count: 28
  slug: loadsmart-warehouse
jsonld:
- class_count: 120
  name: Loadsmart Context
  property_count: 241
  slug: loadsmart-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.loadsmart.com over HTTP.
  name: Loadsmart MCP Server
  slug: loadsmart
modified: '2026-05-25'
name: Loadsmart
nav: Providers
network: true
overview: 'Loadsmart publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Appointments API, Asset Container API, Asset Visit API, and 45 more. Tagged areas include Freight, Logistics, Transportation, Supply Chain, and Digital Freight.


  The Loadsmart catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Loadsmart''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, YouTube channel, and 50 more developer resources.'
plans:
- name: Loadsmart Plans Pricing
  plan_count: 6
  slug: loadsmart-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Loadsmart Rate Limits
  slug: loadsmart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Loadsmart API Rules
  rule_count: 12
  severity_counts:
    error: 6
    hint: 0
    info: 4
    warn: 2
  slug: loadsmart-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 17.9
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.23
  coverage:
    artifact_dirs: 35
    catalog_earned: 73.8
    catalog_earned_first_party: 0.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 29.2
      total: 48
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/loadsmart/loadsmart-2026-06-20T184627.png
security:
- kind: authentication
  name: Loadsmart Authentication
  slug: loadsmart-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Loadsmart Domain Security
  slug: loadsmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: loadsmart-assign-driver
  slug: loadsmart-assign-driver
  url: https://artifacts.apis.io/loadsmart/skills/loadsmart-assign-driver.md
- name: loadsmart-create-and-retrieve-bol
  slug: loadsmart-create-and-retrieve-bol
  url: https://artifacts.apis.io/loadsmart/skills/loadsmart-create-and-retrieve-bol.md
- name: loadsmart-shipper-account-management
  slug: loadsmart-shipper-account-management
  url: https://artifacts.apis.io/loadsmart/skills/loadsmart-shipper-account-management.md
slug: loadsmart
tags:
- Freight
- Logistics
- Transportation
- Supply Chain
- Digital Freight
- Freight Brokerage
- Truckload
- LTL
- Drayage
- Flatbed
- Multi-Modal
- TMS
- Dock Scheduling
- Yard Management
- Warehouse
- 4PL
- Freight Tech
website: https://loadsmart.com
---
