---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    cli: half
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 158
  human_in_the_loop: 0
  name: MEF Agentic Access
  operation_count: 257
  slug: mef-agentic-access
  summary_line: 257 operations · 158 acting
api_count: 94
apis:
- description: MEF 133.1 streaming template — the AsyncAPI definition published by Mplify (formerly MEF) in the MEF LSO Interlude SDK, Kylie release. LSO Interlude is the Interface Reference Point between two Servic
  name: MEF LSO Interlude MEF 133.1 streaming template
  slug: mef-lso-interlude-performance.template
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The alarm API from MEF — 2 operation(s) for alarm.
  name: MEF Alarm API
  phrasing_intents:
  - id: listAlarms
    intent: List alarms
    question: Which alarms are currently active?
  - id: retrieveAlarm
    intent: Get an alarm by ID
    question: What details are stored for one alarm?
  phrasing_ops: 2
  slug: mef-alarm-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The appointment API from MEF — 2 operation(s) for appointment.
  name: MEF Appointment API
  phrasing_intents:
  - id: listAppointment
    intent: List appointments
    question: Which appointments are available for a work order?
  - id: createAppointment
    intent: Create an appointment
    question: How do I book an appointment for a work order?
  - id: retrieveAppointment
    intent: Get an appointment
    question: What are the details of one appointment?
  - id: patchAppointment
    intent: Update an appointment
    question: Can I change the time of an appointment I created?
  phrasing_ops: 4
  slug: mef-appointment-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The appointment operations API from MEF — 1 operation(s) for appointment operations.
  name: MEF appointment operations API
  phrasing_intents:
  - id: cancelAppointment
    intent: Cancel an appointment
    question: How do I cancel an appointment with a buyer?
  phrasing_ops: 1
  slug: mef-appointment-operations-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The cancelProductOrder API from MEF — 2 operation(s) for cancelproductorder.
  name: MEF Cancel Product Order API
  phrasing_intents:
  - id: listCancelProductOrder
    intent: List product order cancellation requests
    question: Which product order cancellation requests have been submitted?
  - id: createCancelProductOrder
    intent: Cancel a product order
    question: How do I cancel a product order with a seller?
  - id: retrieveCancelProductOrder
    intent: Get a product order cancellation request
    question: What is the status of a specific product order cancellation request?
  phrasing_ops: 3
  slug: mef-cancelproductorder-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The cancelTestJob API from MEF — 2 operation(s) for canceltestjob.
  name: MEF Cancel Test Job API
  phrasing_intents:
  - id: listCancelTestJob
    intent: List test job cancellation requests
    question: Which test job cancellation requests have been submitted?
  - id: createCancelTestJob
    intent: Cancel a test job
    question: How do I cancel a test job the seller is running?
  - id: retrieveCancelTestJob
    intent: Get a test job cancellation request
    question: What is the status of a specific test job cancellation request?
  phrasing_ops: 3
  slug: mef-canceltestjob-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The category API from MEF — 2 operation(s) for category.
  name: MEF Category API
  phrasing_intents:
  - id: listCategory
    intent: List product categories
    question: What product categories exist in the catalog?
  - id: retrieveCategory
    intent: Get a product category
    question: How do I look up one product category by its ID?
  phrasing_ops: 2
  slug: mef-category-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The charge API from MEF — 2 operation(s) for charge.
  name: MEF Charge API
  phrasing_intents:
  - id: listCharge
    intent: List charges for a product order
    question: Which charges were raised for a product order?
  - id: retrieveCharge
    intent: Get a charge
    question: What is the status of a specific charge?
  - id: patchCharge
    intent: Update a charge
    question: Can I update the items on a charge?
  phrasing_ops: 3
  slug: mef-charge-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The CIM Incident API from MEF — 2 operation(s) for cim incident.
  name: MEF CIM Incident API
  phrasing_intents:
  - id: listCimIncident
    intent: List circuit impairment incidents
    question: Which circuit impairments have been reported to the seller?
  - id: retrieveCimIncident
    intent: Get a circuit impairment incident
    question: What is the status of a specific circuit impairment?
  phrasing_ops: 2
  slug: mef-cim-incident-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The Customer Bill API from MEF — 3 operation(s) for customer bill.
  name: MEF Customer Bill API
  phrasing_intents:
  - id: listCustomerBill
    intent: List a customer's bills
    question: What bills has my customer been sent?
  - id: retrieveCustomerBill
    intent: Get a customer bill
    question: How do I open one bill to see its line items?
  - id: retrieveCustomerBillItem
    intent: Get a bill line item
    question: How do I look up one charge on a bill?
  phrasing_ops: 3
  slug: mef-customer-bill-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: Mechanism for SOF to publish *Service* notifications to BUS
  name: MEF Event listeners API
  phrasing_intents:
  - id: ServiceCreateEvent
    intent: Receive service creation notifications
    question: How do I get notified when a service is created?
  - id: serviceDeleteEvent
    intent: Receive service deletion notifications
    question: How do I know when a service is deleted?
  - id: serviceStateChangeEvent
    intent: Receive service state change notifications
    question: How do I get notified when a service's state changes?
  - id: serviceAttributeValueChangeEvent
    intent: Receive service attribute value change notifications
    question: How do I get notified when a service attribute value changes?
  phrasing_ops: 4
  slug: mef-event-listeners-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: Mechanisms for BUS to subscribe/unsubscribe to *Notifications*.
  name: MEF Event Subscription Hub API
  phrasing_intents:
  - id: hubCreate
    intent: Create a notification hub
    question: How do I set up a hub to receive notifications about service catalog changes?
  - id: hubGet
    intent: Get a notification hub
    question: What is configured on a notification hub I already created?
  - id: hubDelete
    intent: Delete a notification hub
    question: How do I stop receiving notifications by deleting a hub?
  phrasing_ops: 3
  slug: mef-eventsubscriptionhub-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The faultManagementJob API from MEF — 9 operation(s) for faultmanagementjob.
  name: MEF Fault Management Job API
  phrasing_intents:
  - id: listFaultManagementJob
    intent: List fault management jobs
    question: Which fault management jobs are running on a service?
  - id: createFaultManagementJob
    intent: Create a fault management job
    question: How do I schedule a continuous link trace on a service?
  - id: retrieveFaultManagementJob
    intent: Get a fault management job
    question: What is the current state of a fault management job?
  - id: resumeFaultManagementJob
    intent: Resume a suspended fault management job
    question: How do I restart a fault management job that was suspended?
  - id: suspendFaultManagementJob
    intent: Suspend a fault management job
    question: How do I pause a fault management job temporarily?
  - id: listCancelFaultManagementJob
    intent: List cancel fault management jobs
    question: Which fault management jobs have been cancelled?
  - id: createCancelFaultManagementJob
    intent: Cancel a fault management job
    question: How do I cancel a fault management job before it finishes?
  - id: retrieveCancelFaultManagementJob
    intent: Get a cancel fault management job
    question: What is the status of a fault management job cancellation request?
  phrasing_ops: 12
  slug: mef-faultmanagementjob-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The faultManagementReport API from MEF — 3 operation(s) for faultmanagementreport.
  name: MEF Fault Management Report API
  phrasing_intents:
  - id: listFaultManagementReport
    intent: List fault management reports
    question: Which fault management reports were generated for a given job?
  - id: retrieveFaultManagementReport
    intent: Get a fault management report
    question: What are the details of one fault management report?
  - id: faultManagementReportComplexQuery
    intent: Run a complex fault management report query
    question: Can I run a complex query across fault management reports with a granular timeframe?
  phrasing_ops: 3
  slug: mef-faultmanagementreport-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The geographicAddress API from MEF — 1 operation(s) for geographicaddress.
  name: MEF Geographic Address API
  phrasing_intents:
  - id: retrieveGeographicAddress
    intent: Get a geographic address
    question: How do I look up a postal address by its ID?
  phrasing_ops: 1
  slug: mef-geographicaddress-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The geographicAddressValidation API from MEF — 2 operation(s) for geographicaddressvalidation.
  name: MEF Geographic Address Validation API
  phrasing_intents:
  - id: createGeographicAddressValidation
    intent: Validate a geographic address
    question: How do I check whether a street address is valid in a country?
  - id: retrieveGeographicAddressValidation
    intent: Get a geographic address validation
    question: What was the result of a geographic address validation I requested?
  phrasing_ops: 2
  slug: mef-geographicaddressvalidation-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The geographicSite API from MEF — 2 operation(s) for geographicsite.
  name: MEF Geographic Site API
  phrasing_intents:
  - id: listGeographicSite
    intent: Find geographic sites in a place
    question: Which geographic sites exist in a given address?
  - id: retrieveGeographicSite
    intent: Get a geographic site
    question: What details are stored for one geographic site?
  phrasing_ops: 2
  slug: mef-geographicsite-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The incident API from MEF — 2 operation(s) for incident.
  name: MEF Incident API
  phrasing_intents:
  - id: listIncident
    intent: List incidents
    question: Which incidents are open with a given priority or severity?
  - id: retrieveIncident
    intent: Get an incident
    question: How do I see the details of one incident?
  phrasing_ops: 2
  slug: mef-incident-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The modifyProductOrderItemRequestedDeliveryDate API from MEF — 2 operation(s) for modifyproductorderitemrequesteddeliverydate.
  name: MEF Modify Product Order Item Requested Delivery Date API
  phrasing_intents:
  - id: listModifyProductOrderItemRequestedDeliveryDate
    intent: List requested delivery date changes
    question: Which product order items have a requested delivery date change?
  - id: createModifyProductOrderItemRequestedDeliveryDate
    intent: Request a new delivery date for an order item
    question: Can I ask the seller to deliver a product order item by a different requested completion date?
  - id: retrieveModifyProductOrderItemRequestedDeliveryDate
    intent: Get a delivery date change request
    question: What is the status of one delivery date change request?
  phrasing_ops: 3
  slug: mef-modifyproductorderitemrequesteddeliverydate-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The modifyTestJob API from MEF — 2 operation(s) for modifytestjob.
  name: MEF Modify Test Job API
  phrasing_intents:
  - id: listModifyTestJob
    intent: List modify test jobs
    question: Which test jobs have been modified recently?
  - id: createModifyTestJob
    intent: Modify a test job
    question: How do I change the start or end time of a test job?
  - id: retrieveModifyTestJob
    intent: Get a modify test job
    question: What are the details of one modified test job?
  phrasing_ops: 3
  slug: mef-modifytestjob-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The performanceJob API from MEF — 9 operation(s) for performancejob.
  name: MEF Performance Job API
  phrasing_intents:
  - id: listPerformanceJob
    intent: List performance monitoring jobs
    question: Which performance jobs are running for a given service?
  - id: createPerformanceJob
    intent: Create a performance monitoring job
    question: How do I start performance monitoring on a service?
  - id: retrievePerformanceJob
    intent: Get a performance monitoring job
    question: What schedule and state is a performance job on?
  - id: resumePerformanceJob
    intent: Resume a suspended performance job
    question: How do I restart a performance job I suspended?
  - id: suspendPerformanceJob
    intent: Suspend a performance monitoring job
    question: Can I pause performance monitoring on a service?
  - id: listCancelPerformanceJob
    intent: List cancel performance job requests
    question: Which performance jobs have been cancelled?
  - id: createCancelPerformanceJob
    intent: Cancel a performance monitoring job
    question: How do I stop performance monitoring on a service?
  - id: retrieveCancelPerformanceJob
    intent: Get a cancel performance job request
    question: What is the status of a cancel performance job request?
  phrasing_ops: 12
  slug: mef-performancejob-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The performanceProfile API from MEF — 2 operation(s) for performanceprofile.
  name: MEF Performance Profile API
  phrasing_intents:
  - id: listPerformanceProfile
    intent: List performance monitoring profiles
    question: Which performance profiles exist for a given job type?
  - id: createPerformanceProfile
    intent: Create a performance monitoring profile
    question: How do I set up a performance profile that collects data at a given granularity?
  - id: deletePerformanceProfile
    intent: Delete a performance monitoring profile
    question: How do I remove a performance profile I no longer need?
  - id: retrievePerformanceProfile
    intent: Get a performance monitoring profile
    question: What granularity and reporting period does a specific performance profile use?
  - id: modifyPerformanceProfile
    intent: Update a performance monitoring profile
    question: Can I change the job priority of an existing performance profile?
  phrasing_ops: 5
  slug: mef-performanceprofile-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The Pricing Discovery API from MEF — 1 operation(s) for pricing discovery.
  name: MEF Pricing Discovery API
  phrasing_intents:
  - id: pricingDiscoveryRequest
    intent: Get pricing and terms for a product
    question: How do I get pricing terms for a product offering configuration?
  phrasing_ops: 1
  slug: mef-pricing-discovery-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The product API from MEF — 2 operation(s) for product.
  name: MEF Product API
  phrasing_intents:
  - id: listProduct
    intent: List products in the inventory
    question: Which products are available in the seller's inventory?
  - id: retrieveProduct
    intent: Get a product by ID
    question: How do I look up one product by its ID?
  phrasing_ops: 2
  slug: mef-product-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The Product Offering Availability API from MEF — 1 operation(s) for product offering availability.
  name: MEF Product Offering Availability API
  phrasing_intents:
  - id: productOfferingAvailabilityRequest
    intent: Find available product configurations
    question: Which product configurations are available for a product specification?
  phrasing_ops: 1
  slug: mef-product-offering-availability-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The productOffering API from MEF — 2 operation(s) for productoffering.
  name: MEF Product Offering API
  phrasing_intents:
  - id: listProductOffering
    intent: List product offerings
    question: Which product offerings are available for a given market segment?
  - id: retrieveProductOffering
    intent: Get a product offering
    question: How do I look up one product offering by ID?
  phrasing_ops: 2
  slug: mef-productoffering-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: Operations for managing the Product Offering Qualification request.
  name: MEF Product Offering Qualification API
  phrasing_intents:
  - id: listProductOfferingQualification
    intent: List product offering qualification requests
    question: Which product offering qualification requests has my buyer sent?
  - id: createProductOfferingQualification
    intent: Request product offering qualification
    question: How do I ask a seller whether they can deliver a product to my address?
  - id: retrieveProductOfferingQualification
    intent: Get a product offering qualification request
    question: What did a seller say about a product offering qualification I requested?
  phrasing_ops: 3
  slug: mef-productofferingqualification-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The productOrder API from MEF — 2 operation(s) for productorder.
  name: MEF Product Order API
  phrasing_intents:
  - id: listProductOrder
    intent: List product orders
    question: What product orders have I placed?
  - id: createProductOrder
    intent: Place a product order
    question: How do I order a new product offering?
  - id: retrieveProductOrder
    intent: Get a product order
    question: What is the status of a specific product order?
  - id: patchProductOrder
    intent: Update a product order
    question: Can I change the contact details on an existing product order?
  phrasing_ops: 4
  slug: mef-productorder-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The quote API from MEF — 2 operation(s) for quote.
  name: MEF Quote API
  phrasing_intents:
  - id: listQuote
    intent: List quotes
    question: Which quotes have I requested for a project?
  - id: createQuote
    intent: Request a quote for a product
    question: How do I ask a seller how much an installation will cost?
  - id: retrieveQuote
    intent: Get a quote by ID
    question: What are the details of a specific quote?
  phrasing_ops: 3
  slug: mef-quote-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The quote operations API from MEF — 2 operation(s) for quote operations.
  name: MEF quote operations API
  phrasing_intents:
  - id: cancelQuote
    intent: Cancel a quote
    question: How do I cancel a quote the buyer no longer wants?
  - id: declineQuote
    intent: Decline a quote
    question: How do I decline a quote a buyer has submitted?
  phrasing_ops: 2
  slug: mef-quote-operations-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The resumeTestJob API from MEF — 2 operation(s) for resumetestjob.
  name: MEF Resume Test Job API
  phrasing_intents:
  - id: listResumeTestJob
    intent: List test job resumption requests
    question: Which test job resumption requests were created after a certain date?
  - id: createResumeTestJob
    intent: Resume a test job
    question: How do I resume a test job that was previously suspended?
  - id: retrieveResumeTestJob
    intent: Get a test job resumption request
    question: What is the status of a specific test job resumption request?
  phrasing_ops: 3
  slug: mef-resumetestjob-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The searchTimeSlot API from MEF — 1 operation(s) for searchtimeslot.
  name: MEF Search Time Slot API
  phrasing_intents:
  - id: createSearchTimeSlot
    intent: Search available appointment time slots
    question: Can I find available times for a technician to visit a customer?
  phrasing_ops: 1
  slug: mef-searchtimeslot-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: Mechanisms for BUS to query and retrieve *ServiceInstances*.
  name: MEF Service API
  phrasing_intents:
  - id: serviceFind
    intent: List services
    question: Which services are currently active?
  - id: serviceGet
    intent: Get a service
    question: How do I look up one service by its ID?
  phrasing_ops: 2
  slug: mef-service-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: Operations for Service Order Resource
  name: MEF Service Order API
  phrasing_intents:
  - id: listServiceOrder
    intent: List service orders
    question: Which service orders are still in progress?
  - id: createServiceOrder
    intent: Create a service order
    question: How do I place a new service order for a customer?
  - id: retrieveServiceOrder
    intent: Get a service order
    question: What is the status of a specific service order?
  phrasing_ops: 3
  slug: mef-service-order-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: Mechanism for SOF to publish *ServiceSpecification* notifications to BUS
  name: MEF Service Specification Notification API
  phrasing_intents:
  - id: serviceSpecificationCreateNotification
    intent: Notify of a service specification creation
    question: How does the orchestration function tell business applications a service specification was created?
  - id: serviceSpecificationDeleteNotification
    intent: Notify on service specification deletion
    question: How does the orchestrator tell business listeners a service specification was deleted?
  - id: serviceSpecificationChangeNotification
    intent: Notify of a service specification state change
    question: How does the orchestration function tell business applications a service specification changed state?
  phrasing_ops: 3
  slug: mef-servicespecificationnotification-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: Groups all operations related to subscribed topics and subscription management.
  name: MEF Subscription API
  phrasing_intents:
  - id: subscriptionList
    intent: List my topic subscriptions
    question: Which topics am I subscribed to?
  - id: subscribeTopic
    intent: Subscribe to a topic
    question: How do I subscribe to a topic so I can start receiving its data?
  - id: unsubscribeTopic
    intent: Unsubscribe from a topic
    question: How do I stop receiving a topic's data by removing my subscription?
  - id: subscriptionById
    intent: Get a topic subscription
    question: What protocol and topic does a specific subscription use?
  phrasing_ops: 4
  slug: mef-subscription-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The suspendTestJob API from MEF — 2 operation(s) for suspendtestjob.
  name: MEF Suspend Test Job API
  phrasing_intents:
  - id: listSuspendTestJob
    intent: List test job suspension requests
    question: Which test jobs have been suspended in the service verification system?
  - id: createSuspendTestJob
    intent: Suspend a test job
    question: How do I suspend a test job during service verification?
  - id: retrieveSuspendTestJob
    intent: Get a suspended test job
    question: What is the status of a suspended test job?
  phrasing_ops: 3
  slug: mef-suspendtestjob-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The tapi-common API from MEF — 18 operation(s) for tapi-common.
  name: MEF Tapi Common API
  phrasing_intents:
  - id: getDataContext
    intent: Get the TAPI data context
    question: What is the current TAPI data context?
  - id: getDataContextConnection={uuid}
    intent: Get a connectivity connection
    question: How do I read a single connectivity connection by its UUID?
  - id: getDataContextConnection={uuid}SwitchControl={switchControlUuid}
    intent: Get a switch control on a connection
    question: Can I read a switch control attached to a connectivity connection?
  - id: getDataContextConnectivityService={uuid}
    intent: Get a connectivity service
    question: How do I fetch a connectivity service by UUID?
  - id: getDataContextNwTopologyService
    intent: Get the network topology service
    question: Which network topology service is available in the TAPI context?
  - id: getDataContextPathCompService={uuid}
    intent: Get a path computation service
    question: How do I fetch a path computation service by UUID?
  - id: getDataContextPath={uuid}
    intent: Get a computed path
    question: How do I read a computed path by its UUID?
  - id: getDataContextServiceInterfacePoint={uuid}
    intent: Get a service interface point
    question: How do I fetch a service interface point by UUID?
  phrasing_ops: 18
  slug: mef-tapi-common-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The tapi-connectivity API from MEF — 6 operation(s) for tapi-connectivity.
  name: MEF Tapi Connectivity API
  phrasing_intents:
  - id: postOperationsCreateConnectivityService
    intent: Create a connectivity service
    question: How do I provision a new connectivity service?
  - id: postOperationsDeleteConnectivityService
    intent: Delete a connectivity service
    question: How do I tear down a connectivity service I no longer need?
  - id: postOperationsGetConnectionDetails
    intent: Get connection details for a service
    question: What connection details are available for a connectivity service?
  - id: postOperationsGetConnectivityServiceDetails
    intent: Get details of a connectivity service
    question: What are the details of a specific connectivity service?
  - id: postOperationsGetConnectivityServiceList
    intent: List connectivity services
    question: Which connectivity services do I have provisioned?
  - id: postOperationsUpdateConnectivityService
    intent: Update a connectivity service
    question: How do I change the details of an existing connectivity service?
  phrasing_ops: 6
  slug: mef-tapi-connectivity-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The tapi-path-computation API from MEF — 3 operation(s) for tapi-path-computation.
  name: MEF Tapi Path Computation API
  phrasing_intents:
  - id: postOperationsComputeP2PPath
    intent: Compute a point-to-point path
    question: Can I compute a new point-to-point path for a service?
  - id: postOperationsDeleteP2PPath
    intent: Delete a point-to-point path
    question: How do I tear down a point-to-point path?
  - id: postOperationsOptimizeP2PPath
    intent: Optimize a point-to-point path
    question: Can I optimize an existing point-to-point path?
  phrasing_ops: 3
  slug: mef-tapi-path-computation-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The tapi-topology API from MEF — 5 operation(s) for tapi-topology.
  name: MEF Tapi Topology API
  phrasing_intents:
  - id: postOperationsGetLinkDetails
    intent: Get details of a network link
    question: What are the details of a specific link in the network topology?
  - id: postOperationsGetNodeDetails
    intent: Get details of a network node
    question: What are the details of a specific node in the network topology?
  - id: postOperationsGetNodeEdgePointDetails
    intent: Get details of a node edge point
    question: What are the details of a specific edge point on a node?
  - id: postOperationsGetTopologyDetails
    intent: Get details of a network topology
    question: What are the details of a specific network topology?
  - id: postOperationsGetTopologyList
    intent: List network topologies
    question: Which network topologies are available?
  phrasing_ops: 5
  slug: mef-tapi-topology-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The testJob API from MEF — 2 operation(s) for testjob.
  name: MEF Test Job API
  phrasing_intents:
  - id: listTestJob
    intent: List service test jobs
    question: Which service test jobs are scheduled for a given service?
  - id: createTestJob
    intent: Create a service test job
    question: How do I schedule a test between two services?
  - id: retrieveTestJob
    intent: Get a service test job
    question: What are the details of one test job?
  phrasing_ops: 3
  slug: mef-testjob-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The testProfile API from MEF — 2 operation(s) for testprofile.
  name: MEF Test Profile API
  phrasing_intents:
  - id: listTestProfile
    intent: List test profiles
    question: Which test profiles are defined for a service specification?
  - id: createTestProfile
    intent: Create a test profile
    question: How do I define a test profile for a service?
  - id: retrieveTestProfile
    intent: Get a test profile
    question: What configuration does a specific test profile have?
  - id: deleteTestProfile
    intent: Delete a test profile
    question: How do I remove a test profile?
  - id: modifyTestProfile
    intent: Update a test profile
    question: Can I change the status of an existing test profile?
  phrasing_ops: 5
  slug: mef-testprofile-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: Groups all operations related to the available topic.
  name: MEF Topic API
  phrasing_intents:
  - id: topicList
    intent: List topics available for subscription
    question: Which topics can I subscribe to for performance monitoring data?
  - id: topicById
    intent: Get an available topic
    question: What details are available for a specific topic?
  phrasing_ops: 2
  slug: mef-topic-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The troubleTicket operations API from MEF — 3 operation(s) for troubleticket operations.
  name: MEF troubleTicket operations API
  phrasing_intents:
  - id: cancelTroubleTicket
    intent: Cancel a trouble ticket
    question: How do I cancel a trouble ticket a buyer opened?
  - id: closeTroubleTicket
    intent: Close a trouble ticket
    question: How do I close a trouble ticket and confirm its resolution?
  - id: reopenTroubleTicket
    intent: Reopen a trouble ticket
    question: How do I reopen a trouble ticket that was closed?
  phrasing_ops: 3
  slug: mef-troubleticket-operations-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The workorder API from MEF — 2 operation(s) for workorder.
  name: MEF Workorder API
  phrasing_intents:
  - id: retrieveWorkOrder
    intent: Get a work order by ID
    question: What is the status and details of a work order?
  - id: listWorkOrder
    intent: List work orders
    question: Which work orders are open for a trouble ticket?
  phrasing_ops: 2
  slug: mef-workorder-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The events subscription API from MEF, for events subscription.
  name: MEF events subscription API
  phrasing_intents:
  - id: registerListener
    intent: Subscribe to alarm notifications
    question: How do I get notified when an alarm is raised?
  - id: retrieveHub
    intent: Get an alarm notification hub
    question: What is the status of a notification hub I registered?
  - id: unregisterListener
    intent: Unsubscribe from alarm notifications
    question: How do I stop receiving alarm notifications?
  phrasing_ops: 3
  slug: mef-events-subscription-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The Buyer/Client's endpoint to send particular event types notifications to.
  name: MEF Notification listeners API
  phrasing_intents:
  - id: alarmCommentEvent
    intent: Notify on an alarm attribute value change
    question: How do I send an alarm attribute value change notification?
  - id: alarmCreateEvent
    intent: Notify on a new alarm
    question: How do I send an alarm creation notification?
  - id: alarmDeleteEvent
    intent: Notify on an alarm deletion
    question: How do I send an alarm deletion notification?
  - id: alarmAcknowledgeEvent
    intent: Notify on an alarm state change
    question: How do I send an alarm state change notification?
  - id: listenToAppointmentAttributeValueChangeEvent
    intent: Notify on an appointment attribute value change
    question: How do I send an appointment attribute value change notification?
  - id: listenToAppointmentStatusChangeEvent
    intent: Notify on an appointment status change
    question: How do I send an appointment status change notification?
  - id: listenToCustomerBillCreateEvent
    intent: Notify on a customer bill creation
    question: How do I send a customer bill creation notification?
  - id: listenToCustomerBillStateChangeEvent
    intent: Notify on a customer bill state change
    question: How do I send a customer bill state change notification?
  phrasing_ops: 80
  slug: mef-notification-listeners-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The Performance Report API from MEF, for performance report.
  name: MEF Performance Report API
  phrasing_intents:
  - id: listPerformanceReport
    intent: List performance reports
    question: Which performance reports were generated for a given service?
  - id: createPerformanceReport
    intent: Create a performance report
    question: How do I generate a performance report for a monitored object?
  - id: retrievePerformanceReport
    intent: Get a performance report
    question: What are the details of one performance report?
  - id: performanceReportComplexQuery
    intent: Run a complex performance report query
    question: Can I run a complex query across performance reports with many filters?
  phrasing_ops: 4
  slug: mef-performance-report-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The Product Specification API from MEF, for product specification.
  name: MEF Product Specification API
  phrasing_intents:
  - id: listProductSpecification
    intent: List product specifications
    question: Which product specifications exist in the catalog?
  - id: retrieveProductSpecification
    intent: Get a product specification
    question: How do I look up one product specification by ID?
  phrasing_ops: 2
  slug: mef-product-specification-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: Mechanisms for BUS to query and retrieve *ServiceSpecifications*.
  name: MEF Service Specification API
  phrasing_intents:
  - id: serviceSpecificationFind
    intent: List service specifications from the catalog
    question: Which service specifications are available in the catalog?
  - id: serviceSpecificationGet
    intent: Retrieve a service specification
    question: How do I look up one service specification by its id?
  phrasing_ops: 2
  slug: mef-service-specification-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The Test Result API from MEF, for test result.
  name: MEF Test Result API
  phrasing_intents:
  - id: listTestResult
    intent: List test results
    question: Which test results were run on a particular test job?
  - id: retrieveTestResult
    intent: Get a test result
    question: How do I see the details of one test result?
  phrasing_ops: 2
  slug: mef-test-result-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The trackingRecord API from MEF, for trackingrecord.
  name: MEF Tracking Record API
  phrasing_intents:
  - id: listTrackingRecord
    intent: List tracking records of job or report changes
    question: What changes have been logged on a fault management job or report?
  phrasing_ops: 1
  slug: mef-trackingrecord-api
- baseURL: https://{server}:{port}{basePath}
  baseurl_source: declared
  description: The Trouble Ticket API from MEF, for trouble ticket.
  name: MEF Trouble Ticket API
  phrasing_intents:
  - id: listTroubleTicket
    intent: List trouble tickets
    question: Which trouble tickets has my buyer account raised?
  - id: createTroubleTicket
    intent: Report a trouble ticket
    question: How do I report a problem with the product to the seller?
  - id: retrieveTroubleTicket
    intent: Get a trouble ticket
    question: What is the status of a specific trouble ticket?
  - id: patchTroubleTicket
    intent: Update a trouble ticket
    question: Can I change the priority of a trouble ticket I already opened?
  phrasing_ops: 4
  slug: mef-trouble-ticket-api
artifact_total: 283
asyncapis:
- description: ''
  name: MEF 133.1 streaming template
  slug: mef-lso-interlude-performance.template-asyncapi
- description: ''
  name: Mef Webhooks
  slug: mef-webhooks
collections:
- collection_type: open
  name: Alarm Management
  slug: open-mef-lso-allegro-alarm-management
- collection_type: open
  name: Alarm Notification
  slug: open-mef-lso-allegro-alarm-notification
- collection_type: open
  name: Fault Management
  slug: open-mef-lso-allegro-fault-management
- collection_type: open
  name: Fault Management Notification
  slug: open-mef-lso-allegro-fault-notification
- collection_type: open
  name: Performance Monitoring
  slug: open-mef-lso-allegro-performance-monitoring
- collection_type: open
  name: Performance Monitoring Notification
  slug: open-mef-lso-allegro-performance-notification
- collection_type: open
  name: Service Function Testing Notification
  slug: open-mef-lso-allegro-service-function-test-notification
- collection_type: open
  name: Service Function Testing
  slug: open-mef-lso-allegro-service-function-test
- collection_type: open
  name: Service Inventory Management
  slug: open-mef-lso-allegro-service-inventory-management
- collection_type: open
  name: Service Inventory Notification
  slug: open-mef-lso-allegro-service-inventory-notification
- collection_type: open
  name: Service Ordering Management
  slug: open-mef-lso-allegro-service-ordering-management
- collection_type: open
  name: Service Ordering Notification
  slug: open-mef-lso-allegro-service-ordering-notification
- collection_type: open
  name: Streaming Management
  slug: open-mef-lso-allegro-streaming-management-all-in-one
- collection_type: open
  name: Streaming Management
  slug: open-mef-lso-allegro-streaming-management
- collection_type: open
  name: Appointment Management
  slug: open-mef-lso-cantata-appointment-management
- collection_type: open
  name: Appointment Management Notification
  slug: open-mef-lso-cantata-appointment-notification
- collection_type: open
  name: Billing Management
  slug: open-mef-lso-cantata-billing-management
- collection_type: open
  name: Billing Notification
  slug: open-mef-lso-cantata-billing-notification
- collection_type: open
  name: Circuit Impairment and Maintenance Notification
  slug: open-mef-lso-cantata-circuit-impairment-and-maintenance-notification
- collection_type: open
  name: Circuit Impairment and Maintenance
  slug: open-mef-lso-cantata-circuit-impairment-and-maintenance
- collection_type: open
  name: Geographic Address Management
  slug: open-mef-lso-cantata-geographic-address-management
- collection_type: open
  name: Geographic Address Notification
  slug: open-mef-lso-cantata-geographic-address-notification
- collection_type: open
  name: Geographic Site Management
  slug: open-mef-lso-cantata-geographic-site-management
- collection_type: open
  name: Product Catalog Notification
  slug: open-mef-lso-cantata-product-catalog-notification
- collection_type: open
  name: Product Catalog
  slug: open-mef-lso-cantata-product-catalog
- collection_type: open
  name: Product Inventory Management
  slug: open-mef-lso-cantata-product-inventory-management
- collection_type: open
  name: Product Offering Availability And Pricing Discovery Management
  slug: open-mef-lso-cantata-product-offering-availability-and-pricing-discovery
- collection_type: open
  name: Product Offering Qualification Management
  slug: open-mef-lso-cantata-product-offering-qualification-management
- collection_type: open
  name: Product Offering Qualification Notification
  slug: open-mef-lso-cantata-product-offering-qualification-notification
- collection_type: open
  name: Product Ordering Management
  slug: open-mef-lso-cantata-product-order-management
- collection_type: open
  name: Product Ordering Notification
  slug: open-mef-lso-cantata-product-order-notification
- collection_type: open
  name: Quote Management
  slug: open-mef-lso-cantata-quote-management
- collection_type: open
  name: Quote Notification
  slug: open-mef-lso-cantata-quote-notification
- collection_type: open
  name: Trouble Ticket and Incident Management
  slug: open-mef-lso-cantata-trouble-ticket-management
- collection_type: open
  name: Trouble Ticket and Incident Notification
  slug: open-mef-lso-cantata-trouble-ticket-notification
- collection_type: open
  name: WorkOrder Management
  slug: open-mef-lso-cantata-workorder-management
- collection_type: open
  name: WorkOrder Management Notification
  slug: open-mef-lso-cantata-workorder-notification
- collection_type: open
  name: Alarm Management
  slug: open-mef-lso-interlude-alarm-management
- collection_type: open
  name: Alarm Notification
  slug: open-mef-lso-interlude-alarm-notification
- collection_type: open
  name: Fault Management
  slug: open-mef-lso-interlude-fault-management
- collection_type: open
  name: Fault Management Notification
  slug: open-mef-lso-interlude-fault-notification
- collection_type: open
  name: Performance Monitoring
  slug: open-mef-lso-interlude-performance-monitoring
- collection_type: open
  name: Performance Monitoring Notification
  slug: open-mef-lso-interlude-performance-notification
- collection_type: open
  name: Service Function Testing Notification
  slug: open-mef-lso-interlude-service-function-test-notification
- collection_type: open
  name: Service Function Testing
  slug: open-mef-lso-interlude-service-function-test
- collection_type: open
  name: Service Inventory Management
  slug: open-mef-lso-interlude-service-inventory-management
- collection_type: open
  name: Service Inventory Notification
  slug: open-mef-lso-interlude-service-inventory-notification
- collection_type: open
  name: Service Ordering Management
  slug: open-mef-lso-interlude-service-ordering-management
- collection_type: open
  name: Service Ordering Notification
  slug: open-mef-lso-interlude-service-ordering-notification
- collection_type: open
  name: Streaming Management
  slug: open-mef-lso-interlude-streaming-management-all-in-one
- collection_type: open
  name: Streaming Management
  slug: open-mef-lso-interlude-streaming-management
- collection_type: open
  name: Alarm Management
  slug: open-mef-lso-legato-alarm-management
- collection_type: open
  name: Alarm Notification
  slug: open-mef-lso-legato-alarm-notification
- collection_type: open
  name: Fault Management
  slug: open-mef-lso-legato-fault-management
- collection_type: open
  name: Fault Management Notification
  slug: open-mef-lso-legato-fault-notification
- collection_type: open
  name: Performance Monitoring
  slug: open-mef-lso-legato-performance-monitoring
- collection_type: open
  name: Performance Monitoring Notification
  slug: open-mef-lso-legato-performance-notification
- collection_type: open
  name: Legato Service Catalog API
  slug: open-mef-lso-legato-service-catalog-api
- collection_type: open
  name: Legato Service Catalog Notification API
  slug: open-mef-lso-legato-service-catalog-notification-api
- collection_type: open
  name: Service Function Testing Notification
  slug: open-mef-lso-legato-service-function-test-notification
- collection_type: open
  name: Service Function Testing
  slug: open-mef-lso-legato-service-function-test
- collection_type: open
  name: Service Inventory Management
  slug: open-mef-lso-legato-service-inventory-management
- collection_type: open
  name: Service Inventory Notification
  slug: open-mef-lso-legato-service-inventory-notification
- collection_type: open
  name: Service Ordering Management
  slug: open-mef-lso-legato-service-ordering-management
- collection_type: open
  name: Service Ordering Notification
  slug: open-mef-lso-legato-service-ordering-notification
- collection_type: open
  name: Streaming Management
  slug: open-mef-lso-legato-streaming-management-all-in-one
- collection_type: open
  name: Streaming Management
  slug: open-mef-lso-legato-streaming-management
- collection_type: open
  name: mef-common,tapi-topology,tapi-common,tapi-connectivity,mef-common-types,nrm-connectivity,nrp-interface API
  slug: open-mef-lso-presto-nrp-rcp-only
- collection_type: open
  name: mef-common,tapi-topology,tapi-common,tapi-connectivity,mef-common-types,nrm-connectivity,nrp-interface API
  slug: open-mef-lso-presto-nrp-rpc-only-simplified-hierarchy
- collection_type: open
  name: mef-common,tapi-topology,tapi-common,tapi-connectivity,mef-common-types,nrm-connectivity,nrp-interface API
  slug: open-mef-lso-presto-nrp-simplified-hierarchy
- collection_type: open
  name: Network Resource Provisioning
  slug: open-mef-lso-presto-nrp
- collection_type: open
  name: Appointment Management
  slug: open-mef-lso-sonata-appointment-management
- collection_type: open
  name: Appointment Management Notification
  slug: open-mef-lso-sonata-appointment-notification
- collection_type: open
  name: Billing Management
  slug: open-mef-lso-sonata-billing-management
- collection_type: open
  name: Billing Notification
  slug: open-mef-lso-sonata-billing-notification
- collection_type: open
  name: Circuit Impairment and Maintenance Notification
  slug: open-mef-lso-sonata-circuit-impairment-and-maintenance-notification
- collection_type: open
  name: Circuit Impairment and Maintenance
  slug: open-mef-lso-sonata-circuit-impairment-and-maintenance
- collection_type: open
  name: Geographic Address Management
  slug: open-mef-lso-sonata-geographic-address-management
- collection_type: open
  name: Geographic Address Notification
  slug: open-mef-lso-sonata-geographic-address-notification
- collection_type: open
  name: Geographic Site Management
  slug: open-mef-lso-sonata-geographic-site-management
- collection_type: open
  name: Product Catalog Notification
  slug: open-mef-lso-sonata-product-catalog-notification
- collection_type: open
  name: Product Catalog
  slug: open-mef-lso-sonata-product-catalog
- collection_type: open
  name: Product Inventory Management
  slug: open-mef-lso-sonata-product-inventory-management
- collection_type: open
  name: Product Offering Availability And Pricing Discovery Management
  slug: open-mef-lso-sonata-product-offering-availability-and-pricing-discovery
- collection_type: open
  name: Product Offering Qualification Management
  slug: open-mef-lso-sonata-product-offering-qualification-management
- collection_type: open
  name: Product Offering Qualification Notification
  slug: open-mef-lso-sonata-product-offering-qualification-notification
- collection_type: open
  name: Product Ordering Management
  slug: open-mef-lso-sonata-product-order-management
- collection_type: open
  name: Product Ordering Notification
  slug: open-mef-lso-sonata-product-order-notification
- collection_type: open
  name: Quote Management
  slug: open-mef-lso-sonata-quote-management
- collection_type: open
  name: Quote Notification
  slug: open-mef-lso-sonata-quote-notification
- collection_type: open
  name: Trouble Ticket and Incident Management
  slug: open-mef-lso-sonata-trouble-ticket-management
- collection_type: open
  name: Trouble Ticket and Incident Notification
  slug: open-mef-lso-sonata-trouble-ticket-notification
- collection_type: open
  name: WorkOrder Management
  slug: open-mef-lso-sonata-workorder-management
- collection_type: open
  name: WorkOrder Management Notification
  slug: open-mef-lso-sonata-workorder-notification
common:
- group: agent
  href: https://artifacts.apis.io/mef/agentic-access/mef-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mef-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mef/rules/mef-rules.yml
  title: ''
  type: Spectral
  url: rules/mef-rules.yml
- group: design
  href: https://artifacts.apis.io/mef/json-ld/mef-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mef-context.jsonld
- group: design
  href: https://artifacts.apis.io/mef/vocabulary/mef-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mef-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/mef/lifecycle/mef-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mef-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/mef/hosts/mef-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mef-hosts.yml
- group: other
  href: https://artifacts.apis.io/mef/vendors/mef-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mef-vendors.yml
- group: build
  href: https://artifacts.apis.io/mef/packages/mef-packages.yml
  title: ''
  type: SDKs
  url: packages/mef-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.mplify.net/news/
- group: other
  href: https://artifacts.apis.io/mef/capabilities/mef-capability-edges.yml
  title: MEF Business Capability Map
  type: CapabilityMap
  url: capabilities/mef-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mef/overlays/mef-lso-legato-service-catalog-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mef-lso-legato-service-catalog-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mef/overlays/mef-lso-legato-service-catalog-notification-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mef-lso-legato-service-catalog-notification-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/mef/security/mef-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mef-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mplify.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lso.mplify.net/
- group: docs
  title: ''
  type: Documentation
  url: https://lso.mplify.net/api-catalog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MEF-GIT
- group: build
  title: ''
  type: SDK
  url: https://lso.mplify.net/lso-api-sdk-releases
- group: build
  title: LSO Tools
  type: Tools
  url: https://lso.mplify.net/lso-tools
- group: build
  title: LSO API Blender
  type: Tools
  url: https://lso.mef.net/api-blender
- group: docs
  title: LSO Payload Catalog
  type: Documentation
  url: https://lso.mplify.net/lso-payload-catalog
- group: docs
  title: Network APIs
  type: Documentation
  url: https://lso.mplify.net/network-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://lso.mplify.net/evaluate-lso-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://lso.mplify.net/implement-lso-apis
- group: operate
  title: ''
  type: Support
  url: https://lso.mplify.net/support
- group: auth
  title: MEF 3.0 LSO API Certification Program
  type: Certification
  url: https://www.mplify.net/certification/testing-certifications-for-lso-apis/lso-api-certification/
- group: design
  title: LSO API Onboarding & Interop Test (OIT) Service
  type: Testing
  url: https://www.mplify.net/certification/testing-certifications-for-lso-apis/lso-api-test-service/
- group: company
  title: ''
  type: Partners
  url: https://www.mplify.net/service-automation/lso-api-implementation/lso-partners-directory/
- group: other
  title: MEF LSO APIs for Business Automation
  type: Overview
  url: https://www.mplify.net/lso/
- group: other
  title: Mplify Wiki (member-gated content)
  type: Wiki
  url: https://wiki.mplify.net/
- group: other
  title: ''
  type: Membership
  url: https://www.mplify.net/join-mplify/
- group: commercial
  title: Apache License 2.0
  type: License
  url: https://github.com/MEF-GIT/MEF-LSO-Sonata-SDK/blob/kylie/LICENSE
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mplifyalliance/
- group: company
  title: ''
  type: Bluesky
  url: https://bsky.app/profile/mplifyalliance.bsky.social
- group: agent
  href: https://artifacts.apis.io/mef/mcp/mef-mcp.yml
  title: Mplify LSO MCP servers (self-hosted, one per Seller-side API)
  type: MCPServer
  url: mcp/mef-mcp.yml
- group: build
  href: https://artifacts.apis.io/mef/mcp/mef-tool-crosswalk.yml
  title: MCP tool to OpenAPI operation crosswalk
  type: ToolCrosswalk
  url: mcp/mef-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mef/llms/mef-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mef-llms.txt
- group: auth
  href: https://artifacts.apis.io/mef/scopes/mef-scopes.yml
  title: LSO OAuth 2.0 client-credentials scopes (218)
  type: OAuthScopes
  url: scopes/mef-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mef/authentication/mef-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mef-authentication.yml
- group: design
  href: https://artifacts.apis.io/mef/errors/mef-problem-types.yml
  title: LSO Error envelope and enumerated error codes
  type: ErrorCatalog
  url: errors/mef-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mef/conventions/mef-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mef-conventions.yml
- group: design
  href: https://artifacts.apis.io/mef/conformance/mef-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mef-conformance.yml
- group: design
  href: https://artifacts.apis.io/mef/lifecycle/mef-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mef-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mef/changelog/mef-changelog.yml
  title: LSO SDK release train (aretha through kylie)
  type: ChangeLog
  url: changelog/mef-changelog.yml
- group: start
  href: https://artifacts.apis.io/mef/sandbox/mef-sandbox.yml
  title: LSO API Test Service and API Blending Tool
  type: Sandbox
  url: sandbox/mef-sandbox.yml
- group: build
  href: https://artifacts.apis.io/mef/packages/mef-packages.yml
  title: ''
  type: Packages
  url: packages/mef-packages.yml
- group: build
  href: https://artifacts.apis.io/mef/cli/mef-cli.yml
  title: mplify-mcp-server runner CLI
  type: CLI
  url: cli/mef-cli.yml
- group: design
  href: https://artifacts.apis.io/mef/data-model/mef-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mef-data-model.yml
- group: design
  href: https://artifacts.apis.io/mef/asyncapi/mef-webhooks.yml
  title: TM Forum hub/listener event catalog (39 notification APIs)
  type: Webhooks
  url: asyncapi/mef-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mef/skills/mef-sonata-quote-to-order.md
  title: LSO Sonata quote-to-order
  type: AgentSkill
  url: skills/mef-sonata-quote-to-order.md
- group: agent
  href: https://artifacts.apis.io/mef/skills/mef-trouble-ticket-lifecycle.md
  title: LSO trouble ticket lifecycle
  type: AgentSkill
  url: skills/mef-trouble-ticket-lifecycle.md
- group: agent
  href: https://artifacts.apis.io/mef/skills/mef-legato-service-order-and-inventory.md
  title: LSO Legato service order and inventory
  type: AgentSkill
  url: skills/mef-legato-service-order-and-inventory.md
- group: agent
  href: https://artifacts.apis.io/mef/skills/mef-performance-and-fault-jobs.md
  title: LSO performance and fault management jobs
  type: AgentSkill
  url: skills/mef-performance-and-fault-jobs.md
- group: agent
  href: https://artifacts.apis.io/mef/skills/mef-subscribe-to-lso-events.md
  title: Subscribe to LSO events
  type: AgentSkill
  url: skills/mef-subscribe-to-lso-events.md
- group: agent
  href: https://artifacts.apis.io/mef/skills/mef-run-lso-mcp-server.md
  title: Run an LSO API as an MCP server
  type: AgentSkill
  url: skills/mef-run-lso-mcp-server.md
- group: docs
  title: LSO API Catalog
  type: APIReference
  url: https://lso.mplify.net/api-catalog
- group: build
  title: MEF 99.1 / MEF 101 Service Ordering Management Postman collection
  type: Postman
  url: https://raw.githubusercontent.com/MEF-GIT/MEF-LSO-Interlude-SDK/kylie/documentation/serviceSchema/carrierEthernet/Postman/MEF%2099_1_with_MEF%20101%20Service%20Ordering%20Management.postman_collection.json
- group: company
  title: Edge VIEW Blog
  type: Blog
  url: https://www.mplify.net/edge-view-blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mplify.net/edge-view-blog/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mplify.net/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mplify.net/terms-of-use/
- group: operate
  title: LSO Developer Community
  type: Community
  url: https://www.mplify.net/service-automation/lso-api-implementation/lso-developer-community/
- group: start
  title: Join Mplify (membership registration)
  type: SignUp
  url: https://www.mplify.net/join-mplify/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.mplify.net/contact-us/
- group: commercial
  href: https://artifacts.apis.io/mef/terms/mef-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mef-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mef/privacy/mef-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mef-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/mef/data-license/mef-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mef-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: 'Identity guard (roadmap#1203): the record names MEF, but the body the pass wrote describes a different business -- the recorded name ''MEF'' was replaced with ''Mplify Alliance'', which shares nothing with it'
  evidence:
  - status: null
    url: https://www.mplify.net/
  reason: domain-reassigned
  state: none
created: '2026-07-25'
description: 'MEF — rebranded as Mplify Alliance on 24 June 2025 — is a US-headquartered nonprofit industry alliance of network, cloud, cybersecurity and enterprise organizations that defines the standards behind Carrier Ethernet, SD-WAN, SASE and Network-as-a-Service, and that publishes the LSO (Lifecycle Service Orchestration) API suite used by carriers to automate wholesale and inter-provider business and operational transactions. MEF sits on the wireline/standards side of the telecom value chain: it does not operate a network and sells no connectivity, it produces specifications, SDKs, an interop test service and the MEF 3.0 LSO API Certification Program that service providers and their software vendors implement. Its API posture is unusually open for this sector — the LSO Cantata, Sonata, Allegro, Interlude, Legato and Presto SDKs are published as Apache-2.0 OpenAPI documents in the public MEF-GIT GitHub organization, and lso.mplify.net is a genuine, no-login developer portal with an
  API catalog, payload catalog, an API blending tool and SDK release downloads. The membership wall sits one layer in, not around the specs: the per-API Developer Guides on GitHub and the test-requirements documents on the Mplify wiki are member-only, while the machine-readable API definitions themselves are free to anyone. On network APIs MEF is a GSMA Open Gateway MOU signatory (announced 11 November 2025, alongside the GSMA, the Linux Foundation and TM Forum) and ships a pre-standard LSO Quality on Demand payload schema explicitly aligned to the CAMARA QoD API — it complements CAMARA on the wireline side rather than exposing CAMARA endpoints itself, because it has no network to expose.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Alarm_Common
  property_count: 16
  slug: mef-alarm-common
- name: Alarm
  property_count: 25
  slug: mef-alarm
- name: Appointment_Create
  property_count: 5
  slug: mef-appointment-create
- name: Appointment_Find
  property_count: 6
  slug: mef-appointment-find
- name: Appointment
  property_count: 9
  slug: mef-appointment
- name: Appointment_Update
  property_count: 5
  slug: mef-appointment-update
- name: AsyncAPIModel
  property_count: 0
  slug: mef-async-apimodel
- name: CancelFaultManagementJob
  property_count: 5
  slug: mef-cancel-fault-management-job
- name: CancelFaultManagementJobStateChangeEvent
  property_count: 4
  slug: mef-cancel-fault-management-job-state-change-event
- name: CancelPerformanceJob
  property_count: 5
  slug: mef-cancel-performance-job
- name: CancelPerformanceJobStateChangeEvent
  property_count: 4
  slug: mef-cancel-performance-job-state-change-event
- name: CancelProductOrder_Create
  property_count: 4
  slug: mef-cancel-product-order-create
- name: CancelProductOrder_Find
  property_count: 4
  slug: mef-cancel-product-order-find
- name: CancelProductOrder
  property_count: 9
  slug: mef-cancel-product-order
- name: CancelTestJob_Common
  property_count: 2
  slug: mef-cancel-test-job-common
- name: CancelTestJob
  property_count: 7
  slug: mef-cancel-test-job
- name: CimIncident
  property_count: 19
  slug: mef-cim-incident
- name: CustomerBill_Find
  property_count: 6
  slug: mef-customer-bill-find
- name: CustomerBillItem
  property_count: 15
  slug: mef-customer-bill-item
- name: CustomerBill
  property_count: 25
  slug: mef-customer-bill
- name: EventSubscriptionInput
  property_count: 2
  slug: mef-event-subscription-input
- name: EventSubscription
  property_count: 3
  slug: mef-event-subscription
- name: FaultManagementJobComplexQuery_Create
  property_count: 12
  slug: mef-fault-management-job-complex-query-create
- name: FaultManagementJob_Create
  property_count: 10
  slug: mef-fault-management-job-create
- name: FaultManagementJobReportPreparationErrorEvent
  property_count: 4
  slug: mef-fault-management-job-report-preparation-error-event
- name: FaultManagementJob
  property_count: 16
  slug: mef-fault-management-job
- name: FaultManagementReportComplexQuery_Create
  property_count: 13
  slug: mef-fault-management-report-complex-query-create
- name: FaultManagementReport_Find
  property_count: 11
  slug: mef-fault-management-report-find
- name: FaultManagementReport
  property_count: 15
  slug: mef-fault-management-report
- name: GeographicAddress
  property_count: 9
  slug: mef-geographic-address
- name: GeographicAddressValidation_Create
  property_count: 2
  slug: mef-geographic-address-validation-create
- name: GeographicAddressValidation
  property_count: 6
  slug: mef-geographic-address-validation
- name: GeographicSite_Query
  property_count: 7
  slug: mef-geographic-site-query
- name: GeographicSite
  property_count: 10
  slug: mef-geographic-site
- name: Incident_Find
  property_count: 13
  slug: mef-incident-find
- name: Incident
  property_count: 18
  slug: mef-incident
- name: MEFModifyProductOrderItemRequestedDeliveryDate_Create
  property_count: 3
  slug: mef-mefmodify-product-order-item-requested-delivery-date-create
- name: MEFModifyProductOrderItemRequestedDeliveryDate
  property_count: 7
  slug: mef-mefmodify-product-order-item-requested-delivery-date
- name: MEFProduct_Find
  property_count: 12
  slug: mef-mefproduct-find
- name: MEFProductOrderCharge_Find
  property_count: 6
  slug: mef-mefproduct-order-charge-find
- name: MEFProductOrderCharge
  property_count: 10
  slug: mef-mefproduct-order-charge
- name: MEFProductOrderCharge_Update
  property_count: 1
  slug: mef-mefproduct-order-charge-update
- name: MEFProduct
  property_count: 19
  slug: mef-mefproduct
- name: ModifyFaultManagementJob_Create
  property_count: 9
  slug: mef-modify-fault-management-job-create
- name: ModifyFaultManagementJob
  property_count: 13
  slug: mef-modify-fault-management-job
- name: ModifyFaultManagementJobStateChangeEvent
  property_count: 4
  slug: mef-modify-fault-management-job-state-change-event
- name: ModifyPerformanceJob_Create
  property_count: 7
  slug: mef-modify-performance-job-create
- name: ModifyPerformanceJob
  property_count: 11
  slug: mef-modify-performance-job
- name: ModifyPerformanceJobStateChangeEvent
  property_count: 4
  slug: mef-modify-performance-job-state-change-event
- name: ModifyTestJob_Common
  property_count: 10
  slug: mef-modify-test-job-common
- name: ModifyTestJob
  property_count: 15
  slug: mef-modify-test-job
- name: PerformanceJobComplexQuery_Create
  property_count: 9
  slug: mef-performance-job-complex-query-create
- name: PerformanceJob_Create
  property_count: 7
  slug: mef-performance-job-create
- name: PerformanceJobReportPreparationErrorEvent
  property_count: 4
  slug: mef-performance-job-report-preparation-error-event
- name: PerformanceJob
  property_count: 13
  slug: mef-performance-job
- name: PerformanceProfile_Create
  property_count: 9
  slug: mef-performance-profile-create
- name: PerformanceProfile
  property_count: 14
  slug: mef-performance-profile
- name: PerformanceProfile_Update
  property_count: 8
  slug: mef-performance-profile-update
- name: PricingDiscovery_Request
  property_count: 5
  slug: mef-pricing-discovery-request
- name: PricingDiscovery
  property_count: 6
  slug: mef-pricing-discovery
- name: ProductCategory
  property_count: 8
  slug: mef-product-category
- name: ProductOfferingAvailability_Request
  property_count: 5
  slug: mef-product-offering-availability-request
- name: ProductOfferingAvailability
  property_count: 6
  slug: mef-product-offering-availability
- name: ProductOffering_Find
  property_count: 14
  slug: mef-product-offering-find
- name: ProductOfferingQualification_Create
  property_count: 7
  slug: mef-product-offering-qualification-create
- name: ProductOfferingQualification_Find
  property_count: 6
  slug: mef-product-offering-qualification-find
- name: ProductOfferingQualification
  property_count: 13
  slug: mef-product-offering-qualification
- name: ProductOffering
  property_count: 26
  slug: mef-product-offering
- name: ProductOrder_Create
  property_count: 5
  slug: mef-product-order-create
- name: ProductOrder_Find
  property_count: 7
  slug: mef-product-order-find
- name: ProductOrder
  property_count: 14
  slug: mef-product-order
- name: ProductOrder_Update
  property_count: 5
  slug: mef-product-order-update
- name: Quote_Create
  property_count: 9
  slug: mef-quote-create
- name: Quote_Find
  property_count: 9
  slug: mef-quote-find
- name: QuoteOperationData
  property_count: 2
  slug: mef-quote-operation-data
- name: Quote
  property_count: 18
  slug: mef-quote
- name: ResumeTestJob_Common
  property_count: 2
  slug: mef-resume-test-job-common
- name: ResumeTestJob
  property_count: 7
  slug: mef-resume-test-job
- name: SearchTimeSlot_Create
  property_count: 2
  slug: mef-search-time-slot-create
- name: SearchTimeSlot
  property_count: 3
  slug: mef-search-time-slot
- name: ServiceAttributeValueChangeEvent
  property_count: 4
  slug: mef-service-attribute-value-change-event
- name: ServiceCreateEvent
  property_count: 4
  slug: mef-service-create-event
- name: ServiceDeleteEvent
  property_count: 4
  slug: mef-service-delete-event
- name: ServiceOrder_Create
  property_count: 9
  slug: mef-service-order-create
- name: ServiceOrder
  property_count: 16
  slug: mef-service-order
- name: Service
  property_count: 16
  slug: mef-service
- name: ServiceStateChangeEvent
  property_count: 4
  slug: mef-service-state-change-event
- name: SuspendTestJob_Common
  property_count: 2
  slug: mef-suspend-test-job-common
- name: SuspendTestJob
  property_count: 7
  slug: mef-suspend-test-job
- name: tapi.connectivity.ConnectionEndPoint
  property_count: 12
  slug: mef-tapi-connectivity-connection-end-point
- name: tapi.connectivity.Connection
  property_count: 10
  slug: mef-tapi-connectivity-connection
- name: tapi.connectivity.connectivitycontext.ConnectivityService
  property_count: 41
  slug: mef-tapi-connectivity-connectivitycontext-connectivity-service
- name: tapi.connectivity.CreateConnectivityServiceOutput
  property_count: 1
  slug: mef-tapi-connectivity-create-connectivity-service-output
- name: tapi.connectivity.DeleteConnectivityServiceOutput
  property_count: 1
  slug: mef-tapi-connectivity-delete-connectivity-service-output
- name: tapi.connectivity.GetConnectionDetailsInput
  property_count: 1
  slug: mef-tapi-connectivity-get-connection-details-input
- name: tapi.connectivity.GetConnectivityServiceDetailsOutput
  property_count: 1
  slug: mef-tapi-connectivity-get-connectivity-service-details-output
- name: tapi.connectivity.GetConnectivityServiceListOutput
  property_count: 1
  slug: mef-tapi-connectivity-get-connectivity-service-list-output
- name: tapi.connectivity.UpdateConnectivityServiceOutput
  property_count: 1
  slug: mef-tapi-connectivity-update-connectivity-service-output
- name: tapi.path.computation.ComputeP2PPathInput
  property_count: 1
  slug: mef-tapi-path-computation-compute-p2-ppath-input
- name: tapi.path.computation.ComputeP2PPathOutput
  property_count: 1
  slug: mef-tapi-path-computation-compute-p2-ppath-output
- name: tapi.path.computation.DeleteP2PPathInput
  property_count: 1
  slug: mef-tapi-path-computation-delete-p2-ppath-input
- name: tapi.path.computation.DeleteP2PPathOutput
  property_count: 1
  slug: mef-tapi-path-computation-delete-p2-ppath-output
- name: tapi.path.computation.OptimizeP2PPathInput
  property_count: 1
  slug: mef-tapi-path-computation-optimize-p2-ppath-input
- name: tapi.path.computation.OptimizeP2PPathOutput
  property_count: 1
  slug: mef-tapi-path-computation-optimize-p2-ppath-output
- name: tapi.topology.GetLinkDetailsInput
  property_count: 1
  slug: mef-tapi-topology-get-link-details-input
- name: tapi.topology.GetNodeDetailsInput
  property_count: 1
  slug: mef-tapi-topology-get-node-details-input
- name: tapi.topology.GetNodeEdgePointDetailsInput
  property_count: 1
  slug: mef-tapi-topology-get-node-edge-point-details-input
- name: tapi.topology.GetNodeEdgePointDetailsOutput
  property_count: 1
  slug: mef-tapi-topology-get-node-edge-point-details-output
- name: tapi.topology.GetTopologyDetailsOutput
  property_count: 1
  slug: mef-tapi-topology-get-topology-details-output
- name: tapi.topology.GetTopologyListOutput
  property_count: 1
  slug: mef-tapi-topology-get-topology-list-output
- name: tapi.topology.Link
  property_count: 22
  slug: mef-tapi-topology-link
- name: tapi.topology.NodeRuleGroup
  property_count: 11
  slug: mef-tapi-topology-node-rule-group
- name: tapi.topology.topology.Node
  property_count: 20
  slug: mef-tapi-topology-topology-node
- name: TestJob_Common
  property_count: 9
  slug: mef-test-job-common
- name: TestJob_Find
  property_count: 7
  slug: mef-test-job-find
- name: TestJob
  property_count: 17
  slug: mef-test-job
- name: TestProfile_Create
  property_count: 9
  slug: mef-test-profile-create
- name: TestProfile
  property_count: 14
  slug: mef-test-profile
- name: TopicSubscriptionRequest
  property_count: 2
  slug: mef-topic-subscription-request
- name: TopicSubscription
  property_count: 6
  slug: mef-topic-subscription
jsonld:
- class_count: 120
  name: Mef Context
  property_count: 169
  slug: mef-context
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP.
  name: Mplify LSO MCP servers (self-hosted, one per Seller-side API)
  slug: mplify-mcp-server
modified: '2026-07-25'
name: MEF
nav: Providers
network: true
overview: 'MEF publishes 94 API contracts, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including LSO Interlude MEF 133.1 streaming template, Alarm API, Appointment API, and 51 more. Tagged areas include Telecommunications, United States, Standards, LSO, and Network APIs.


  The MEF catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MEF''s developer surface includes documentation, SDKs, tooling, getting-started guide, support, authentication, changelog, and 60 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: MEF API Rules
  rule_count: 56
  severity_counts:
    error: 33
    hint: 0
    info: 6
    warn: 17
  slug: mef-rules
scopes:
- name: MEF Scopes
  scope_count: 218
  slug: mef-scopes
  summary_line: 218 scopes · clientCredentials
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.4
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.6
  coverage:
    artifact_dirs: 45
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 85.5
    discoverability: 70.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 53
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mef/mef-2026-08-07T172427.png
security:
- kind: authentication
  name: MEF Authentication
  slug: mef-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: MEF Domain Security
  slug: mef-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 6
skills:
- name: lso-legato-service-order-and-inventory
  slug: mef-legato-service-order-and-inventory
  url: https://artifacts.apis.io/mef/skills/mef-legato-service-order-and-inventory.md
- name: lso-performance-and-fault-management-jobs
  slug: mef-performance-and-fault-jobs
  url: https://artifacts.apis.io/mef/skills/mef-performance-and-fault-jobs.md
- name: run-an-lso-api-as-an-mcp-server
  slug: mef-run-lso-mcp-server
  url: https://artifacts.apis.io/mef/skills/mef-run-lso-mcp-server.md
- name: lso-sonata-quote-to-order
  slug: mef-sonata-quote-to-order
  url: https://artifacts.apis.io/mef/skills/mef-sonata-quote-to-order.md
- name: subscribe-to-lso-events
  slug: mef-subscribe-to-lso-events
  url: https://artifacts.apis.io/mef/skills/mef-subscribe-to-lso-events.md
- name: lso-trouble-ticket-lifecycle
  slug: mef-trouble-ticket-lifecycle
  url: https://artifacts.apis.io/mef/skills/mef-trouble-ticket-lifecycle.md
slug: mef
tags:
- Telecommunications
- United States
- Standards
- LSO
- Network APIs
- CAMARA
- Open Gateway
- BSS
- OSS
- Carrier Ethernet
- SD-WAN
- SASE
- NaaS
- Service Orchestration
- Interconnection
- Certification
- MEF
website: https://www.mplify.net/
---
