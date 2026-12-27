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
    pagination_ratio: false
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
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 627
  human_in_the_loop: 4
  name: Oystehr Agentic Access
  operation_count: 1377
  slug: oystehr-agentic-access
  summary_line: 1377 operations · 627 acting · 4 human-in-the-loop
api_count: 8
apis:
- baseURL: https://extensions.fhir.oystehr.com
  baseurl_source: declared
  description: 'Oystehr API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-10-27); not the provider''s own document.'
  name: Oystehr API
  slug: oystehr-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A financial tool for tracking value accrued for a particular purpose. In the healthcare field, used to track charges for a patient, cost centers, etc.
  name: Oystehr Account API
  phrasing_intents:
  - id: getAccount
    intent: Search accounts
    question: How do I find a patient's account by patient or identifier?
  - id: postAccount
    intent: Create a FHIR Account
    question: How do I create a financial account to track patient charges in FHIR?
  - id: postAccountSearch
    intent: Search accounts with a POST body
    question: Can I search accounts with a POST body instead of query parameters?
  - id: getAccountByIdentifier
    intent: Get an account by identifier
    question: How do I look up a single account by its identifier?
  - id: putAccountByIdentifier
    intent: Replace an account
    question: How do I fully replace an account's record?
  - id: patchAccountByIdentifier
    intent: Patch an account
    question: How do I change just one field on an account?
  - id: deleteAccountByIdentifier
    intent: Delete an account
    question: How do I delete an account?
  - id: getAccountByIdentifierHistory
    intent: Get an account's history
    question: How do I see the change history of an account?
  phrasing_ops: 9
  slug: oystehr-account-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: This resource allows for the definition of some activity to be performed, independent of a particular patient, practitioner, or other performance context.
  name: Oystehr Activity Definition API
  phrasing_intents:
  - id: getActivityDefinition
    intent: Search activity definitions
    question: How do I find activity definitions for a particular topic or jurisdiction?
  - id: postActivityDefinition
    intent: Create an activity definition
    question: How do I define a new activity to be performed, like a lab test or procedure?
  - id: postActivityDefinitionSearch
    intent: Search activity definitions with a POST body
    question: Can I send a complex search body to find activity definitions by title or description?
  - id: getActivityDefinitionByIdentifier
    intent: Get an activity definition
    question: How do I look up one activity definition by its identifier?
  - id: putActivityDefinitionByIdentifier
    intent: Replace an activity definition
    question: How do I fully replace an existing activity definition?
  - id: patchActivityDefinitionByIdentifier
    intent: Patch an ActivityDefinition resource
    question: How do I change an activity definition's status or description using its identifier?
  - id: deleteActivityDefinitionByIdentifier
    intent: Delete an activity definition
    question: How do I delete an activity definition I no longer need?
  - id: getActivityDefinitionByIdentifierHistory
    intent: List an activity definition's history
    question: How do I see the change history of an activity definition?
  phrasing_ops: 9
  slug: oystehr-activitydefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A medicinal product in the final form which is suitable for administering to a patient (after any mixing of multiple components, dissolution etc. has been performed).
  name: Oystehr Administrable Product Definition API
  phrasing_intents:
  - id: getAdministrableProductDefinition
    intent: Search administrable product definitions
    question: Which administrable product definitions match a given ingredient or dose form?
  - id: postAdministrableProductDefinition
    intent: Create an administrable product definition
    question: How do I register a new administrable product definition?
  - id: postAdministrableProductDefinitionSearch
    intent: Search administrable product definitions with a POST body
    question: Can I POST a search body to find administrable product definitions?
  - id: getAdministrableProductDefinitionByIdentifier
    intent: Get an administrable product definition
    question: How do I read one administrable product definition by identifier?
  - id: putAdministrableProductDefinitionByIdentifier
    intent: Replace an administrable product definition
    question: How do I overwrite an administrable product definition?
  - id: patchAdministrableProductDefinitionByIdentifier
    intent: Patch an administrable product definition
    question: How do I partially update an administrable product definition?
  - id: deleteAdministrableProductDefinitionByIdentifier
    intent: Delete an administrable product definition
    question: How do I delete an administrable product definition?
  - id: getAdministrableProductDefinitionByIdentifierHistory
    intent: List an administrable product definition's history
    question: How do I see the change history of an administrable product definition?
  phrasing_ops: 9
  slug: oystehr-administrableproductdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Actual or potential/avoided event causing unintended physical injury resulting from or contributed to by medical care, a research study or other healthcare setting factors that requires additional mon
  name: Oystehr Adverse Event API
  phrasing_intents:
  - id: getAdverseEvent
    intent: Search adverse events
    question: Which adverse events happened at a given location?
  - id: postAdverseEvent
    intent: Record a new adverse event
    question: How do I report an unexpected drug reaction as a new adverse event in Oystehr?
  - id: postAdverseEventSearch
    intent: Search adverse events
    question: Which patients have an adverse event recorded in the system?
  - id: getAdverseEventByIdentifier
    intent: Get an adverse event
    question: How do I look up one adverse event by its identifier?
  - id: putAdverseEventByIdentifier
    intent: Replace an adverse event
    question: How do I overwrite an adverse event record entirely?
  - id: patchAdverseEventByIdentifier
    intent: Patch an adverse event by identifier
    question: Can I correct a few fields on an adverse event I already submitted?
  - id: deleteAdverseEventByIdentifier
    intent: Delete an adverse event
    question: How do I delete an adverse event record?
  - id: getAdverseEventByIdentifierHistory
    intent: List an adverse event's history
    question: What has changed on an adverse event over time?
  phrasing_ops: 9
  slug: oystehr-adverseevent-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Risk of harmful or undesirable, physiological response which is unique to an individual and associated with exposure to a substance.
  name: Oystehr Allergy Intolerance API
  phrasing_intents:
  - id: getAllergyIntolerance
    intent: Search allergy and intolerance records
    question: Which patients have a food allergy recorded in their allergy intolerance list?
  - id: postAllergyIntolerance
    intent: Record a new allergy intolerance
    question: How do I record a new allergy or intolerance for a patient?
  - id: postAllergyIntoleranceSearch
    intent: Search allergy intolerances with a POST body
    question: Can I search allergy intolerances with a JSON body instead of query parameters?
  - id: getAllergyIntoleranceByIdentifier
    intent: Get an allergy intolerance by identifier
    question: How do I look up one allergy intolerance by its identifier?
  - id: putAllergyIntoleranceByIdentifier
    intent: Replace an allergy intolerance
    question: How do I overwrite an existing allergy intolerance record?
  - id: patchAllergyIntoleranceByIdentifier
    intent: Patch an allergy intolerance
    question: Can I change just the severity of an existing allergy intolerance?
  - id: deleteAllergyIntoleranceByIdentifier
    intent: Delete an allergy intolerance
    question: How do I remove an allergy intolerance from a patient?
  - id: getAllergyIntoleranceByIdentifierHistory
    intent: List history of an allergy intolerance
    question: How do I see the change history of an allergy intolerance?
  phrasing_ops: 9
  slug: oystehr-allergy-intolerance-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Applications API from Oystehr, for applications.
  name: Oystehr Applications API
  phrasing_intents:
  - id: getApplication
    intent: List applications
    question: Which applications have I set up for authentication in front of my apps?
  - id: postApplication
    intent: Create an application
    question: How do I create an application to front my web and mobile apps with authentication?
  - id: deleteApplicationById
    intent: Delete an application
    question: How do I delete an application I no longer use?
  - id: getApplicationById
    intent: Get an application
    question: What are the callback URLs and redirect settings of one application?
  - id: patchApplicationById
    intent: Update an application
    question: How do I change the redirect URI of an existing application?
  - id: postApplicationByIdRevokeAccessToken
    intent: Revoke a user's access token for an app
    question: How do I revoke a single user's access token for an application?
  - id: postApplicationByIdRevokeRefreshToken
    intent: Revoke a user's refresh token for an app
    question: How do I revoke a user's refresh token for an application?
  - id: postApplicationByIdRotateSecret
    intent: Rotate an application's client secret
    question: How do I rotate the client secret of an application?
  phrasing_ops: 8
  slug: oystehr-applications-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A booking of a healthcare event among patient(s), practitioner(s), related person(s) and/or device(s) for a specific date/time. This may result in one or more Encounter(s).
  name: Oystehr Appointment API
  phrasing_intents:
  - id: getAppointment
    intent: Search appointments
    question: Which appointments are booked for a given date?
  - id: postAppointment
    intent: Book an appointment
    question: How do I book a doctor appointment as a patient?
  - id: postAppointmentSearch
    intent: Search appointments with a POST body
    question: Can I send a FHIR search body to find appointments?
  - id: getAppointmentByIdentifier
    intent: Get an appointment by identifier
    question: Can I look up one appointment by its identifier?
  - id: putAppointmentByIdentifier
    intent: Replace an appointment
    question: How do I fully replace an appointment record?
  - id: patchAppointmentByIdentifier
    intent: Update an existing appointment
    question: Can I reschedule or change an appointment I already booked?
  - id: deleteAppointmentByIdentifier
    intent: Delete an appointment
    question: How do I cancel and delete an appointment?
  - id: getAppointmentByIdentifierHistory
    intent: Get an appointment's version history
    question: Which versions has an appointment changed through?
  phrasing_ops: 9
  slug: oystehr-appointment-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A reply to an appointment request for a patient and/or practitioner(s), such as a confirmation or rejection.
  name: Oystehr Appointment Response API
  phrasing_intents:
  - id: getAppointmentResponse
    intent: Search appointment responses
    question: Which practitioners have accepted an appointment request?
  - id: postAppointmentResponse
    intent: Create an appointment response
    question: How do I record a patient's acceptance of an appointment request?
  - id: postAppointmentResponseSearch
    intent: Search appointment responses with a POST body
    question: Can I search appointment responses with a JSON body instead of query parameters?
  - id: getAppointmentResponseByIdentifier
    intent: Get an appointment response by identifier
    question: How do I fetch one appointment response when I know its identifier?
  - id: putAppointmentResponseByIdentifier
    intent: Replace an appointment response
    question: How do I fully replace an existing appointment response?
  - id: patchAppointmentResponseByIdentifier
    intent: Patch an appointment response
    question: Can I change just the status of an appointment response?
  - id: deleteAppointmentResponseByIdentifier
    intent: Delete an appointment response
    question: How do I delete an appointment response?
  - id: getAppointmentResponseByIdentifierHistory
    intent: List an appointment response's history
    question: How do I see the change history of an appointment response?
  phrasing_ops: 9
  slug: oystehr-appointmentresponse-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A record of an event made for purposes of maintaining a security log. Typical uses include detection of intrusion attempts and monitoring for inappropriate usage.
  name: Oystehr Audit Event API
  phrasing_intents:
  - id: getAuditEvent
    intent: Search audit events
    question: Who accessed a patient's records and when?
  - id: postAuditEvent
    intent: Create an audit event
    question: How do I log a security event like a login attempt?
  - id: postAuditEventSearch
    intent: Search audit events with a POST body
    question: Can I search audit events with a POST body instead of query parameters?
  - id: getAuditEventByIdentifier
    intent: Get an audit event
    question: How do I read one audit event by its identifier?
  - id: putAuditEventByIdentifier
    intent: Replace an audit event
    question: How do I overwrite an audit event entirely?
  - id: patchAuditEventByIdentifier
    intent: Patch an audit event
    question: Can I change just the status of an audit event?
  - id: deleteAuditEventByIdentifier
    intent: Delete an audit event
    question: How do I delete an audit event?
  - id: getAuditEventByIdentifierHistory
    intent: Get an audit event's history
    question: How do I see the change history of an audit event?
  phrasing_ops: 9
  slug: oystehr-auditevent-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Basic is used for handling concepts not yet defined in FHIR, narrative-only resources that don't map to an existing resource, and custom resources not appropriate for inclusion in the FHIR specificati
  name: Oystehr Basic API
  phrasing_intents:
  - id: getBasic
    intent: Search Basic resources
    question: What custom Basic resources have been created by a given author?
  - id: postBasic
    intent: Create a Basic resource
    question: What is a Basic resource for in FHIR?
  - id: postBasicSearch
    intent: Search Basic resources by POST
    question: Can I search Basic resources with a POST body?
  - id: getBasicByIdentifier
    intent: Get a Basic resource
    question: How do I read one Basic resource by its identifier?
  - id: putBasicByIdentifier
    intent: Replace a Basic resource
    question: How do I overwrite a Basic resource?
  - id: patchBasicByIdentifier
    intent: Patch a Basic resource
    question: Can I change just one field of a Basic resource?
  - id: deleteBasicByIdentifier
    intent: Delete a Basic resource
    question: How do I delete a Basic resource?
  - id: getBasicByIdentifierHistory
    intent: List versions of a Basic resource
    question: How do I see the version history of a Basic resource?
  phrasing_ops: 9
  slug: oystehr-basic-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A resource that represents the data of a single raw artifact as digital content accessible in its native format. A Binary resource can contain any content, whether text, image, pdf, zip archive, etc.
  name: Oystehr Binary API
  phrasing_intents:
  - id: getBinary
    intent: List binary resources
    question: Which binary resources are stored in the FHIR server?
  - id: postBinary
    intent: Create a binary resource
    question: How do I upload a file as a binary resource?
  - id: postBinarySearch
    intent: Search binary resources
    question: Can I search binary resources with a POST search body?
  - id: getBinaryByIdentifier
    intent: Get a binary resource
    question: How do I fetch a binary resource by its identifier?
  - id: putBinaryByIdentifier
    intent: Replace a binary resource
    question: Can I overwrite a binary resource entirely?
  - id: patchBinaryByIdentifier
    intent: Patch a binary resource
    question: Can I partially update a binary resource?
  - id: deleteBinaryByIdentifier
    intent: Delete a binary resource
    question: How do I delete a stored binary resource?
  - id: getBinaryByIdentifierHistory
    intent: List a binary's version history
    question: What versions exist for a stored binary?
  phrasing_ops: 9
  slug: oystehr-binary-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A material substance originating from a biological entity intended to be transplanted or infused into another (possibly the same) biological entity.
  name: Oystehr Biologically Derived Product API
  phrasing_intents:
  - id: getBiologicallyDerivedProduct
    intent: Search biologically derived products
    question: How do I look up biologically derived products by donor or product type?
  - id: postBiologicallyDerivedProduct
    intent: Create a biologically derived product
    question: How do I register a new biologically derived product in Oystehr?
  - id: postBiologicallyDerivedProductSearch
    intent: Search biologically derived products with a POST body
    question: Can I send a complex search for biologically derived products in a POST body?
  - id: getBiologicallyDerivedProductByIdentifier
    intent: Get a biologically derived product
    question: How do I read one biologically derived product by its identifier?
  - id: putBiologicallyDerivedProductByIdentifier
    intent: Replace a biologically derived product
    question: How do I overwrite a biologically derived product record?
  - id: patchBiologicallyDerivedProductByIdentifier
    intent: Patch a biologically derived product
    question: How do I change just the status of a biologically derived product?
  - id: deleteBiologicallyDerivedProductByIdentifier
    intent: Delete a biologically derived product
    question: How do I delete a biologically derived product?
  - id: getBiologicallyDerivedProductByIdentifierHistory
    intent: List a biologically derived product's history
    question: How do I see the change history of a biologically derived product?
  phrasing_ops: 9
  slug: oystehr-biologicallyderivedproduct-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Record details about an anatomical structure. This resource may be used when a coded concept does not provide the necessary detail needed for the use case.
  name: Oystehr Body Structure API
  phrasing_intents:
  - id: getBodyStructure
    intent: Search body structures
    question: How do I find body structures for a patient?
  - id: postBodyStructure
    intent: Create a new BodyStructure record
    question: How do I record an anatomical structure in a patient's chart?
  - id: postBodyStructureSearch
    intent: Search body structures by patient or site
    question: How do I find every body structure recorded for a patient?
  - id: getBodyStructureByIdentifier
    intent: Get a body structure
    question: How do I look up one body structure by identifier?
  - id: putBodyStructureByIdentifier
    intent: Replace a body structure
    question: How do I overwrite a body structure record?
  - id: patchBodyStructureByIdentifier
    intent: Patch a body structure
    question: How do I partially update a body structure?
  - id: deleteBodyStructureByIdentifier
    intent: Delete a body structure
    question: How do I delete a body structure?
  - id: getBodyStructureByIdentifierHistory
    intent: List a body structure's version history
    question: How do I see the version history of a body structure?
  phrasing_ops: 9
  slug: oystehr-bodystructure-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A container for a collection of resources.
  name: Oystehr Bundle API
  phrasing_intents:
  - id: getBundle
    intent: Search FHIR bundles
    question: How do I find bundles by composition or message?
  - id: postBundle
    intent: Create a FHIR bundle
    question: How do I create a bundle to group related resources?
  - id: postBundleSearch
    intent: Search bundles by POST
    question: Can I POST a search against bundles?
  - id: getBundleByIdentifier
    intent: Get a bundle by identifier
    question: How do I fetch one bundle by its identifier?
  - id: putBundleByIdentifier
    intent: Replace a bundle
    question: How do I overwrite a bundle's contents?
  - id: patchBundleByIdentifier
    intent: Patch a bundle
    question: How do I change a bundle's status without replacing it?
  - id: deleteBundleByIdentifier
    intent: Delete a bundle
    question: How do I delete a bundle?
  - id: getBundleByIdentifierHistory
    intent: List a bundle's history
    question: How do I see the change history of a bundle?
  phrasing_ops: 9
  slug: oystehr-bundle-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A Capability Statement documents a set of capabilities (behaviors) of a FHIR Server for a particular version of FHIR that may be used as a statement of actual server functionality or a statement of re
  name: Oystehr Capability Statement API
  phrasing_intents:
  - id: getCapabilityStatement
    intent: Search capability statements
    question: Which FHIR servers support a particular FHIR version?
  - id: postCapabilityStatement
    intent: Create a capability statement
    question: How do I register a new capability statement with a FHIR server?
  - id: postCapabilityStatementSearch
    intent: Search capability statements with a POST body
    question: Can I search capability statements using a full FHIR search body?
  - id: getCapabilityStatementByIdentifier
    intent: Get a capability statement
    question: How do I read one capability statement by its identifier?
  - id: putCapabilityStatementByIdentifier
    intent: Replace a capability statement
    question: How do I overwrite a capability statement entirely?
  - id: patchCapabilityStatementByIdentifier
    intent: Patch a capability statement
    question: Can I change just one field of a capability statement?
  - id: deleteCapabilityStatementByIdentifier
    intent: Delete a capability statement
    question: How do I delete a capability statement?
  - id: getCapabilityStatementByIdentifierHistory
    intent: List a capability statement's history
    question: What changes have been made to a capability statement over time?
  phrasing_ops: 9
  slug: oystehr-capability-statement-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: 'Describes the intention of how one or more practitioners intend to deliver care for a particular patient, group or community for a period of time, possibly limited to care for a specific condition or '
  name: Oystehr Care plan API
  phrasing_intents:
  - id: getCarePlan
    intent: Search care plans
    question: How do I find care plans for a patient?
  - id: postCarePlan
    intent: Create a care plan for a patient
    question: How do I create a care plan describing a patient's treatment intention?
  - id: postCarePlanSearch
    intent: Search care plans with a POST body
    question: Can I send a search body to find care plans?
  - id: getCarePlanByIdentifier
    intent: Get a care plan by identifier
    question: How do I read one care plan by its identifier?
  - id: putCarePlanByIdentifier
    intent: Replace a care plan by identifier
    question: How do I overwrite a care plan with a new one?
  - id: patchCarePlanByIdentifier
    intent: Patch a care plan by identifier
    question: How do I change details of a care plan using its identifier?
  - id: deleteCarePlanByIdentifier
    intent: Delete a care plan by identifier
    question: How do I delete a care plan?
  - id: getCarePlanByIdentifierHistory
    intent: Get a care plan's version history
    question: How do I see all versions of a care plan?
  phrasing_ops: 9
  slug: oystehr-care-plan-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The Care Team includes all the people and organizations who plan to participate in the coordination and delivery of care for a patient.
  name: Oystehr Care Team API
  phrasing_intents:
  - id: getCareTeam
    intent: Search care teams
    question: Which care teams are active for a patient?
  - id: postCareTeam
    intent: Create a care team
    question: How do I register the care team for a patient?
  - id: postCareTeamSearch
    intent: Search care teams with a POST body
    question: Can I search care teams with a POST body?
  - id: getCareTeamByIdentifier
    intent: Look up a care team by identifier
    question: What is on a care team for a patient?
  - id: putCareTeamByIdentifier
    intent: Replace a care team by identifier
    question: How do I fully replace a care team?
  - id: patchCareTeamByIdentifier
    intent: Patch a care team by identifier
    question: Can I update a care team's status or participants?
  - id: deleteCareTeamByIdentifier
    intent: Delete a care team by identifier
    question: How do I delete a care team?
  - id: getCareTeamByIdentifierHistory
    intent: Get a care team's version history
    question: How do I see all versions of a care team?
  phrasing_ops: 9
  slug: oystehr-careteam-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Catalog entries are wrappers that contextualize items included in a catalog.
  name: Oystehr Catalog Entry API
  phrasing_intents:
  - id: getCatalogEntry
    intent: Search catalog entries
    question: How do I find catalog entries that wrap items in a catalog?
  - id: postCatalogEntry
    intent: Create a catalog entry
    question: How do I add a new item to a catalog as a catalog entry?
  - id: postCatalogEntrySearch
    intent: Search catalog entries with a POST body
    question: Can I send a search body to find catalog entries instead of query parameters?
  - id: getCatalogEntryByIdentifier
    intent: Get a catalog entry by identifier
    question: How do I look up one catalog entry by its identifier?
  - id: putCatalogEntryByIdentifier
    intent: Replace a catalog entry
    question: How do I fully replace an existing catalog entry?
  - id: patchCatalogEntryByIdentifier
    intent: Patch a catalog entry
    question: How do I change just one field on a catalog entry?
  - id: deleteCatalogEntryByIdentifier
    intent: Delete a catalog entry
    question: How do I remove a catalog entry?
  - id: getCatalogEntryByIdentifierHistory
    intent: List a catalog entry's history
    question: What has changed on a catalog entry over time?
  phrasing_ops: 9
  slug: oystehr-catalogentry-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The resource ChargeItem describes the provision of healthcare provider products for a certain patient, therefore referring not only to the product, but containing in addition details of the provision,
  name: Oystehr Charge Item API
  phrasing_intents:
  - id: getChargeItem
    intent: Search charge items
    question: How do I find the charge items for a patient?
  - id: postChargeItem
    intent: Record a healthcare charge item
    question: How do I bill a patient for a product or service provided?
  - id: postChargeItemSearch
    intent: Search charge items with a POST body
    question: Can I send a search body to find charge items?
  - id: getChargeItemByIdentifier
    intent: Get a charge item by identifier
    question: How do I look up one charge item by its identifier?
  - id: putChargeItemByIdentifier
    intent: Replace a charge item by identifier
    question: How do I overwrite a charge item completely?
  - id: patchChargeItemByIdentifier
    intent: Patch a charge item by identifier
    question: How do I change just the price on a charge item?
  - id: deleteChargeItemByIdentifier
    intent: Delete a charge item by identifier
    question: How do I delete a charge item?
  - id: getChargeItemByIdentifierHistory
    intent: Get a charge item's version history
    question: How do I see the change history of a charge item?
  phrasing_ops: 9
  slug: oystehr-chargeitem-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The ChargeItemDefinition resource provides the properties that apply to the (billing) codes necessary to calculate costs and prices. The properties may differ largely depending on type and realm, ther
  name: Oystehr Charge Item Definition API
  phrasing_intents:
  - id: getChargeItemDefinition
    intent: Search charge item definitions
    question: How do I find the billing code definitions used to price services?
  - id: postChargeItemDefinition
    intent: Create a charge item definition
    question: How do I define a charge item for billing in FHIR?
  - id: postChargeItemDefinitionSearch
    intent: Search charge item definitions with a body
    question: Can I send a search body to find charge item definitions?
  - id: getChargeItemDefinitionByIdentifier
    intent: Get a charge item definition
    question: How do I read one charge item definition by its identifier?
  - id: putChargeItemDefinitionByIdentifier
    intent: Replace a charge item definition
    question: How do I overwrite a charge item definition entirely?
  - id: patchChargeItemDefinitionByIdentifier
    intent: Patch a charge item definition
    question: How do I change just one field on a charge item definition?
  - id: deleteChargeItemDefinitionByIdentifier
    intent: Delete a charge item definition
    question: How do I delete a charge item definition?
  - id: getChargeItemDefinitionByIdentifierHistory
    intent: List a charge item definition's history
    question: How do I see the change history of a charge item definition?
  phrasing_ops: 9
  slug: oystehr-chargeitemdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The Citation Resource enables reference to any knowledge artifact for purposes of identification and attribution. The Citation Resource supports existing reference structures and developing publicatio
  name: Oystehr Citation API
  phrasing_intents:
  - id: getCitation
    intent: Search citations
    question: How do I find citations by title or publisher?
  - id: postCitation
    intent: Create a citation to a FHIR knowledge artifact
    question: How do I cite a FHIR resource on the FHIR specification website?
  - id: postCitationSearch
    intent: Search citations with a POST body
    question: Can I send a search body to find citations?
  - id: getCitationByIdentifier
    intent: Get a citation by identifier
    question: How do I look up one citation by its identifier?
  - id: putCitationByIdentifier
    intent: Replace a citation
    question: How do I overwrite a citation's full record?
  - id: patchCitationByIdentifier
    intent: Patch a citation
    question: Can I change just one field of a citation?
  - id: deleteCitationByIdentifier
    intent: Delete a citation
    question: How do I delete a citation?
  - id: getCitationByIdentifierHistory
    intent: List a citation's version history
    question: How do I see all versions of a citation?
  phrasing_ops: 9
  slug: oystehr-citation-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A provider issued list of professional services and products which have been provided, or are to be provided, to a patient which is sent to an insurer for reimbursement.
  name: Oystehr Claim API
  phrasing_intents:
  - id: getClaim
    intent: Search claims
    question: How do I find a patient's insurance claim by patient or provider?
  - id: postClaim
    intent: Submit a claim for insurance reimbursement
    question: How do I send a claim to an insurer for a patient?
  - id: postClaimSearch
    intent: Search claims with a POST body
    question: Can I send a claim search as a POST body instead of query parameters?
  - id: getClaimByIdentifier
    intent: Get a claim by identifier
    question: How do I look up one claim by its identifier?
  - id: putClaimByIdentifier
    intent: Replace a claim
    question: How do I overwrite a claim's details completely?
  - id: patchClaimByIdentifier
    intent: Update a claim by identifier
    question: Can I change a claim status by its identifier?
  - id: deleteClaimByIdentifier
    intent: Delete a claim
    question: How do I delete a claim I submitted by mistake?
  - id: getClaimByIdentifierHistory
    intent: List a claim's history
    question: How do I see the change history of a claim?
  phrasing_ops: 9
  slug: oystehr-claim-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: This resource provides the adjudication details from the processing of a Claim resource.
  name: Oystehr Claim Response API
  phrasing_intents:
  - id: getClaimResponse
    intent: Search claim adjudication responses
    question: How do I find claim responses that were paid?
  - id: postClaimResponse
    intent: Create a claim adjudication response
    question: How do I submit a claim response to Oystehr?
  - id: postClaimResponseSearch
    intent: Search claim responses with a POST body
    question: Can I send a claim response search body to find adjudicated claims?
  - id: getClaimResponseByIdentifier
    intent: Get a claim response by identifier
    question: How do I read one claim adjudication response?
  - id: putClaimResponseByIdentifier
    intent: Replace a claim response
    question: How do I replace a claim adjudication response?
  - id: patchClaimResponseByIdentifier
    intent: Patch a claim response
    question: How do I change a claim response's status?
  - id: deleteClaimResponseByIdentifier
    intent: Delete a claim response
    question: How do I delete a claim adjudication response?
  - id: getClaimResponseByIdentifierHistory
    intent: List a claim response's history
    question: How do I see the change history of a claim response?
  phrasing_ops: 9
  slug: oystehr-claimresponse-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A record of a clinical assessment performed to determine what problem(s) may affect the patient and before planning the treatments or management strategies that are best to manage a patient's conditio
  name: Oystehr Clinical Impression API
  phrasing_intents:
  - id: getClinicalImpression
    intent: Search clinical impressions
    question: How do I find clinical impressions made on a patient?
  - id: postClinicalImpression
    intent: Record a clinical impression
    question: How do I record a clinical impression for a patient?
  - id: postClinicalImpressionSearch
    intent: Search clinical impressions with a POST body
    question: Can I search clinical impressions with a POST body?
  - id: getClinicalImpressionByIdentifier
    intent: Get a clinical impression by identifier
    question: How do I retrieve one clinical impression by its identifier?
  - id: putClinicalImpressionByIdentifier
    intent: Replace a clinical impression
    question: How do I overwrite a clinical impression?
  - id: patchClinicalImpressionByIdentifier
    intent: Update a clinical impression
    question: How do I correct an existing clinical impression?
  - id: deleteClinicalImpressionByIdentifier
    intent: Delete a clinical impression
    question: How do I delete a clinical impression?
  - id: getClinicalImpressionByIdentifierHistory
    intent: Get the history of a clinical impression
    question: How do I see the history of a clinical impression?
  phrasing_ops: 9
  slug: oystehr-clinicalimpression-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A single issue - either an indication, contraindication, interaction or an undesirable effect for a medicinal product, medication, device or procedure.
  name: Oystehr Clinical Use Definition API
  phrasing_intents:
  - id: getClinicalUseDefinition
    intent: Search clinical use definitions
    question: What contraindications are recorded for a medicine?
  - id: postClinicalUseDefinition
    intent: Create a clinical use definition
    question: How do I record a new indication or contraindication for a drug?
  - id: postClinicalUseDefinitionSearch
    intent: Search clinical use definitions with a POST body
    question: Can I search clinical use definitions with a complex body filter?
  - id: getClinicalUseDefinitionByIdentifier
    intent: Get a clinical use definition by identifier
    question: How do I look up one clinical use definition by its identifier?
  - id: putClinicalUseDefinitionByIdentifier
    intent: Replace a clinical use definition
    question: How do I overwrite a clinical use definition completely?
  - id: patchClinicalUseDefinitionByIdentifier
    intent: Patch a clinical use definition
    question: Can I change just one field of a clinical use definition?
  - id: deleteClinicalUseDefinitionByIdentifier
    intent: Delete a clinical use definition
    question: How do I delete a clinical use definition?
  - id: getClinicalUseDefinitionByIdentifierHistory
    intent: List the history of a clinical use definition
    question: What changes have been made to a clinical use definition over time?
  phrasing_ops: 9
  slug: oystehr-clinicalusedefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The CodeSystem resource is used to declare the existence of and describe a code system or code system supplement and its key properties, and optionally define a part or all of its content.
  name: Oystehr Code System API
  phrasing_intents:
  - id: getCodeSystem
    intent: Search code systems
    question: How do I find a code system by its URL?
  - id: postCodeSystem
    intent: Create a code system
    question: How do I register a new code system with its codes?
  - id: postCodeSystemSearch
    intent: Search code systems with a body
    question: Can I search code systems with a POST body?
  - id: getCodeSystemByIdentifier
    intent: Get a code system by identifier
    question: How do I read one code system by its identifier?
  - id: putCodeSystemByIdentifier
    intent: Replace a code system
    question: How do I replace a code system's full definition?
  - id: patchCodeSystemByIdentifier
    intent: Patch a code system
    question: How do I change just the status of a code system?
  - id: deleteCodeSystemByIdentifier
    intent: Delete a code system
    question: How do I delete a code system?
  - id: getCodeSystemByIdentifierHistory
    intent: List a code system's history
    question: How do I see the change history of a code system?
  phrasing_ops: 9
  slug: oystehr-codesystem-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: An occurrence of information being transmitted; e.g. an alert that was sent to a responsible provider, a public health agency that was notified about a reportable condition.
  name: Oystehr Communication API
  phrasing_intents:
  - id: getCommunication
    intent: Search communications
    question: How do I find a communication sent to a specific patient?
  - id: postCommunication
    intent: Create a new FHIR Communication record
    question: How do I record that an alert was sent to a responsible provider?
  - id: postCommunicationSearch
    intent: Search communications with a POST body
    question: Can I search communications using a POST body with a filter?
  - id: getCommunicationByIdentifier
    intent: Get a communication by identifier
    question: How do I read one communication by its identifier?
  - id: putCommunicationByIdentifier
    intent: Replace a communication
    question: How do I overwrite a communication resource entirely?
  - id: patchCommunicationByIdentifier
    intent: Update a communication by identifier
    question: How do I mark an existing communication as resolved?
  - id: deleteCommunicationByIdentifier
    intent: Delete a communication
    question: How do I delete a communication?
  - id: getCommunicationByIdentifierHistory
    intent: List a communication's version history
    question: How do I see the version history of a communication?
  phrasing_ops: 9
  slug: oystehr-communication-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A request to convey information; e.g. the CDS system proposes that an alert be sent to a responsible provider, the CDS system proposes that the public health agency be notified about a reportable cond
  name: Oystehr Communication Request API
  phrasing_intents:
  - id: getCommunicationRequest
    intent: Search communication requests
    question: Which communication requests have been sent to a particular patient?
  - id: postCommunicationRequest
    intent: Submit a request to convey information
    question: How do I ask a CDS system to send an alert to a provider by email?
  - id: postCommunicationRequestSearch
    intent: Search communication requests with a POST body
    question: Can I search communication requests using a search body instead of query parameters?
  - id: getCommunicationRequestByIdentifier
    intent: Get a communication request by identifier
    question: How do I look up one communication request by its identifier?
  - id: putCommunicationRequestByIdentifier
    intent: Replace a communication request by identifier
    question: How do I overwrite a communication request entirely with a new version?
  - id: patchCommunicationRequestByIdentifier
    intent: Update a CommunicationRequest by ID
    question: Can I update an existing CommunicationRequest by its identifier?
  - id: deleteCommunicationRequestByIdentifier
    intent: Delete a communication request by identifier
    question: How do I delete a communication request?
  - id: getCommunicationRequestByIdentifierHistory
    intent: List history of a communication request
    question: How do I see the version history of a communication request?
  phrasing_ops: 9
  slug: oystehr-communicationrequest-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A compartment definition that defines how resources are accessed on a server.
  name: Oystehr Compartment Definition API
  phrasing_intents:
  - id: getCompartmentDefinition
    intent: List compartment definitions
    question: Which compartment definitions are published for a given resource?
  - id: postCompartmentDefinition
    intent: Define how resources are compartmentalized
    question: What does a compartment definition do for resource access?
  - id: postCompartmentDefinitionSearch
    intent: Search compartment definitions with a body
    question: Can I search compartment definitions with a POST body?
  - id: getCompartmentDefinitionByIdentifier
    intent: Get a compartment definition
    question: How do I read one compartment definition by its identifier?
  - id: putCompartmentDefinitionByIdentifier
    intent: Replace a compartment definition
    question: How do I overwrite a compartment definition entirely?
  - id: patchCompartmentDefinitionByIdentifier
    intent: Patch a compartment definition
    question: Can I change just one field of a compartment definition?
  - id: deleteCompartmentDefinitionByIdentifier
    intent: Delete a compartment definition
    question: How do I delete a compartment definition?
  - id: getCompartmentDefinitionByIdentifierHistory
    intent: List a compartment definition's history
    question: What has changed in a compartment definition over time?
  phrasing_ops: 9
  slug: oystehr-compartmentdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A set of healthcare-related information that is assembled together into a single logical package that provides a single coherent statement of meaning, establishes its own context and that has clinical
  name: Oystehr Composition API
  phrasing_intents:
  - id: getComposition
    intent: Search clinical compositions
    question: How do I find a patient's clinical summary composition?
  - id: postComposition
    intent: Create a clinical composition
    question: How do I create a new clinical composition for a patient?
  - id: postCompositionSearch
    intent: Search compositions with a POST body
    question: Can I search compositions with a search body instead of query parameters?
  - id: getCompositionByIdentifier
    intent: Get a composition by identifier
    question: How do I fetch a composition when I have its identifier?
  - id: putCompositionByIdentifier
    intent: Replace a composition by identifier
    question: How do I replace a composition's full content with a new one?
  - id: patchCompositionByIdentifier
    intent: Patch a clinical document composition
    question: How do I edit an existing clinical document, a Composition, in place?
  - id: deleteCompositionByIdentifier
    intent: Delete a composition by identifier
    question: How do I delete a composition when I have its identifier?
  - id: getCompositionByIdentifierHistory
    intent: List a composition's version history
    question: How do I see all versions of a composition?
  phrasing_ops: 9
  slug: oystehr-composition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A statement of relationships from one set of concepts to one or more other concepts - either concepts in code systems, or data element/data element concepts, or classes in class models.
  name: Oystehr Concept Map API
  phrasing_intents:
  - id: getConceptMap
    intent: Search concept maps
    question: How do I find concept maps that map one code system to another?
  - id: postConceptMap
    intent: Create a concept map
    question: How do I connect two code systems with a concept map?
  - id: postConceptMapSearch
    intent: Search concept maps with a POST body
    question: Can I search concept maps with a POST body instead of query parameters?
  - id: getConceptMapByIdentifier
    intent: Get a concept map by identifier
    question: How do I read one concept map by its identifier?
  - id: putConceptMapByIdentifier
    intent: Replace a concept map by identifier
    question: How do I overwrite a concept map entirely with a new definition?
  - id: patchConceptMapByIdentifier
    intent: Patch a concept map by identifier
    question: Can I change just the status of a concept map without resending it?
  - id: deleteConceptMapByIdentifier
    intent: Delete a concept map by identifier
    question: How do I delete a concept map I no longer need?
  - id: getConceptMapByIdentifierHistory
    intent: List a concept map's version history
    question: How do I see every version of a concept map?
  phrasing_ops: 9
  slug: oystehr-conceptmap-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A clinical condition, problem, diagnosis, or other event, situation, issue, or clinical concept that has risen to a level of concern.
  name: Oystehr Condition API
  phrasing_intents:
  - id: getCondition
    intent: Search conditions
    question: How do I find a patient's conditions by code or severity?
  - id: postCondition
    intent: Create a Condition resource
    question: How do I record a patient's diagnosis in one API call?
  - id: postConditionSearch
    intent: Search conditions with a POST body
    question: Can I send a full FHIR Condition object in a POST body to search conditions?
  - id: getConditionByIdentifier
    intent: Get a condition by identifier
    question: How do I fetch one condition record by its identifier?
  - id: putConditionByIdentifier
    intent: Replace a condition record
    question: How do I overwrite an existing condition record with a new FHIR Condition object?
  - id: patchConditionByIdentifier
    intent: Patch a condition record
    question: How do I change just the clinical status of a condition without resending it?
  - id: deleteConditionByIdentifier
    intent: Delete a condition record
    question: How do I delete a condition record by identifier?
  - id: getConditionByIdentifierHistory
    intent: List a condition's version history
    question: How do I see the version history of a condition record?
  phrasing_ops: 9
  slug: oystehr-condition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A record of a healthcare consumer’s choices, which permits or denies identified recipient(s) or recipient role(s) to perform one or more actions within a given policy context, for specific purposes an
  name: Oystehr Consent API
  phrasing_intents:
  - id: getConsent
    intent: Search patient consent records
    question: Which patients have given consent for a particular treatment purpose?
  - id: postConsent
    intent: Create a patient consent record
    question: How do I record a patient's consent for a clinical study?
  - id: postConsentSearch
    intent: Search consents with a POST body
    question: Can I send a complex consent search as a POST body?
  - id: getConsentByIdentifier
    intent: Get a consent record by identifier
    question: How do I fetch one consent record by its identifier?
  - id: putConsentByIdentifier
    intent: Replace a consent record
    question: How do I overwrite an entire consent record?
  - id: patchConsentByIdentifier
    intent: Patch a patient consent record
    question: How do I update a patient's consent record using its identifier?
  - id: deleteConsentByIdentifier
    intent: Delete a consent record
    question: How do I delete a patient's consent record?
  - id: getConsentByIdentifierHistory
    intent: List a consent record's version history
    question: What versions exist for a consent record?
  phrasing_ops: 9
  slug: oystehr-consent-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Legally enforceable, formally recorded unilateral or bilateral directive i.e., a policy or agreement.
  name: Oystehr Contract API
  phrasing_intents:
  - id: getContract
    intent: Search contracts
    question: Which contracts exist in Oystehr?
  - id: postContract
    intent: Create a contract
    question: How do I create a new contract?
  - id: postContractSearch
    intent: Search contracts with a POST body
    question: Can I search contracts with a POST body?
  - id: getContractByIdentifier
    intent: Get a contract by identifier
    question: How do I read one contract by its identifier?
  - id: putContractByIdentifier
    intent: Replace a contract by identifier
    question: How do I replace a contract's full definition?
  - id: patchContractByIdentifier
    intent: Patch a contract by identifier
    question: Can I change just one field of a contract?
  - id: deleteContractByIdentifier
    intent: Delete a contract by identifier
    question: How do I delete a contract?
  - id: getContractByIdentifierHistory
    intent: Get a contract's history
    question: How do I see the history of a contract?
  phrasing_ops: 9
  slug: oystehr-contract-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Financial instrument which may be used to reimburse or pay for health care products and services. Includes both insurance and self-payment.
  name: Oystehr Coverage API
  phrasing_intents:
  - id: getCoverage
    intent: Search health insurance coverages
    question: Which insurance coverage does a patient have?
  - id: postCoverage
    intent: Create a health coverage record
    question: How do I add a patient's insurance coverage to the FHIR server?
  - id: postCoverageSearch
    intent: Search coverages with a POST body
    question: Can I send a full coverage object in a POST body to search coverages?
  - id: getCoverageByIdentifier
    intent: Get a coverage by identifier
    question: How do I look up one insurance coverage by its identifier?
  - id: putCoverageByIdentifier
    intent: Replace a coverage by identifier
    question: How do I fully replace an existing coverage record?
  - id: patchCoverageByIdentifier
    intent: Patch one health coverage record
    question: How do I change the status of a single insurance coverage?
  - id: deleteCoverageByIdentifier
    intent: Delete a coverage by identifier
    question: How do I remove an insurance coverage?
  - id: getCoverageByIdentifierHistory
    intent: Get a coverage's change history
    question: What changes have been made to a coverage over time?
  phrasing_ops: 9
  slug: oystehr-coverage-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: 'The CoverageEligibilityRequest provides patient and insurance coverage information to an insurer for them to respond, in the form of an CoverageEligibilityResponse, with information regarding whether '
  name: Oystehr Coverage Eligibility Request API
  phrasing_intents:
  - id: getCoverageEligibilityRequest
    intent: Search coverage eligibility requests
    question: Which patients' insurance coverage eligibility requests have been submitted?
  - id: postCoverageEligibilityRequest
    intent: Create a coverage eligibility request
    question: How do I ask an insurer in Oystehr whether a patient's coverage is valid and in force?
  - id: postCoverageEligibilityRequestSearch
    intent: Search eligibility requests with a POST body
    question: Can I search eligibility requests with a JSON body instead of query parameters?
  - id: getCoverageEligibilityRequestByIdentifier
    intent: Get one eligibility request
    question: What are the details of a specific coverage eligibility request?
  - id: putCoverageEligibilityRequestByIdentifier
    intent: Replace an eligibility request
    question: How do I replace an entire eligibility request?
  - id: patchCoverageEligibilityRequestByIdentifier
    intent: Update an eligibility request by identifier
    question: Can I change fields on an eligibility request using a JSON patch?
  - id: deleteCoverageEligibilityRequestByIdentifier
    intent: Delete an eligibility request
    question: Can I delete a coverage eligibility request?
  - id: getCoverageEligibilityRequestByIdentifierHistory
    intent: List an eligibility request's history
    question: What changes have been made to an eligibility request over time?
  phrasing_ops: 9
  slug: oystehr-coverageeligibilityrequest-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: This resource provides eligibility and plan details from the processing of an CoverageEligibilityRequest resource.
  name: Oystehr Coverage Eligibility Response API
  phrasing_intents:
  - id: getCoverageEligibilityResponse
    intent: Search coverage eligibility responses
    question: Which patient's insurance coverage was approved in a coverage eligibility request?
  - id: postCoverageEligibilityResponse
    intent: Submit a coverage eligibility response
    question: How do I send eligibility response data back for a patient's insurance?
  - id: postCoverageEligibilityResponseSearch
    intent: Search coverage eligibility responses with a POST body
    question: Can I search eligibility responses with a JSON search body?
  - id: getCoverageEligibilityResponseByIdentifier
    intent: Get a coverage eligibility response
    question: What was the result of a specific eligibility request?
  - id: putCoverageEligibilityResponseByIdentifier
    intent: Replace a coverage eligibility response
    question: How do I overwrite an entire coverage eligibility response?
  - id: patchCoverageEligibilityResponseByIdentifier
    intent: Patch a coverage eligibility response
    question: Can I change just the status of an eligibility response?
  - id: deleteCoverageEligibilityResponseByIdentifier
    intent: Delete a coverage eligibility response
    question: Can I delete a coverage eligibility response?
  - id: getCoverageEligibilityResponseByIdentifierHistory
    intent: List history of a coverage eligibility response
    question: What changes have been made to a coverage eligibility response over time?
  phrasing_ops: 9
  slug: oystehr-coverageeligibilityresponse-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Indicates an actual or potential clinical issue with or between one or more active or proposed clinical actions for a patient; e.g. Drug-drug interaction, Ineffective treatment frequency, Procedure-co
  name: Oystehr Detected Issue API
  phrasing_intents:
  - id: getDetectedIssue
    intent: Search detected issues
    question: Which drug-drug interactions have been flagged for a patient?
  - id: postDetectedIssue
    intent: Record a detected patient safety issue
    question: How do I flag a drug-drug interaction for a patient?
  - id: postDetectedIssueSearch
    intent: Search detected issues with a POST body
    question: Can I send a complex detected issue search in a POST body?
  - id: getDetectedIssueByIdentifier
    intent: Get a detected issue by identifier
    question: How do I read one detected issue by its identifier?
  - id: putDetectedIssueByIdentifier
    intent: Replace a detected issue
    question: How do I fully replace a detected issue?
  - id: patchDetectedIssueByIdentifier
    intent: Patch a detected issue
    question: How do I change just the status of a detected issue?
  - id: deleteDetectedIssueByIdentifier
    intent: Delete a detected issue
    question: How do I remove a detected issue?
  - id: getDetectedIssueByIdentifierHistory
    intent: List a detected issue's version history
    question: How do I see the version history of a detected issue?
  phrasing_ops: 9
  slug: oystehr-detectedissue-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Developers API from Oystehr, for developers.
  name: Oystehr Developers API
  phrasing_intents:
  - id: getDeveloper
    intent: List deprecated developers (v1)
    question: Is there still a v1 endpoint for listing developers?
  - id: postDeveloperInvite
    intent: Invite a developer to the project
    question: How do I invite a new developer to my project?
  - id: getDeveloperV2List
    intent: List developers with pagination and filtering
    question: How do I page through the developers in my project?
  - id: getDeveloperById
    intent: Get a developer by ID
    question: What roles and access policy does a specific developer have?
  - id: patchDeveloperById
    intent: Update a developer's roles or policy
    question: How do I change a developer's roles?
  - id: deleteDeveloperById
    intent: Remove a developer from the project
    question: How do I remove a developer from my project?
  phrasing_ops: 6
  slug: oystehr-developers-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A type of a manufactured item that is used in the provision of healthcare without being substantially changed through that activity. The device may be a medical or non-medical device.
  name: Oystehr Device API
  phrasing_intents:
  - id: getDevice
    intent: Search devices
    question: Which medical devices are registered in Oystehr?
  - id: postDevice
    intent: Create a device
    question: How do I register a new medical device?
  - id: postDeviceSearch
    intent: Search devices with a POST body
    question: Can I send a search body to find devices?
  - id: getDeviceByIdentifier
    intent: Get a device by identifier
    question: How do I look up one device by its identifier?
  - id: putDeviceByIdentifier
    intent: Replace a device
    question: How do I overwrite a device record completely?
  - id: patchDeviceByIdentifier
    intent: Patch a device
    question: Can I change just one field on a device?
  - id: deleteDeviceByIdentifier
    intent: Delete a device
    question: How do I delete a device record?
  - id: getDeviceByIdentifierHistory
    intent: List a device's history
    question: How do I see the change history of a device?
  phrasing_ops: 9
  slug: oystehr-device-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The characteristics, operational status and capabilities of a medical-related component of a medical device.
  name: Oystehr Device Definition API
  phrasing_intents:
  - id: getDeviceDefinition
    intent: Search device component definitions
    question: Which device component definitions match a given type?
  - id: postDeviceDefinition
    intent: Create a device component definition
    question: How do I register a new device component definition?
  - id: postDeviceDefinitionSearch
    intent: Search device definitions with a POST body
    question: Can I send a search body to find device definitions?
  - id: getDeviceDefinitionByIdentifier
    intent: Get a device component definition
    question: How do I read one device definition by identifier?
  - id: putDeviceDefinitionByIdentifier
    intent: Replace a device component definition
    question: How do I overwrite a device definition entirely?
  - id: patchDeviceDefinitionByIdentifier
    intent: Patch a device component definition
    question: Can I change just one field of a device definition?
  - id: deleteDeviceDefinitionByIdentifier
    intent: Delete a device component definition
    question: How do I delete a device definition?
  - id: getDeviceDefinitionByIdentifierHistory
    intent: List history of a device definition
    question: What has changed on a device definition over time?
  phrasing_ops: 9
  slug: oystehr-devicedefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Describes a measurement, calculation or setting capability of a medical device.
  name: Oystehr Device Metric API
  phrasing_intents:
  - id: getDeviceMetric
    intent: Search device metrics
    question: How do I find a pulse oximeter reading metric on a device?
  - id: postDeviceMetric
    intent: Create a device metric
    question: How do I record a new metric capability of a medical device?
  - id: postDeviceMetricSearch
    intent: Search device metrics with a body
    question: Can I search device metrics with a full FHIR search body?
  - id: getDeviceMetricByIdentifier
    intent: Get a device metric
    question: How do I read one device metric by its identifier?
  - id: putDeviceMetricByIdentifier
    intent: Replace a device metric
    question: How do I overwrite a device metric record completely?
  - id: patchDeviceMetricByIdentifier
    intent: Patch a device metric
    question: How do I change just the status of a device metric?
  - id: deleteDeviceMetricByIdentifier
    intent: Delete a device metric
    question: How do I delete a device metric?
  - id: getDeviceMetricByIdentifierHistory
    intent: List a device metric's history
    question: How do I see the change history of a device metric?
  phrasing_ops: 9
  slug: oystehr-devicemetric-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Represents a request for a patient to employ a medical device. The device may be an implantable device, or an external assistive device, such as a walker.
  name: Oystehr Device Request API
  phrasing_intents:
  - id: getDeviceRequest
    intent: Search device requests
    question: Which patients have been prescribed a medical device?
  - id: postDeviceRequest
    intent: Request a medical device for a patient
    question: How do I order an implantable device or walker for a patient?
  - id: postDeviceRequestSearch
    intent: Search device requests with a POST body
    question: Can I search device requests with a JSON body?
  - id: getDeviceRequestByIdentifier
    intent: Get a device request
    question: How do I read one device request by its identifier?
  - id: putDeviceRequestByIdentifier
    intent: Replace a device request
    question: How do I fully replace a device request?
  - id: patchDeviceRequestByIdentifier
    intent: Patch a device request
    question: Can I change just the status of a device request?
  - id: deleteDeviceRequestByIdentifier
    intent: Delete a device request
    question: How do I delete a device request?
  - id: getDeviceRequestByIdentifierHistory
    intent: List a device request's history
    question: How do I see the change history of a device request?
  phrasing_ops: 9
  slug: oystehr-devicerequest-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A record of a device being used by a patient where the record is the result of a report from the patient or another clinician.
  name: Oystehr Device Use Statement API
  phrasing_intents:
  - id: getDeviceUseStatement
    intent: Search device use statements
    question: Which patients are using a particular device?
  - id: postDeviceUseStatement
    intent: Record a device use statement
    question: How do I record that a patient used a device?
  - id: postDeviceUseStatementSearch
    intent: Search device use statements with a POST body
    question: Can I search device use statements with a JSON search body?
  - id: getDeviceUseStatementByIdentifier
    intent: Get a device use statement by identifier
    question: How do I read one device use statement by its identifier?
  - id: putDeviceUseStatementByIdentifier
    intent: Replace a device use statement
    question: How do I overwrite a device use statement completely?
  - id: patchDeviceUseStatementByIdentifier
    intent: Patch a device use statement
    question: Can I change just the status of a device use statement?
  - id: deleteDeviceUseStatementByIdentifier
    intent: Delete a device use statement
    question: How do I delete a device use statement?
  - id: getDeviceUseStatementByIdentifierHistory
    intent: List a device use statement's history
    question: How do I see the change history of a device use statement?
  phrasing_ops: 9
  slug: oystehr-deviceusestatement-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The findings and interpretation of diagnostic tests performed on patients, groups of patients, devices, and locations, and/or specimens derived from these. The report includes clinical context such as
  name: Oystehr Diagnostic Report API
  phrasing_intents:
  - id: getDiagnosticReport
    intent: Search diagnostic reports
    question: How do I find a patient's diagnostic report by date or status?
  - id: postDiagnosticReport
    intent: Create a diagnostic report for a patient
    question: How do I record the results of a genetic test on a patient?
  - id: postDiagnosticReportSearch
    intent: Search diagnostic reports with a POST body
    question: Can I search diagnostic reports using a POST body with a search expression?
  - id: getDiagnosticReportByIdentifier
    intent: Get a diagnostic report by identifier
    question: How do I fetch one diagnostic report when I know its identifier?
  - id: putDiagnosticReportByIdentifier
    intent: Replace a diagnostic report
    question: How do I overwrite an existing diagnostic report with a new one?
  - id: patchDiagnosticReportByIdentifier
    intent: Patch a diagnostic report
    question: How do I change just the status of an existing diagnostic report?
  - id: deleteDiagnosticReportByIdentifier
    intent: Delete a diagnostic report
    question: How do I delete a diagnostic report?
  - id: getDiagnosticReportByIdentifierHistory
    intent: List a diagnostic report's history
    question: How do I see the change history of a diagnostic report?
  phrasing_ops: 9
  slug: oystehr-diagnosticreport-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A reference to a document of any kind for any purpose. Provides metadata about the document so that the document can be discovered and managed. The scope of a document is any seralized object with a m
  name: Oystehr Document Reference API
  phrasing_intents:
  - id: getDocumentReference
    intent: Search document references
    question: How do I find scanned notes or CDA documents stored in Oystehr?
  - id: postDocumentReference
    intent: Create a document reference
    question: How do I register a scanned patient note as a document reference?
  - id: postDocumentReferenceSearch
    intent: Search document references with a POST body
    question: Can I send a complex document reference search as a POST body?
  - id: getDocumentReferenceByIdentifier
    intent: Get a document reference by identifier
    question: How do I fetch one document reference when I know its identifier?
  - id: putDocumentReferenceByIdentifier
    intent: Replace a document reference
    question: How do I overwrite a document reference entirely with a new FHIR object?
  - id: patchDocumentReferenceByIdentifier
    intent: Patch a document reference
    question: How do I change just the status of a document reference?
  - id: deleteDocumentReferenceByIdentifier
    intent: Delete a document reference
    question: How do I delete a document reference by its identifier?
  - id: getDocumentReferenceByIdentifierHistory
    intent: Get the history of a document reference
    question: How do I see the change history of a document reference?
  phrasing_ops: 9
  slug: oystehr-document-reference-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A collection of documents compiled for a purpose together with metadata that applies to the collection.
  name: Oystehr Document Manifest API
  phrasing_intents:
  - id: getDocumentManifest
    intent: Search document manifests
    question: How do I find a patient's clinical document sets?
  - id: postDocumentManifest
    intent: Create a document manifest
    question: How do I register a collection of documents in one manifest?
  - id: postDocumentManifestSearch
    intent: Search document manifests with a POST body
    question: Can I send a complex document manifest search as JSON in a POST body?
  - id: getDocumentManifestByIdentifier
    intent: Get a document manifest
    question: How do I fetch one document manifest by its identifier?
  - id: putDocumentManifestByIdentifier
    intent: Replace a document manifest
    question: How do I fully replace a document manifest?
  - id: patchDocumentManifestByIdentifier
    intent: Patch a document manifest
    question: How do I change the status of a document manifest?
  - id: deleteDocumentManifestByIdentifier
    intent: Delete a document manifest
    question: How do I delete a document manifest?
  - id: getDocumentManifestByIdentifierHistory
    intent: List a document manifest's history
    question: How do I see the change history of a document manifest?
  phrasing_ops: 9
  slug: oystehr-documentmanifest-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: An interaction between a patient and healthcare provider(s) for the purpose of providing healthcare service(s) or assessing the health status of a patient.
  name: Oystehr Encounter API
  phrasing_intents:
  - id: getEncounter
    intent: Search patient encounters
    question: Which encounters were held on a given date?
  - id: postEncounter
    intent: Record an in-person visit
    question: How do I record an appointment or inpatient stay in a FHIR resource?
  - id: postEncounterSearch
    intent: Search encounters with a POST body
    question: Can I send a complex encounter search in a POST body?
  - id: getEncounterByIdentifier
    intent: Get an encounter by identifier
    question: How do I look up one encounter by its identifier?
  - id: putEncounterByIdentifier
    intent: Replace an encounter by identifier
    question: How do I overwrite an encounter record entirely?
  - id: patchEncounterByIdentifier
    intent: Update an Encounter by identifier
    question: How do I update an encounter I found by its identifier?
  - id: deleteEncounterByIdentifier
    intent: Delete an encounter by identifier
    question: How do I delete an encounter?
  - id: getEncounterByIdentifierHistory
    intent: List an encounter's history
    question: What has changed on an encounter over time?
  phrasing_ops: 9
  slug: oystehr-encounter-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The technical details of an endpoint that can be used for electronic services, such as for web services providing XDS.b or a REST endpoint for another FHIR server. This may include any security contex
  name: Oystehr Endpoint API
  phrasing_intents:
  - id: getEndpoint
    intent: Search endpoints
    question: Which endpoints are available for a given payload type?
  - id: postEndpoint
    intent: Create an endpoint
    question: How do I register a new endpoint for a service?
  - id: postEndpointSearch
    intent: Search endpoints with a POST body
    question: Can I search endpoints with a POST body?
  - id: getEndpointByIdentifier
    intent: Get an endpoint by identifier
    question: What are the details of a single endpoint?
  - id: putEndpointByIdentifier
    intent: Replace an endpoint
    question: How do I fully replace an endpoint record?
  - id: patchEndpointByIdentifier
    intent: Patch an endpoint
    question: How do I change just one field on an endpoint?
  - id: deleteEndpointByIdentifier
    intent: Delete an endpoint
    question: How do I delete an endpoint?
  - id: getEndpointByIdentifierHistory
    intent: Get an endpoint's history
    question: What changes have been made to an endpoint over time?
  phrasing_ops: 9
  slug: oystehr-endpoint-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: This resource provides the insurance enrollment details to the insurer regarding a specified coverage.
  name: Oystehr Enrollment Request API
  phrasing_intents:
  - id: getEnrollmentRequest
    intent: Search insurance enrollment requests
    question: How do I find an insurance enrollment request for a patient?
  - id: postEnrollmentRequest
    intent: Create an insurance enrollment request
    question: How do I submit a new insurance enrollment request to an insurer for a coverage?
  - id: postEnrollmentRequestSearch
    intent: Search enrollment requests
    question: Which insurance enrollment requests exist for a given patient?
  - id: getEnrollmentRequestByIdentifier
    intent: Get an enrollment request by identifier
    question: How do I look up one enrollment request by its identifier?
  - id: putEnrollmentRequestByIdentifier
    intent: Replace an enrollment request
    question: How do I fully replace an enrollment request?
  - id: patchEnrollmentRequestByIdentifier
    intent: Patch an enrollment request
    question: How do I change just the status of an enrollment request?
  - id: deleteEnrollmentRequestByIdentifier
    intent: Delete an enrollment request
    question: How do I delete an insurance enrollment request?
  - id: getEnrollmentRequestByIdentifierHistory
    intent: List an enrollment request's history
    question: How do I see the change history of an enrollment request?
  phrasing_ops: 9
  slug: oystehr-enrollmentrequest-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: This resource provides enrollment and plan details from the processing of an EnrollmentRequest resource.
  name: Oystehr Enrollment Response API
  phrasing_intents:
  - id: getEnrollmentResponse
    intent: Search enrollment responses
    question: What was the outcome of a health plan enrollment request?
  - id: postEnrollmentResponse
    intent: Create an enrollment response
    question: How do I record the result of an enrollment request?
  - id: postEnrollmentResponseSearch
    intent: Search enrollment responses with a POST body
    question: Can I search enrollment responses with a POST body?
  - id: getEnrollmentResponseByIdentifier
    intent: Get an enrollment response
    question: What plan details did an enrollment request return?
  - id: putEnrollmentResponseByIdentifier
    intent: Replace an enrollment response
    question: How do I replace an entire enrollment response?
  - id: patchEnrollmentResponseByIdentifier
    intent: Patch an enrollment response
    question: Can I change just the status of an enrollment response?
  - id: deleteEnrollmentResponseByIdentifier
    intent: Delete an enrollment response
    question: Can I delete an enrollment response?
  - id: getEnrollmentResponseByIdentifierHistory
    intent: List an enrollment response's history
    question: Which versions exist for an enrollment response?
  phrasing_ops: 9
  slug: oystehr-enrollmentresponse-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: An association between a patient and an organization / healthcare provider(s) during which time encounters may occur. The managing organization assumes a level of responsibility for the patient during
  name: Oystehr Episode Of Care API
  phrasing_intents:
  - id: getEpisodeOfCare
    intent: Search episode of care resources
    question: Which episode of care covers a patient's treatment on a given date?
  - id: postEpisodeOfCare
    intent: Start an episode of care
    question: How do I start an episode of care for a patient?
  - id: postEpisodeOfCareSearch
    intent: Search episode of care resources with a POST body
    question: Can I search episodes of care with a POST body and a date filter?
  - id: getEpisodeOfCareByIdentifier
    intent: Get an episode of care
    question: What is the status of an episode of care?
  - id: putEpisodeOfCareByIdentifier
    intent: Replace an episode of care
    question: How do I fully replace an episode of care resource?
  - id: patchEpisodeOfCareByIdentifier
    intent: Update an episode of care
    question: How do I close or change an episode of care?
  - id: deleteEpisodeOfCareByIdentifier
    intent: Delete an episode of care
    question: How do I delete an episode of care by identifier?
  - id: getEpisodeOfCareByIdentifierHistory
    intent: List an episode of care's version history
    question: What versions has an episode of care been through?
  phrasing_ops: 9
  slug: oystehr-episodeofcare-api
- baseURL: https://erx-api.zapehr.com/v3
  baseurl_source: declared
  description: The eRx API from Oystehr, for erx.
  name: Oystehr E Rx API
  phrasing_intents:
  - id: getAllergen
    intent: Search for allergens
    question: How do I look up an allergen by name?
  - id: getConfig
    intent: Get eRx project configuration
    question: What is the current eRx configuration for my project?
  - id: getMedication
    intent: Search for medications
    question: How do I find a medication by its name?
  - id: getMedicationDetails
    intent: Get full details of a medication
    question: How do I get the full details of a medication from its NDC?
  - id: getPatientByPatientIdInteractionsAllergy
    intent: Check a patient's drug-allergy interactions
    question: Does this patient have an allergy that would interact with a medication?
  - id: getPatientByPatientIdInteractionsMedication
    intent: Check a patient for drug-drug interactions
    question: Which drugs on a patient's list could interact with each other?
  - id: getPatientByPatientIdInteractionsPrecheckByDrugId
    intent: Check interactions with one drug
    question: Can I check whether a specific drug interacts with a patient's allergies or other medications?
  - id: getPatientByPatientIdMedicationHistory
    intent: Get a patient's medication history
    question: What medications has this patient been prescribed in the past?
  phrasing_ops: 17
  slug: oystehr-erx-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The EventDefinition resource provides a reusable description of when a particular event can occur.
  name: Oystehr Event Definition API
  phrasing_intents:
  - id: getEventDefinition
    intent: Search event definitions
    question: Which event definitions are published in a given jurisdiction?
  - id: postEventDefinition
    intent: Create an event definition
    question: How do I create a reusable event definition for a trigger?
  - id: postEventDefinitionSearch
    intent: Search event definitions with a POST body
    question: Can I search event definitions using a POST body with a filter?
  - id: getEventDefinitionByIdentifier
    intent: Get an event definition
    question: How do I look up one event definition by its identifier?
  - id: putEventDefinitionByIdentifier
    intent: Replace an event definition
    question: How do I overwrite an event definition entirely?
  - id: patchEventDefinitionByIdentifier
    intent: Patch an event definition
    question: Can I change just the status of an event definition?
  - id: deleteEventDefinitionByIdentifier
    intent: Delete an event definition
    question: How do I delete an event definition?
  - id: getEventDefinitionByIdentifierHistory
    intent: List an event definition's history
    question: How do I see the version history of an event definition?
  phrasing_ops: 9
  slug: oystehr-eventdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The Evidence Resource provides a machine-interpretable expression of an evidence concept including the evidence variables (eg population, exposures/interventions, comparators, outcomes, measured varia
  name: Oystehr Evidence API
  phrasing_intents:
  - id: getEvidence
    intent: Search evidence records
    question: How do I find published evidence on a given date?
  - id: postEvidence
    intent: Create an evidence concept
    question: How do I register a new evidence concept in FHIR?
  - id: postEvidenceSearch
    intent: Search evidence with a body
    question: Can I search evidence with a JSON body?
  - id: getEvidenceByIdentifier
    intent: Get an evidence record
    question: How do I read one evidence record by its identifier?
  - id: putEvidenceByIdentifier
    intent: Replace an evidence record
    question: How do I overwrite an existing evidence record?
  - id: patchEvidenceByIdentifier
    intent: Patch evidence by identifier
    question: How do I update an existing evidence concept?
  - id: deleteEvidenceByIdentifier
    intent: Delete an evidence record
    question: How do I delete an evidence record?
  - id: getEvidenceByIdentifierHistory
    intent: List an evidence record's history
    question: How do I see the change history of an evidence record?
  phrasing_ops: 9
  slug: oystehr-evidence-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The EvidenceReport Resource is a specialized container for a collection of resources and codable concepts, adapted to support compositions of Evidence, EvidenceVariable, and Citation resources and rel
  name: Oystehr Evidence Report API
  phrasing_intents:
  - id: getEvidenceReport
    intent: Search evidence reports
    question: How do I find evidence reports published by a specific organization?
  - id: postEvidenceReport
    intent: Create an evidence report
    question: How do I create a new evidence report resource?
  - id: postEvidenceReportSearch
    intent: Search evidence reports with a POST body
    question: Can I send a search body to find evidence reports?
  - id: getEvidenceReportByIdentifier
    intent: Get an evidence report by identifier
    question: How do I fetch one evidence report by its identifier?
  - id: putEvidenceReportByIdentifier
    intent: Replace an evidence report
    question: How do I overwrite an existing evidence report?
  - id: patchEvidenceReportByIdentifier
    intent: Patch an evidence report
    question: How do I partially update an evidence report?
  - id: deleteEvidenceReportByIdentifier
    intent: Delete an evidence report
    question: How do I delete an evidence report?
  - id: getEvidenceReportByIdentifierHistory
    intent: List an evidence report's history
    question: How do I see the change history of an evidence report?
  phrasing_ops: 9
  slug: oystehr-evidencereport-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The EvidenceVariable resource describes an element that knowledge (Evidence) is about.
  name: Oystehr Evidence Variable API
  phrasing_intents:
  - id: getEvidenceVariable
    intent: Search evidence variables
    question: How do I find evidence variables published by a given publisher?
  - id: postEvidenceVariable
    intent: Create an evidence variable
    question: How do I create a new evidence variable resource?
  - id: postEvidenceVariableSearch
    intent: Search evidence variables with a POST body
    question: Can I search evidence variables with a JSON body instead of query parameters?
  - id: getEvidenceVariableByIdentifier
    intent: Get an evidence variable by identifier
    question: How do I read one evidence variable by its identifier?
  - id: putEvidenceVariableByIdentifier
    intent: Replace an evidence variable
    question: How do I fully replace an existing evidence variable?
  - id: patchEvidenceVariableByIdentifier
    intent: Patch an evidence variable
    question: How do I change just the status of an evidence variable?
  - id: deleteEvidenceVariableByIdentifier
    intent: Delete an evidence variable
    question: How do I delete an evidence variable?
  - id: getEvidenceVariableByIdentifierHistory
    intent: List an evidence variable's history
    question: How do I see the change history of an evidence variable?
  phrasing_ops: 9
  slug: oystehr-evidencevariable-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Example of workflow instance.
  name: Oystehr Example Scenario API
  phrasing_intents:
  - id: getExampleScenario
    intent: Search example scenarios
    question: Can I find example scenarios published in a given year?
  - id: postExampleScenario
    intent: Create an example scenario
    question: How do I create a new example scenario resource?
  - id: postExampleScenarioSearch
    intent: Search example scenarios with a POST body
    question: Can I send a search body to find example scenarios?
  - id: getExampleScenarioByIdentifier
    intent: Get an example scenario
    question: Can I fetch one example scenario by its identifier?
  - id: putExampleScenarioByIdentifier
    intent: Replace an example scenario
    question: How do I fully replace an example scenario?
  - id: patchExampleScenarioByIdentifier
    intent: Patch an example scenario
    question: Can I change just the status of an example scenario?
  - id: deleteExampleScenarioByIdentifier
    intent: Delete an example scenario
    question: Can I delete an example scenario by identifier?
  - id: getExampleScenarioByIdentifierHistory
    intent: List an example scenario's history
    question: Can I see the change history of an example scenario?
  phrasing_ops: 9
  slug: oystehr-examplescenario-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: 'This resource provides: the claim details; adjudication details from the processing of a Claim; and optionally account balance information, for informing the subscriber of the benefits provided.'
  name: Oystehr Explanation Of Benefit API
  phrasing_intents:
  - id: getExplanationOfBenefit
    intent: Search Explanation of Benefit resources
    question: How do I find Explanation of Benefit records for a patient?
  - id: postExplanationOfBenefit
    intent: Submit an Explanation of Benefit
    question: How do I explain what a payer paid for a patient's claim?
  - id: postExplanationOfBenefitSearch
    intent: Run a search on Explanation of Benefit resources
    question: Can I search Explanation of Benefit resources with a POST body?
  - id: getExplanationOfBenefitByIdentifier
    intent: Get an Explanation of Benefit by identifier
    question: How do I look up one Explanation of Benefit record by its identifier?
  - id: putExplanationOfBenefitByIdentifier
    intent: Replace an Explanation of Benefit
    question: How do I fully replace an Explanation of Benefit record?
  - id: patchExplanationOfBenefitByIdentifier
    intent: Patch an Explanation of Benefit
    question: How do I partially update an Explanation of Benefit?
  - id: deleteExplanationOfBenefitByIdentifier
    intent: Delete an Explanation of Benefit
    question: How do I delete an Explanation of Benefit record?
  - id: getExplanationOfBenefitByIdentifierHistory
    intent: List the history of an Explanation of Benefit
    question: How do I see the change history of an Explanation of Benefit?
  phrasing_ops: 9
  slug: oystehr-explanationofbenefit-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Significant health conditions for a person related to the patient relevant in the context of care for the patient.
  name: Oystehr Family Member History API
  phrasing_intents:
  - id: getFamilyMemberHistory
    intent: Search family medical history records
    question: Which relatives' health conditions are recorded for a patient?
  - id: postFamilyMemberHistory
    intent: Record a family member health condition
    question: How do I record that a patient's father died in a car accident?
  - id: postFamilyMemberHistorySearch
    intent: Search family member health history entries
    question: Which family members of a patient have a history of heart disease?
  - id: getFamilyMemberHistoryByIdentifier
    intent: Get a family member history record
    question: How do I read one family member history record by identifier?
  - id: putFamilyMemberHistoryByIdentifier
    intent: Replace a family member history record
    question: How do I overwrite an entire family member history entry?
  - id: patchFamilyMemberHistoryByIdentifier
    intent: Patch a family member history record
    question: Can I correct a single field on a family member history without resending it?
  - id: deleteFamilyMemberHistoryByIdentifier
    intent: Delete a family member history record
    question: How do I delete a family member history record?
  - id: getFamilyMemberHistoryByIdentifierHistory
    intent: List versions of a family member history record
    question: How do I see the change history of a family member history record?
  phrasing_ops: 9
  slug: oystehr-familymemberhistory-api
- baseURL: https://fax-api.zapehr.com/v1
  baseurl_source: declared
  description: The Fax API from Oystehr, for fax.
  name: Oystehr Fax API
  phrasing_intents:
  - id: postOffboard
    intent: Offboard a fax number
    question: How do I stop using a fax number and release it from my project?
  - id: postOnboard
    intent: Onboard a fax number
    question: How do I get a new fax number for my project?
  - id: postSend
    intent: Send a fax
    question: How do I send a medical record by fax?
  phrasing_ops: 3
  slug: oystehr-fax-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Prospective warnings of potential issues when providing care to the patient.
  name: Oystehr Flag API
  phrasing_intents:
  - id: getFlag
    intent: Search flags on a patient
    question: How do I find flags raised for a patient?
  - id: postFlag
    intent: Create a flag
    question: How do I create a flag for a patient?
  - id: postFlagSearch
    intent: Search flags with a POST body
    question: Can I search flags with a POST body instead of query parameters?
  - id: getFlagByIdentifier
    intent: Get a flag by identifier
    question: How do I read a single flag by its identifier?
  - id: putFlagByIdentifier
    intent: Replace a flag
    question: How do I fully replace a flag's content?
  - id: patchFlagByIdentifier
    intent: Patch a flag
    question: How do I change just the status of a flag?
  - id: deleteFlagByIdentifier
    intent: Delete a flag
    question: How do I delete a flag?
  - id: getFlagByIdentifierHistory
    intent: List a flag's history
    question: How do I see the history of a flag?
  phrasing_ops: 9
  slug: oystehr-flag-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Describes the intended objective(s) for a patient, group or organization care, for example, weight loss, restoring an activity of daily living, obtaining herd immunity via immunization, meeting a proc
  name: Oystehr Goal API
  phrasing_intents:
  - id: getGoal
    intent: Search patient goals
    question: What goals has a patient set for themselves?
  - id: postGoal
    intent: Create a care goal for a patient
    question: How do I record a patient's goal like losing weight or restoring an activity of daily living?
  - id: postGoalSearch
    intent: Search goals with a POST body
    question: Can I send a goal search as a POST body?
  - id: getGoalByIdentifier
    intent: Get a goal by identifier
    question: How do I look up one goal by its identifier?
  - id: putGoalByIdentifier
    intent: Replace a goal by identifier
    question: Can I overwrite a goal's full definition with a new one?
  - id: patchGoalByIdentifier
    intent: Update a goal by identifier
    question: Can I update a goal's status, for example to set it on hold, using only its identifier?
  - id: deleteGoalByIdentifier
    intent: Delete a goal by identifier
    question: How do I delete a goal from a patient's record?
  - id: getGoalByIdentifierHistory
    intent: List a goal's version history
    question: What changes have been made to a goal over time?
  phrasing_ops: 9
  slug: oystehr-goal-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A formal computable definition of a graph of resources - that is, a coherent set of resources that form a graph by following references. The Graph Definition resource defines a set and makes rules abo
  name: Oystehr Graph Definition API
  phrasing_intents:
  - id: getGraphDefinition
    intent: Search graph definitions
    question: Which FHIR graph definitions exist for a given resource type?
  - id: postGraphDefinition
    intent: Create a graph definition for a FHIR resource graph
    question: Can I define a reusable graph of FHIR resources that follow each other's references?
  - id: postGraphDefinitionSearch
    intent: Search graph definitions with a body
    question: Can I search graph definitions with a request body?
  - id: getGraphDefinitionByIdentifier
    intent: Get a graph definition
    question: How do I read one graph definition by identifier?
  - id: putGraphDefinitionByIdentifier
    intent: Replace a graph definition
    question: How do I overwrite a graph definition entirely?
  - id: patchGraphDefinitionByIdentifier
    intent: Patch a graph definition
    question: Can I change just one field of a graph definition?
  - id: deleteGraphDefinitionByIdentifier
    intent: Delete a graph definition
    question: How do I delete a graph definition?
  - id: getGraphDefinitionByIdentifierHistory
    intent: List a graph definition's history
    question: What changes have been made to a graph definition over time?
  phrasing_ops: 9
  slug: oystehr-graphdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Represents a defined collection of entities that may be discussed or acted upon collectively but which are not expected to act collectively, and are not formally or legally recognized; i.e. a collecti
  name: Oystehr Group API
  phrasing_intents:
  - id: getGroup
    intent: Search animal groups
    question: How do I find a group of animals by its owner?
  - id: postGroup
    intent: Create an animal group
    question: How do I create a new group of animals?
  - id: postGroupSearch
    intent: Search groups with a POST body
    question: Can I send a search body to find animal groups?
  - id: getGroupByIdentifier
    intent: Get an animal group
    question: How do I read one animal group by its identifier?
  - id: putGroupByIdentifier
    intent: Replace an animal group
    question: How do I overwrite an animal group's full definition?
  - id: patchGroupByIdentifier
    intent: Patch an animal group
    question: How do I change just one field on an animal group?
  - id: deleteGroupByIdentifier
    intent: Delete an animal group
    question: How do I delete an animal group?
  - id: getGroupByIdentifierHistory
    intent: List an animal group's history
    question: How do I see the change history of an animal group?
  phrasing_ops: 9
  slug: oystehr-group-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A guidance response is the formal response to a guidance request, including any output parameters returned by the evaluation, as well as the description of any proposed actions to be taken.
  name: Oystehr Guidance Response API
  phrasing_intents:
  - id: getGuidanceResponse
    intent: Search guidance responses
    question: How do I find guidance responses for a patient?
  - id: postGuidanceResponse
    intent: Create a guidance response
    question: How do I submit a formal response to a clinical guidance request?
  - id: postGuidanceResponseSearch
    intent: Search guidance responses with a POST body
    question: Can I search guidance responses with a POST body containing a filter?
  - id: getGuidanceResponseByIdentifier
    intent: Get a guidance response by identifier
    question: How do I read one guidance response by its identifier?
  - id: putGuidanceResponseByIdentifier
    intent: Replace a guidance response
    question: How do I overwrite a guidance response completely?
  - id: patchGuidanceResponseByIdentifier
    intent: Patch a guidance response
    question: How do I change just one field on a guidance response?
  - id: deleteGuidanceResponseByIdentifier
    intent: Delete a guidance response
    question: How do I delete a guidance response?
  - id: getGuidanceResponseByIdentifierHistory
    intent: List a guidance response's history
    question: How do I see the version history of a guidance response?
  phrasing_ops: 9
  slug: oystehr-guidanceresponse-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The details of a healthcare service available at a location.
  name: Oystehr Healthcare Service API
  phrasing_intents:
  - id: getHealthcareService
    intent: Search healthcare services
    question: Which healthcare services does a clinic offer?
  - id: postHealthcareService
    intent: Create a healthcare service
    question: How do I add a new healthcare service for a clinic?
  - id: postHealthcareServiceSearch
    intent: Search healthcare services with a POST body
    question: Can I send a complex healthcare service search as a POST body?
  - id: getHealthcareServiceByIdentifier
    intent: Get a healthcare service by identifier
    question: How do I look up one healthcare service by its identifier?
  - id: putHealthcareServiceByIdentifier
    intent: Replace a healthcare service
    question: How do I fully replace a healthcare service record?
  - id: patchHealthcareServiceByIdentifier
    intent: Patch a healthcare service
    question: Can I change just the status of a healthcare service?
  - id: deleteHealthcareServiceByIdentifier
    intent: Delete a healthcare service
    question: How do I remove a healthcare service?
  - id: getHealthcareServiceByIdentifierHistory
    intent: Get a healthcare service's version history
    question: How do I see the version history of a healthcare service?
  phrasing_ops: 9
  slug: oystehr-healthcare-service-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Representation of the content produced in a DICOM imaging study. A study comprises a set of series, each of which includes a set of Service-Object Pair Instances (SOP Instances - images or other data)
  name: Oystehr Imaging Study API
  phrasing_intents:
  - id: getImagingStudy
    intent: Search imaging studies
    question: Can I find a patient's imaging studies by accession number?
  - id: postImagingStudy
    intent: Create an imaging study
    question: How do I record a new imaging study in FHIR?
  - id: postImagingStudySearch
    intent: Search imaging studies with a POST body
    question: Can I send an imaging study search as a POST body?
  - id: getImagingStudyByIdentifier
    intent: Get an imaging study by identifier
    question: Can I fetch one imaging study by its identifier?
  - id: putImagingStudyByIdentifier
    intent: Replace an imaging study
    question: How do I fully replace an existing imaging study?
  - id: patchImagingStudyByIdentifier
    intent: Patch an imaging study
    question: Can I change just the status of an imaging study?
  - id: deleteImagingStudyByIdentifier
    intent: Delete an imaging study
    question: Can I delete an imaging study?
  - id: getImagingStudyByIdentifierHistory
    intent: List an imaging study's history
    question: Can I see the change history of an imaging study?
  phrasing_ops: 9
  slug: oystehr-imagingstudy-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Describes the event of a patient being administered a vaccine or a record of an immunization as reported by a patient, a clinician or another party.
  name: Oystehr Immunization API
  phrasing_intents:
  - id: getImmunization
    intent: Search immunization records
    question: Which vaccines has a patient received?
  - id: postImmunization
    intent: Record a new immunization
    question: How do I record a vaccine administered to a patient?
  - id: postImmunizationSearch
    intent: Search immunizations with a POST body
    question: Can I search immunizations with a POST body?
  - id: getImmunizationByIdentifier
    intent: Get an immunization by identifier
    question: How do I look up one immunization record by its identifier?
  - id: putImmunizationByIdentifier
    intent: Replace an immunization record
    question: How do I overwrite an entire immunization record?
  - id: patchImmunizationByIdentifier
    intent: Patch an immunization record
    question: Can I change just the status of an immunization?
  - id: deleteImmunizationByIdentifier
    intent: Delete an immunization record
    question: How do I delete an immunization record?
  - id: getImmunizationByIdentifierHistory
    intent: Get the history of an immunization
    question: How do I see the change history of an immunization?
  phrasing_ops: 9
  slug: oystehr-immunization-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Describes a comparison of an immunization event against published recommendations to determine if the administration is "valid" in relation to those recommendations.
  name: Oystehr Immunization Evaluation API
  phrasing_intents:
  - id: getImmunizationEvaluation
    intent: Search immunization evaluations
    question: How do I check whether a patient's vaccine dose was valid against recommendations?
  - id: postImmunizationEvaluation
    intent: Evaluate an immunization against recommendations
    question: How can I check whether a patient's immunization followed the recommended schedule?
  - id: postImmunizationEvaluationSearch
    intent: Search immunization evaluations with a POST body
    question: Can I send a complex immunization evaluation search as a POST body?
  - id: getImmunizationEvaluationByIdentifier
    intent: Get an immunization evaluation
    question: How do I look up one immunization evaluation by its identifier?
  - id: putImmunizationEvaluationByIdentifier
    intent: Replace an immunization evaluation
    question: How do I overwrite an existing immunization evaluation?
  - id: patchImmunizationEvaluationByIdentifier
    intent: Update an immunization evaluation
    question: How do I update an existing immunization evaluation?
  - id: deleteImmunizationEvaluationByIdentifier
    intent: Delete an immunization evaluation
    question: How do I delete an immunization evaluation?
  - id: getImmunizationEvaluationByIdentifierHistory
    intent: List an immunization evaluation's history
    question: How do I see the change history of an immunization evaluation?
  phrasing_ops: 9
  slug: oystehr-immunizationevaluation-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A patient's point-in-time set of recommendations (i.e. forecasting) according to a published schedule with optional supporting justification.
  name: Oystehr Immunization Recommendation API
  phrasing_intents:
  - id: getImmunizationRecommendation
    intent: Search immunization recommendations
    question: Which vaccines does a patient need according to the immunization schedule?
  - id: postImmunizationRecommendation
    intent: Create an immunization recommendation
    question: How do I record a patient's vaccine forecast?
  - id: postImmunizationRecommendationSearch
    intent: Search immunization recommendations with a POST body
    question: Can I send a complex immunization recommendation search in a request body?
  - id: getImmunizationRecommendationByIdentifier
    intent: Get an immunization recommendation
    question: How do I read one immunization recommendation by its identifier?
  - id: putImmunizationRecommendationByIdentifier
    intent: Replace an immunization recommendation
    question: How do I overwrite a vaccine forecast completely?
  - id: patchImmunizationRecommendationByIdentifier
    intent: Patch an immunization recommendation
    question: Can I change just the status of a vaccine forecast?
  - id: deleteImmunizationRecommendationByIdentifier
    intent: Delete an immunization recommendation
    question: How do I delete a vaccine forecast?
  - id: getImmunizationRecommendationByIdentifierHistory
    intent: Get the history of an immunization recommendation
    question: How do I see the change history of a vaccine forecast?
  phrasing_ops: 9
  slug: oystehr-immunizationrecommendation-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A set of rules of how a particular interoperability or standards problem is solved - typically through the use of FHIR resources. This resource is used to gather all the parts of an implementation gui
  name: Oystehr Implementation Guide API
  phrasing_intents:
  - id: getImplementationGuide
    intent: Search implementation guides
    question: Which FHIR implementation guides exist for a given jurisdiction?
  - id: postImplementationGuide
    intent: Create an implementation guide
    question: How do I publish a new FHIR implementation guide?
  - id: postImplementationGuideSearch
    intent: Search implementation guides with a POST body
    question: Can I search implementation guides with a POST body instead of query parameters?
  - id: getImplementationGuideByIdentifier
    intent: Get an implementation guide
    question: How do I read one implementation guide by its identifier?
  - id: putImplementationGuideByIdentifier
    intent: Replace an implementation guide
    question: How do I overwrite an entire implementation guide?
  - id: patchImplementationGuideByIdentifier
    intent: Patch an existing ImplementationGuide
    question: Can I update an existing implementation guide by its identifier?
  - id: deleteImplementationGuideByIdentifier
    intent: Delete an implementation guide
    question: How do I delete an implementation guide?
  - id: getImplementationGuideByIdentifierHistory
    intent: List an implementation guide's history
    question: How do I see the change history of an implementation guide?
  phrasing_ops: 9
  slug: oystehr-implementationguide-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: An ingredient of a manufactured item or pharmaceutical product.
  name: Oystehr Ingredient API
  phrasing_intents:
  - id: getIngredient
    intent: Search ingredients
    question: Which ingredients make up a given drug product?
  - id: postIngredient
    intent: Create an ingredient
    question: How do I add a new ingredient to a drug product?
  - id: postIngredientSearch
    intent: Search ingredients with a POST body
    question: Can I search ingredients with a full FHIR resource body?
  - id: getIngredientByIdentifier
    intent: Get an ingredient by identifier
    question: How do I look up one ingredient by its identifier?
  - id: putIngredientByIdentifier
    intent: Replace an ingredient
    question: How do I overwrite an ingredient record completely?
  - id: patchIngredientByIdentifier
    intent: Patch an ingredient
    question: Can I change just one field of an ingredient?
  - id: deleteIngredientByIdentifier
    intent: Delete an ingredient
    question: How do I remove an ingredient from a product?
  - id: getIngredientByIdentifierHistory
    intent: List an ingredient's history
    question: What changes have been made to an ingredient over time?
  phrasing_ops: 9
  slug: oystehr-ingredient-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Details of a Health Insurance product/plan provided by an organization.
  name: Oystehr Insurance Plan API
  phrasing_intents:
  - id: getInsurancePlan
    intent: Search health insurance plans
    question: Which health insurance plans are offered by a particular administrator?
  - id: postInsurancePlan
    intent: Create a health insurance plan
    question: How do I add a new health insurance product to the system?
  - id: postInsurancePlanSearch
    intent: Search insurance plans with a POST body
    question: Can I send a full insurance plan object in a POST search to find matching plans?
  - id: getInsurancePlanByIdentifier
    intent: Get a health insurance plan
    question: How do I look up one insurance plan by its identifier?
  - id: putInsurancePlanByIdentifier
    intent: Replace a health insurance plan
    question: How do I overwrite an entire insurance plan record?
  - id: patchInsurancePlanByIdentifier
    intent: Patch a health insurance plan
    question: Can I change just one field on an insurance plan without resending the whole record?
  - id: deleteInsurancePlanByIdentifier
    intent: Delete a health insurance plan
    question: How do I remove a health insurance plan from the system?
  - id: getInsurancePlanByIdentifierHistory
    intent: List an insurance plan's history
    question: How do I see the change history of an insurance plan?
  phrasing_ops: 9
  slug: oystehr-insurance-plan-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Invoice containing collected ChargeItems from an Account with calculated individual and total price for Billing purpose.
  name: Oystehr Invoice API
  phrasing_intents:
  - id: getInvoice
    intent: Search invoices
    question: How do I find invoices issued to a patient?
  - id: postInvoice
    intent: Create an invoice from charge items
    question: How do I issue a billing invoice from an account's charges?
  - id: postInvoiceSearch
    intent: Search invoices with a POST body
    question: Can I search invoices with a POST body?
  - id: getInvoiceByIdentifier
    intent: Get an invoice by identifier
    question: How do I look up one invoice by its identifier?
  - id: putInvoiceByIdentifier
    intent: Replace an invoice
    question: How do I replace an entire invoice?
  - id: patchInvoiceByIdentifier
    intent: Patch an invoice
    question: How do I change just one field on an invoice?
  - id: deleteInvoiceByIdentifier
    intent: Delete an invoice
    question: How do I delete an invoice?
  - id: getInvoiceByIdentifierHistory
    intent: Get an invoice's version history
    question: How do I see the version history of an invoice?
  phrasing_ops: 9
  slug: oystehr-invoice-api
- baseURL: https://labs-api.zapehr.com/v1
  baseurl_source: declared
  description: The Lab API from Oystehr, for lab.
  name: Oystehr Lab API
  phrasing_intents:
  - id: getCanonicalQuestionnaireLabByLabGuidCompendiumByCompendiumVersionItemByItemCodeQuestionnaire
    intent: Get the AOE questionnaire for an orderable item
    question: What does the Answer on Entry questionnaire look like for a specific orderable item?
  - id: getOrderableItem
    intent: Search orderable items
    question: Which tests are available for ordering from a lab?
  - id: getRoute
    intent: List lab routes
    question: Which lab routes exist for my project?
  - id: postRoute
    intent: Create a lab route
    question: How do I set up a new route to a lab so I can submit orders?
  - id: deleteRouteByRouteGuid
    intent: Delete a lab route
    question: Can I delete a lab route so I can no longer submit orders to that lab?
  - id: getRouteByRouteGuid
    intent: Get a lab route
    question: What account number and lab does a specific route point to?
  - id: postSubmit
    intent: Submit a lab order
    question: How do I submit a lab order through Oystehr?
  phrasing_ops: 7
  slug: oystehr-lab-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The Library resource is a general-purpose container for knowledge asset definitions. It can be used to describe and expose existing knowledge assets such as logic libraries and information model descr
  name: Oystehr Library API
  phrasing_intents:
  - id: getLibrary
    intent: Search knowledge libraries
    question: Which logic libraries are published for a given jurisdiction?
  - id: postLibrary
    intent: Create a library of knowledge assets
    question: How do I add a new collection of knowledge assets to the FHIR library?
  - id: postLibrarySearch
    intent: Search libraries with a POST body
    question: Can I search libraries using a full FHIR search body?
  - id: getLibraryByIdentifier
    intent: Get a library by identifier
    question: How do I fetch one library by its identifier?
  - id: putLibraryByIdentifier
    intent: Replace a library by identifier
    question: How do I overwrite a library's full definition?
  - id: patchLibraryByIdentifier
    intent: Patch a library by identifier
    question: How do I change just one field of a library?
  - id: deleteLibraryByIdentifier
    intent: Delete a library by identifier
    question: How do I delete a library?
  - id: getLibraryByIdentifierHistory
    intent: List a library's version history
    question: How do I see every version of a library?
  phrasing_ops: 9
  slug: oystehr-library-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Identifies two or more records (resource instances) that refer to the same real-world "occurrence".
  name: Oystehr Linkage API
  phrasing_intents:
  - id: getLinkage
    intent: Search Linkage resources
    question: How do I find records that link two or more resources together?
  - id: postLinkage
    intent: Create a Linkage resource
    question: How do I link two records together in FHIR?
  - id: postLinkageSearch
    intent: Search Linkage resources with a POST body
    question: Can I POST a search body to find linked records?
  - id: getLinkageByIdentifier
    intent: Get a Linkage resource
    question: How do I read one Linkage resource by identifier?
  - id: putLinkageByIdentifier
    intent: Replace a Linkage resource
    question: How do I overwrite a Linkage resource entirely?
  - id: patchLinkageByIdentifier
    intent: Patch a Linkage resource
    question: How do I change just one field on a Linkage resource?
  - id: deleteLinkageByIdentifier
    intent: Delete a Linkage resource
    question: How do I delete a Linkage resource?
  - id: getLinkageByIdentifierHistory
    intent: List history of a Linkage resource
    question: How do I see the change history of a Linkage resource?
  phrasing_ops: 9
  slug: oystehr-linkage-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A list is a curated collection of resources.
  name: Oystehr List API
  phrasing_intents:
  - id: getList
    intent: Search FHIR Lists
    question: Can I find a patient's allergy list by title?
  - id: postList
    intent: Create a FHIR List of resources
    question: How do I create a List resource that groups a patient's allergies?
  - id: postListSearch
    intent: Search Lists with a POST body
    question: Can I search Lists with a JSON body instead of query parameters?
  - id: getListByIdentifier
    intent: Get a List by identifier
    question: Can I fetch one List by its identifier?
  - id: putListByIdentifier
    intent: Replace a List by identifier
    question: How do I overwrite a List's contents entirely?
  - id: patchListByIdentifier
    intent: Patch a List by identifier
    question: Can I change just the status of a List?
  - id: deleteListByIdentifier
    intent: Delete a List by identifier
    question: Can I delete a List I no longer need?
  - id: getListByIdentifierHistory
    intent: Get a List's version history
    question: Can I see every version of a List?
  phrasing_ops: 9
  slug: oystehr-list-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Details and position information for a physical place where services are provided and resources and participants may be stored, found, contained, or accommodated.
  name: Oystehr Location API
  phrasing_intents:
  - id: getLocation
    intent: Search locations
    question: Which beds or rooms are currently housekeeping or contaminated?
  - id: postLocation
    intent: Create a location
    question: How do I add a new clinic or ward to the location registry?
  - id: postLocationSearch
    intent: Search locations with a POST body
    question: Can I send a search body to find locations matching a name or postal code?
  - id: getLocationByIdentifier
    intent: Get a location by identifier
    question: What are the details of one location when I know its identifier?
  - id: putLocationByIdentifier
    intent: Replace a location record
    question: How do I overwrite a location record with a new FHIR object?
  - id: patchLocationByIdentifier
    intent: Patch a location
    question: Can I change just the status of a location without resending the whole record?
  - id: deleteLocationByIdentifier
    intent: Delete a location
    question: How do I remove a location from the registry?
  - id: getLocationByIdentifierHistory
    intent: List a location's history
    question: What changes have been made to a location over time?
  phrasing_ops: 9
  slug: oystehr-location-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The M2M Clients API from Oystehr, for m2m clients.
  name: Oystehr M2M Clients API
  phrasing_intents:
  - id: postM2m
    intent: Create an M2M client
    question: How do I create a machine-to-machine client for a script or serverless function?
  - id: getM2m
    intent: List M2M clients (deprecated)
    question: How do I list all machine-to-machine clients with the older v1 endpoint?
  - id: getM2mMe
    intent: Get the calling M2M client
    question: Which machine-to-machine client am I calling from?
  - id: getM2mV2List
    intent: List M2M clients with pagination
    question: How do I list machine-to-machine clients with pagination and sorting?
  - id: getM2mById
    intent: Get an M2M client
    question: How do I look up one machine-to-machine client by ID?
  - id: deleteM2mById
    intent: Delete an M2M client
    question: How do I delete a machine-to-machine client?
  - id: patchM2mById
    intent: Update an M2M client
    question: How do I rename or change the roles of an existing M2M client?
  - id: postM2mByIdRotateSecret
    intent: Rotate an M2M client's secret
    question: How do I rotate the client secret of a machine-to-machine client?
  phrasing_ops: 8
  slug: oystehr-m2m-clients-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The definition and characteristics of a medicinal manufactured item, such as a tablet or capsule, as contained in a packaged medicinal product.
  name: Oystehr Manufactured Item Definition API
  phrasing_intents:
  - id: getManufacturedItemDefinition
    intent: Search manufactured item definitions
    question: What does a manufactured item definition describe, like a tablet or capsule in a package?
  - id: postManufacturedItemDefinition
    intent: Create a manufactured item definition
    question: How do I define a new manufactured item, such as a tablet?
  - id: postManufacturedItemDefinitionSearch
    intent: Search manufactured item definitions with a body
    question: Can I search manufactured item definitions with a JSON search body?
  - id: getManufacturedItemDefinitionByIdentifier
    intent: Get a manufactured item definition
    question: How do I look up one manufactured item definition by its identifier?
  - id: putManufacturedItemDefinitionByIdentifier
    intent: Replace a manufactured item definition
    question: How do I fully replace a manufactured item definition?
  - id: patchManufacturedItemDefinitionByIdentifier
    intent: Patch a manufactured item definition
    question: Can I partially update a manufactured item definition?
  - id: deleteManufacturedItemDefinitionByIdentifier
    intent: Delete a manufactured item definition
    question: How do I delete a manufactured item definition?
  - id: getManufacturedItemDefinitionByIdentifierHistory
    intent: List a manufactured item definition's history
    question: What changes have been made to a manufactured item definition over time?
  phrasing_ops: 9
  slug: oystehr-manufactureditemdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The Measure resource provides the definition of a quality measure.
  name: Oystehr Measure API
  phrasing_intents:
  - id: getMeasure
    intent: Search quality measures
    question: Which quality measures exist for a given jurisdiction?
  - id: postMeasure
    intent: Create a quality measure
    question: How do I create a new quality measure resource?
  - id: postMeasureSearch
    intent: Search measures with a POST body
    question: Can I send a full measure definition as a search body to find matching measures?
  - id: getMeasureByIdentifier
    intent: Get a measure by identifier
    question: How do I fetch one quality measure by its identifier?
  - id: putMeasureByIdentifier
    intent: Replace a measure by identifier
    question: How do I fully replace an existing measure resource?
  - id: patchMeasureByIdentifier
    intent: Patch a measure by identifier
    question: Can I change just the status of a measure without resending it?
  - id: deleteMeasureByIdentifier
    intent: Delete a measure by identifier
    question: How do I delete a quality measure?
  - id: getMeasureByIdentifierHistory
    intent: List a measure's version history
    question: What versions has a measure had over time?
  phrasing_ops: 9
  slug: oystehr-measure-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The MeasureReport resource contains the results of the calculation of a measure; and optionally a reference to the resources involved in that calculation.
  name: Oystehr Measure Report API
  phrasing_intents:
  - id: getMeasureReport
    intent: Search measure reports
    question: How do I get the results of a measure calculation for a patient?
  - id: postMeasureReport
    intent: Create a measure report
    question: How do I record the results of a quality measure in FHIR?
  - id: postMeasureReportSearch
    intent: Run a search against measure reports
    question: Can I search measure reports with a POST body?
  - id: getMeasureReportByIdentifier
    intent: Get a measure report by identifier
    question: How do I look up one measure report by its identifier?
  - id: putMeasureReportByIdentifier
    intent: Replace a measure report
    question: How do I overwrite a measure report's full content?
  - id: patchMeasureReportByIdentifier
    intent: Patch a measure report
    question: How do I change a single field on a measure report?
  - id: deleteMeasureReportByIdentifier
    intent: Delete a measure report
    question: How do I delete a measure report?
  - id: getMeasureReportByIdentifierHistory
    intent: List a measure report's history
    question: How do I see the version history of a measure report?
  phrasing_ops: 9
  slug: oystehr-measurereport-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A photo, video, or audio recording acquired or used in healthcare. The actual content may be inline or provided by direct reference.
  name: Oystehr Media API
  phrasing_intents:
  - id: getMedia
    intent: Search media resources
    question: How do I find ultrasound images taken on a patient?
  - id: postMedia
    intent: Create a media resource
    question: How do I upload an ultrasound image as a new media resource?
  - id: postMediaSearch
    intent: Search media with a POST body
    question: Can I send a media search as a POST body instead of query parameters?
  - id: getMediaByIdentifier
    intent: Get a media resource by identifier
    question: How do I fetch one media resource by its identifier?
  - id: putMediaByIdentifier
    intent: Replace a media resource
    question: How do I overwrite an existing media resource with a new FHIR object?
  - id: patchMediaByIdentifier
    intent: Patch a media resource
    question: How do I change just the status of an existing media resource?
  - id: deleteMediaByIdentifier
    intent: Delete a media resource
    question: How do I delete a media resource?
  - id: getMediaByIdentifierHistory
    intent: List the history of a media resource
    question: How do I see the version history of a media resource?
  phrasing_ops: 9
  slug: oystehr-media-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Describes the event of a patient consuming or otherwise being administered a medication. This may be as simple as swallowing a tablet or it may be a long running infusion. Related resources tie this e
  name: Oystehr Medication Administration API
  phrasing_intents:
  - id: getMedicationAdministration
    intent: Search medication administrations
    question: Which medications did a patient actually take, and when?
  - id: postMedicationAdministration
    intent: Record a medication administration
    question: How do I record that a patient took a dose of medication?
  - id: postMedicationAdministrationSearch
    intent: Search medication administrations with a POST body
    question: Can I send a complex medication administration search in a POST body?
  - id: getMedicationAdministrationByIdentifier
    intent: Get a medication administration
    question: How do I look up one medication administration by its identifier?
  - id: putMedicationAdministrationByIdentifier
    intent: Replace a medication administration
    question: How do I overwrite a medication administration record entirely?
  - id: patchMedicationAdministrationByIdentifier
    intent: Patch a medication administration record by identifier
    question: Can I change a medication administration event by its identifier?
  - id: deleteMedicationAdministrationByIdentifier
    intent: Delete a medication administration
    question: How do I delete a medication administration record?
  - id: getMedicationAdministrationByIdentifierHistory
    intent: List a medication administration's history
    question: How do I see the change history of a medication administration?
  phrasing_ops: 9
  slug: oystehr-medication-administration-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: This resource is primarily used for the identification and definition of a medication for the purposes of prescribing, dispensing, and administering a medication as well as for making statements about
  name: Oystehr Medication API
  phrasing_intents:
  - id: getMedication
    intent: Search medications
    question: Which medications contain a given ingredient?
  - id: postMedication
    intent: Create a medication
    question: How do I add a new medication to the system?
  - id: postMedicationSearch
    intent: Search medications with a POST body
    question: Can I send a complex medication search in a JSON body?
  - id: getMedicationByIdentifier
    intent: Get a medication by identifier
    question: How do I look up one medication by its identifier?
  - id: putMedicationByIdentifier
    intent: Replace a medication
    question: How do I overwrite a medication record entirely?
  - id: patchMedicationByIdentifier
    intent: Update a medication with a patch
    question: How do I change a medication's status using an identifier?
  - id: deleteMedicationByIdentifier
    intent: Delete a medication
    question: How do I delete a medication?
  - id: getMedicationByIdentifierHistory
    intent: List a medication's version history
    question: What changes have been made to a medication over time?
  phrasing_ops: 9
  slug: oystehr-medication-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: An order or request for both supply of the medication and the instructions for administration of the medication to a patient. The resource is called "MedicationRequest" rather than "MedicationPrescrip
  name: Oystehr Medication Request API
  phrasing_intents:
  - id: getMedicationRequest
    intent: Search medication orders
    question: Which prescriptions has a patient been ordered?
  - id: postMedicationRequest
    intent: Create a medication request
    question: How do I order a medication for a patient?
  - id: postMedicationRequestSearch
    intent: Search medication orders with a body
    question: Can I search medication orders with a JSON search body?
  - id: getMedicationRequestByIdentifier
    intent: Get a medication order by identifier
    question: How do I read one medication order by its identifier?
  - id: putMedicationRequestByIdentifier
    intent: Replace a medication order by identifier
    question: How do I overwrite a medication order with a new one?
  - id: patchMedicationRequestByIdentifier
    intent: Patch a medication order by identifier
    question: Can I change just the status of a medication order?
  - id: deleteMedicationRequestByIdentifier
    intent: Delete a medication order by identifier
    question: How do I delete a medication order?
  - id: getMedicationRequestByIdentifierHistory
    intent: List a medication order's history
    question: What has changed on a medication order over time?
  phrasing_ops: 9
  slug: oystehr-medication-request-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Indicates that a medication product is to be or has been dispensed for a named person/patient. This includes a description of the medication product (supply) provided and the instructions for administ
  name: Oystehr Medication Dispense API
  phrasing_intents:
  - id: getMedicationDispense
    intent: Search medication dispenses
    question: Which medications have been dispensed to a patient?
  - id: postMedicationDispense
    intent: Record a medication dispense
    question: How do I record a medication being dispensed to a patient?
  - id: postMedicationDispenseSearch
    intent: Search dispenses with a POST body
    question: Can I search dispenses with a JSON body instead of query parameters?
  - id: getMedicationDispenseByIdentifier
    intent: Get a medication dispense
    question: How do I look up a medication dispense by its identifier?
  - id: putMedicationDispenseByIdentifier
    intent: Replace a medication dispense
    question: Can I overwrite a dispense record entirely?
  - id: patchMedicationDispenseByIdentifier
    intent: Update a medication dispense
    question: Can I correct the status of a medication dispense after it was recorded?
  - id: deleteMedicationDispenseByIdentifier
    intent: Delete a medication dispense
    question: Can I delete a medication dispense record?
  - id: getMedicationDispenseByIdentifierHistory
    intent: List a dispense's version history
    question: Which versions exist for a medication dispense?
  phrasing_ops: 9
  slug: oystehr-medicationdispense-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Information about a medication that is used to support knowledge.
  name: Oystehr Medication Knowledge API
  phrasing_intents:
  - id: getMedicationKnowledge
    intent: Search medication knowledge
    question: How do I look up a medication's knowledge by its code?
  - id: postMedicationKnowledge
    intent: Create medication knowledge
    question: How do I add a new medication to the knowledge base?
  - id: postMedicationKnowledgeSearch
    intent: Search medication knowledge with a POST body
    question: Can I send a search body to find medication knowledge?
  - id: getMedicationKnowledgeByIdentifier
    intent: Get medication knowledge by identifier
    question: How do I fetch one medication knowledge record by its identifier?
  - id: putMedicationKnowledgeByIdentifier
    intent: Replace medication knowledge by identifier
    question: How do I overwrite a medication knowledge record?
  - id: patchMedicationKnowledgeByIdentifier
    intent: Patch medication knowledge by identifier
    question: How do I partially update a medication knowledge record?
  - id: deleteMedicationKnowledgeByIdentifier
    intent: Delete medication knowledge by identifier
    question: How do I delete a medication knowledge record?
  - id: getMedicationKnowledgeByIdentifierHistory
    intent: List medication knowledge history
    question: How do I see the change history of a medication knowledge record?
  phrasing_ops: 9
  slug: oystehr-medicationknowledge-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A record of a medication that is being consumed by a patient. A MedicationStatement may indicate that the patient may be taking the medication now or has taken the medication in the past or will be ta
  name: Oystehr Medication Statement API
  phrasing_intents:
  - id: getMedicationStatement
    intent: Search medication statements
    question: Which medications has a patient been taking, past or future?
  - id: postMedicationStatement
    intent: Record a patient's medication
    question: How do I record what medication a patient is taking?
  - id: postMedicationStatementSearch
    intent: Search medication statements with a POST body
    question: Can I search medication statements with a JSON search body?
  - id: getMedicationStatementByIdentifier
    intent: Get a medication statement by identifier
    question: How do I look up one medication statement by its identifier?
  - id: putMedicationStatementByIdentifier
    intent: Replace a medication statement
    question: How do I overwrite a medication statement entirely?
  - id: patchMedicationStatementByIdentifier
    intent: Patch a medication statement
    question: Can I partially update a medication statement?
  - id: deleteMedicationStatementByIdentifier
    intent: Delete a medication statement
    question: How do I delete a medication statement?
  - id: getMedicationStatementByIdentifierHistory
    intent: List a medication statement's version history
    question: How do I see the version history of a medication statement?
  phrasing_ops: 9
  slug: oystehr-medicationstatement-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Detailed definition of a medicinal product, typically for uses other than direct patient care (e.g. regulatory use, drug catalogs, to support prescribing, adverse events management etc.).
  name: Oystehr Medicinal Product Definition API
  phrasing_intents:
  - id: getMedicinalProductDefinition
    intent: Search medicinal product definitions
    question: How do I find the medicinal product definition for a drug by its name?
  - id: postMedicinalProductDefinition
    intent: Create a medicinal product definition
    question: How do I create a new medicinal product definition for a drug?
  - id: postMedicinalProductDefinitionSearch
    intent: Search medicinal product definitions with a POST body
    question: Can I send a search body to find medicinal product definitions?
  - id: getMedicinalProductDefinitionByIdentifier
    intent: Get a medicinal product definition
    question: How do I look up one medicinal product definition by its identifier?
  - id: putMedicinalProductDefinitionByIdentifier
    intent: Replace a medicinal product definition
    question: How do I overwrite a medicinal product definition record?
  - id: patchMedicinalProductDefinitionByIdentifier
    intent: Patch a medicinal product definition
    question: How do I change just one field on a medicinal product definition?
  - id: deleteMedicinalProductDefinitionByIdentifier
    intent: Delete a medicinal product definition
    question: How do I delete a medicinal product definition?
  - id: getMedicinalProductDefinitionByIdentifierHistory
    intent: List a medicinal product definition's history
    question: How do I see the change history of a medicinal product definition?
  phrasing_ops: 9
  slug: oystehr-medicinalproductdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Defines the characteristics of a message that can be shared between systems, including the type of event that initiates the message, the content to be transmitted and what response(s), if any, are per
  name: Oystehr Message Definition API
  phrasing_intents:
  - id: getMessageDefinition
    intent: Search message definitions
    question: Which message definitions are published in a given jurisdiction?
  - id: postMessageDefinition
    intent: Define a FHIR message to share
    question: How do I describe the event and content of a message shared between FHIR systems?
  - id: postMessageDefinitionSearch
    intent: Search message definitions with a POST body
    question: Can I search message definitions using a JSON search body?
  - id: getMessageDefinitionByIdentifier
    intent: Get a message definition by identifier
    question: How do I look up one message definition by its identifier?
  - id: putMessageDefinitionByIdentifier
    intent: Replace a message definition
    question: How do I overwrite a message definition entirely?
  - id: patchMessageDefinitionByIdentifier
    intent: Patch a message definition
    question: How do I change just one field on a message definition?
  - id: deleteMessageDefinitionByIdentifier
    intent: Delete a message definition
    question: How do I delete a message definition?
  - id: getMessageDefinitionByIdentifierHistory
    intent: List a message definition's history
    question: How do I see the change history of a message definition?
  phrasing_ops: 9
  slug: oystehr-messagedefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The header for a message exchange that is either requesting or responding to an action. The reference(s) that are the subject of the action as well as other information related to the action are typic
  name: Oystehr Message Header API
  phrasing_intents:
  - id: getMessageHeader
    intent: Search message headers
    question: Which message headers were sent to a particular receiver?
  - id: postMessageHeader
    intent: Create a message header
    question: How do I send a message header for a bundle of resources?
  - id: postMessageHeaderSearch
    intent: Search message headers with a POST body
    question: Can I search message headers with a JSON body instead of query parameters?
  - id: getMessageHeaderByIdentifier
    intent: Get a message header by identifier
    question: How do I read one message header by its identifier?
  - id: putMessageHeaderByIdentifier
    intent: Replace a message header
    question: How do I overwrite a message header's full content?
  - id: patchMessageHeaderByIdentifier
    intent: Patch a message header
    question: How do I change just one field on a message header?
  - id: deleteMessageHeaderByIdentifier
    intent: Delete a message header
    question: How do I delete a message header?
  - id: getMessageHeaderByIdentifierHistory
    intent: List a message header's history
    question: What changes have been made to a message header over time?
  phrasing_ops: 9
  slug: oystehr-messageheader-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Messaging API from Oystehr, for messaging.
  name: Oystehr Messaging API
  phrasing_intents:
  - id: getMessagingConfig
    intent: Get the messaging services configuration
    question: What phone number and rate limits does the messaging service use?
  - id: postMessagingConversation
    intent: Create a messaging conversation
    question: How do I start a messaging conversation between a provider and a patient?
  - id: getMessagingConversationToken
    intent: Get a token to join a conversation
    question: How do I get a token to let a patient join a messaging conversation?
  - id: postMessagingConversationByConversationIdMessage
    intent: Send a message to a conversation
    question: How do I send a message to an existing conversation?
  - id: postMessagingConversationByConversationIdParticipant
    intent: Add a participant to a conversation
    question: How do I add another participant to an existing conversation?
  - id: deleteMessagingConversationByConversationIdParticipant
    intent: Remove a participant from a conversation
    question: How do I remove a participant from a conversation?
  - id: postMessagingTransactionalSmsSend
    intent: Send an SMS to a user
    question: How do I send a patient a text message with an appointment reminder?
  phrasing_ops: 7
  slug: oystehr-messaging-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Raw data describing a biological sequence.
  name: Oystehr Molecular Sequence API
  phrasing_intents:
  - id: getMolecularSequence
    intent: Search molecular sequences
    question: How do I find a patient's BRCA2 sequence?
  - id: postMolecularSequence
    intent: Create a molecular sequence
    question: How do I submit a new DNA or RNA sequence?
  - id: postMolecularSequenceSearch
    intent: Search sequences with a POST body
    question: Can I send a complex sequence search in a POST body?
  - id: getMolecularSequenceByIdentifier
    intent: Get a molecular sequence
    question: How do I fetch one sequence by its identifier?
  - id: putMolecularSequenceByIdentifier
    intent: Replace a molecular sequence
    question: How do I overwrite a whole sequence record?
  - id: patchMolecularSequenceByIdentifier
    intent: Patch a molecular sequence
    question: How do I change just the status of a sequence?
  - id: deleteMolecularSequenceByIdentifier
    intent: Delete a molecular sequence
    question: How do I delete a sequence I no longer need?
  - id: getMolecularSequenceByIdentifierHistory
    intent: List a sequence's history
    question: How do I see the change history of a sequence?
  phrasing_ops: 9
  slug: oystehr-molecularsequence-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A curated namespace that issues unique symbols within that namespace for the identification of concepts, people, devices, etc. Represents a "System" used within the Identifier and Coding data types.
  name: Oystehr Naming System API
  phrasing_intents:
  - id: getNamingSystem
    intent: Search naming systems
    question: Which naming systems are used to identify patients or practitioners?
  - id: postNamingSystem
    intent: Create a naming system
    question: How do I register a new namespace for identifiers?
  - id: postNamingSystemSearch
    intent: Search naming systems with a body
    question: Can I search naming systems with a POST body?
  - id: getNamingSystemByIdentifier
    intent: Get a naming system
    question: What is the status of a naming system?
  - id: putNamingSystemByIdentifier
    intent: Replace a naming system
    question: How do I overwrite a naming system record?
  - id: patchNamingSystemByIdentifier
    intent: Patch a naming system
    question: Can I change a naming system's status without replacing it?
  - id: deleteNamingSystemByIdentifier
    intent: Delete a naming system
    question: How do I remove a naming system?
  - id: getNamingSystemByIdentifierHistory
    intent: List a naming system's history
    question: What changes have been made to a naming system?
  phrasing_ops: 9
  slug: oystehr-namingsystem-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A request to supply a diet, formula feeding (enteral) or oral nutritional supplement to a patient/resident.
  name: Oystehr Nutrition Order API
  phrasing_intents:
  - id: getNutritionOrder
    intent: Search nutrition orders
    question: Which dietary orders have been placed for a patient?
  - id: postNutritionOrder
    intent: Place a nutrition order
    question: How do I order a prescription diet or enteral feeding for a patient?
  - id: postNutritionOrderSearch
    intent: Search nutrition orders by filters
    question: Which resident orders were placed on a certain date?
  - id: getNutritionOrderByIdentifier
    intent: Get a nutrition order by identifier
    question: How do I look up one nutrition order by its identifier?
  - id: putNutritionOrderByIdentifier
    intent: Replace a nutrition order
    question: Can I overwrite a whole nutrition order with a new one?
  - id: patchNutritionOrderByIdentifier
    intent: Patch an existing nutrition order
    question: How do I change the status of a nutrition order that already exists?
  - id: deleteNutritionOrderByIdentifier
    intent: Delete a nutrition order
    question: How do I delete a nutrition order?
  - id: getNutritionOrderByIdentifierHistory
    intent: List a nutrition order's history
    question: What changes have been made to a nutrition order over time?
  phrasing_ops: 9
  slug: oystehr-nutritionorder-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A food or fluid product that is consumed by patients.
  name: Oystehr Nutrition Product API
  phrasing_intents:
  - id: getNutritionProduct
    intent: Search nutrition products
    question: How do I find a nutrition product by its identifier?
  - id: postNutritionProduct
    intent: Create a nutrition product
    question: How do I add a new food or fluid product consumed by patients?
  - id: postNutritionProductSearch
    intent: Search nutrition products by body
    question: Can I send a search body to find nutrition products?
  - id: getNutritionProductByIdentifier
    intent: Get a nutrition product
    question: How do I read one nutrition product by identifier?
  - id: putNutritionProductByIdentifier
    intent: Replace a nutrition product
    question: How do I fully replace a nutrition product record?
  - id: patchNutritionProductByIdentifier
    intent: Patch a nutrition product
    question: How do I change a single field on a nutrition product?
  - id: deleteNutritionProductByIdentifier
    intent: Delete a nutrition product
    question: How do I delete a nutrition product?
  - id: getNutritionProductByIdentifierHistory
    intent: List a nutrition product's history
    question: How do I see the change history of a nutrition product?
  phrasing_ops: 9
  slug: oystehr-nutritionproduct-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Measurements and simple assertions made about a patient, device or other subject.
  name: Oystehr Observation API
  phrasing_intents:
  - id: getObservation
    intent: Search patient observations
    question: How do I find a patient's vital signs recorded on a certain date?
  - id: postObservation
    intent: Record a patient observation
    question: How do I record a patient's oxygen saturation as an observation?
  - id: postObservationSearch
    intent: Search patient observations
    question: What blood pressure readings has a patient had?
  - id: getObservationByIdentifier
    intent: Get an observation by identifier
    question: How do I fetch one observation when I know its identifier?
  - id: putObservationByIdentifier
    intent: Replace an observation by identifier
    question: How do I overwrite an existing observation record?
  - id: patchObservationByIdentifier
    intent: Patch an observation
    question: Can I change the status of an already existing observation?
  - id: deleteObservationByIdentifier
    intent: Delete an observation by identifier
    question: How do I delete an observation when I know its identifier?
  - id: getObservationByIdentifierHistory
    intent: Get an observation's version history
    question: How do I see the change history of an observation?
  phrasing_ops: 9
  slug: oystehr-observation-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Set of definitional characteristics for a kind of observation or measurement produced or consumed by an orderable health care service.
  name: Oystehr Observation Definition API
  phrasing_intents:
  - id: getObservationDefinition
    intent: List observation definitions
    question: What observation definitions are defined in Oystehr?
  - id: postObservationDefinition
    intent: Create an observation definition
    question: How do I define a new lab test or vital sign as an observation definition?
  - id: postObservationDefinitionSearch
    intent: Search observation definitions
    question: Can I run a FHIR search on observation definitions?
  - id: getObservationDefinitionByIdentifier
    intent: Get an observation definition
    question: How do I read one observation definition by its identifier?
  - id: putObservationDefinitionByIdentifier
    intent: Replace an observation definition
    question: How do I fully replace an observation definition?
  - id: patchObservationDefinitionByIdentifier
    intent: Patch an observation definition
    question: Can I change just the status of an observation definition?
  - id: deleteObservationDefinitionByIdentifier
    intent: Delete an observation definition
    question: How do I delete an observation definition?
  - id: getObservationDefinitionByIdentifierHistory
    intent: List an observation definition's history
    question: How has an observation definition changed over time?
  phrasing_ops: 9
  slug: oystehr-observationdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A formal computable definition of an operation (on the RESTful interface) or a named query (using the search interaction).
  name: Oystehr Operation Definition API
  phrasing_intents:
  - id: getOperationDefinition
    intent: Search operation definitions
    question: What operations are defined on the FHIR REST interface?
  - id: postOperationDefinition
    intent: Create an OperationDefinition
    question: How do I register a new FHIR operation definition?
  - id: postOperationDefinitionSearch
    intent: Search OperationDefinitions
    question: Which FHIR operation definitions are published in a given jurisdiction?
  - id: getOperationDefinitionByIdentifier
    intent: Get an operation definition by identifier
    question: How do I read one operation definition by its identifier?
  - id: putOperationDefinitionByIdentifier
    intent: Replace an operation definition
    question: How do I replace an operation definition entirely?
  - id: patchOperationDefinitionByIdentifier
    intent: Patch an operation definition
    question: How do I partially update an operation definition?
  - id: deleteOperationDefinitionByIdentifier
    intent: Delete an operation definition
    question: How do I delete an operation definition?
  - id: getOperationDefinitionByIdentifierHistory
    intent: Get the history of an operation definition
    question: What has changed on an operation definition over time?
  phrasing_ops: 9
  slug: oystehr-operationdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A collection of error, warning, or information messages that result from a system action.
  name: Oystehr Operation Outcome API
  phrasing_intents:
  - id: getOperationOutcome
    intent: Search OperationOutcome resources
    question: How do I find the error messages a FHIR server returned?
  - id: postOperationOutcome
    intent: Create an OperationOutcome resource
    question: How do I record an error message as an OperationOutcome resource?
  - id: postOperationOutcomeSearch
    intent: Search OperationOutcomes with a POST body
    question: Can I search OperationOutcome resources using a POST body search?
  - id: getOperationOutcomeByIdentifier
    intent: Get an OperationOutcome resource
    question: How do I read a single OperationOutcome resource by its identifier?
  - id: putOperationOutcomeByIdentifier
    intent: Replace an OperationOutcome resource
    question: How do I replace an entire OperationOutcome resource?
  - id: patchOperationOutcomeByIdentifier
    intent: Patch an OperationOutcome resource
    question: How do I change just the severity of an OperationOutcome?
  - id: deleteOperationOutcomeByIdentifier
    intent: Delete an OperationOutcome resource
    question: How do I delete an OperationOutcome resource?
  - id: getOperationOutcomeByIdentifierHistory
    intent: Get the history of an OperationOutcome
    question: How do I see the version history of an OperationOutcome?
  phrasing_ops: 9
  slug: oystehr-operationoutcome-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A formally or informally recognized grouping of people or organizations formed for the purpose of achieving some form of collective action. Includes companies, institutions, corporations, departments,
  name: Oystehr Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Get an organization by name or ID (GET)
    question: How do I look up a healthcare provider by name with a GET request?
  - id: postOrganization
    intent: Create an organization
    question: How do I add a new healthcare practice as an organization?
  - id: postOrganizationSearch
    intent: Search organizations with a POST body (POST)
    question: Which endpoint accepts a search body for organizations?
  - id: getOrganizationByIdentifier
    intent: Get an organization by identifier
    question: How do I look up one organization by its identifier?
  - id: putOrganizationByIdentifier
    intent: Replace an organization
    question: How do I overwrite an organization record completely?
  - id: patchOrganizationByIdentifier
    intent: Patch an organization
    question: How do I change just one field of an organization?
  - id: deleteOrganizationByIdentifier
    intent: Delete an organization
    question: How do I delete an organization?
  - id: getOrganizationByIdentifierHistory
    intent: List an organization's history
    question: What changes have been made to an organization over time?
  phrasing_ops: 9
  slug: oystehr-organization-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Defines an affiliation/assotiation/relationship between 2 distinct oganizations, that is not a part-of relationship/sub-division relationship.
  name: Oystehr Organization Affiliation API
  phrasing_intents:
  - id: getOrganizationAffiliation
    intent: Search organization affiliations
    question: Which organizations are affiliated with a primary organization in a given specialty?
  - id: postOrganizationAffiliation
    intent: Create an organization affiliation
    question: How do I record that one organization provides services to another?
  - id: postOrganizationAffiliationSearch
    intent: Search affiliations with a POST body
    question: Can I send a full FHIR search body to find affiliations?
  - id: getOrganizationAffiliationByIdentifier
    intent: Get an organization affiliation
    question: How do I look up one affiliation by its identifier?
  - id: putOrganizationAffiliationByIdentifier
    intent: Replace an organization affiliation
    question: How do I overwrite an entire affiliation record?
  - id: patchOrganizationAffiliationByIdentifier
    intent: Patch an organization affiliation
    question: Can I change just the status of an affiliation?
  - id: deleteOrganizationAffiliationByIdentifier
    intent: Delete an organization affiliation
    question: How do I remove an affiliation between organizations?
  - id: getOrganizationAffiliationByIdentifierHistory
    intent: List an affiliation's history
    question: What has changed in an affiliation over time?
  phrasing_ops: 9
  slug: oystehr-organizationaffiliation-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A medically related item or items, in a container or package.
  name: Oystehr Packaged Product Definition API
  phrasing_intents:
  - id: getPackagedProductDefinition
    intent: Search packaged product definitions
    question: How do I find packaged products that contain a particular medication?
  - id: postPackagedProductDefinition
    intent: Create a packaged product definition
    question: How do I register a new packaged product definition?
  - id: postPackagedProductDefinitionSearch
    intent: Search packaged product definitions (POST)
    question: Is there a POST search for packaged product definitions?
  - id: getPackagedProductDefinitionByIdentifier
    intent: Get a packaged product definition
    question: How do I look up one packaged product definition by its identifier?
  - id: putPackagedProductDefinitionByIdentifier
    intent: Replace a packaged product definition
    question: How do I fully replace a packaged product definition?
  - id: patchPackagedProductDefinitionByIdentifier
    intent: Patch a packaged product definition
    question: How do I change just the status of a packaged product definition?
  - id: deletePackagedProductDefinitionByIdentifier
    intent: Delete a packaged product definition
    question: How do I delete a packaged product definition?
  - id: getPackagedProductDefinitionByIdentifierHistory
    intent: List versions of a packaged product definition
    question: How do I see the version history of a packaged product definition?
  phrasing_ops: 9
  slug: oystehr-packagedproductdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Demographics and other administrative information about an individual or animal receiving care or other health-related services.
  name: Oystehr Patient API
  phrasing_intents:
  - id: getPatient
    intent: Search patients
    question: How do I find a patient by name, birth date or phone number?
  - id: postPatient
    intent: Create a patient
    question: How do I add a new patient to the system?
  - id: postPatientSearch
    intent: Search patients with a POST body
    question: Can I send a complex patient search in a POST body?
  - id: getPatientByIdentifier
    intent: Get a patient by identifier
    question: How do I look up one patient record by its identifier?
  - id: putPatientByIdentifier
    intent: Replace a patient record
    question: How do I overwrite a patient record with a new full record?
  - id: patchPatientByIdentifier
    intent: Patch a patient record
    question: How do I change just one field on a patient record?
  - id: deletePatientByIdentifier
    intent: Delete a patient
    question: How do I delete a patient record?
  - id: getPatientByIdentifierHistory
    intent: List a patient's history
    question: How do I see the change history of a patient record?
  phrasing_ops: 9
  slug: oystehr-patient-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Payment API from Oystehr, for payment.
  name: Oystehr Payment API
  phrasing_intents:
  - id: postPaymentChargeIssue
    intent: Charge a patient for an encounter
    question: How do I bill a patient for a specific encounter?
  - id: postPaymentChargeStatus
    intent: Check the status of a patient's charge
    question: Has the charge for an encounter gone through?
  - id: deletePaymentPaymentMethod
    intent: Remove a payment method as default
    question: How do I stop a patient's default payment method from being charged?
  - id: postPaymentPaymentMethodList
    intent: List a patient's payment methods
    question: Which payment methods are set up for a patient?
  - id: postPaymentPaymentMethodSetDefault
    intent: Make a payment method the default
    question: How do I make a new card the patient's default payment method?
  - id: postPaymentPaymentMethodSetup
    intent: Add a new payment method for a patient
    question: How do I add a new credit card for a patient?
  phrasing_ops: 6
  slug: oystehr-payment-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: This resource provides the status of the payment for goods and services rendered, and the request and response resource references.
  name: Oystehr Payment Notice API
  phrasing_intents:
  - id: getPaymentNotice
    intent: Search payment notices
    question: How do I find payment notices for a claim?
  - id: postPaymentNotice
    intent: Notify a payer of a payment
    question: How does a payer know that a claim has been paid?
  - id: postPaymentNoticeSearch
    intent: Search payment notices
    question: Has a claim been paid, and what is its payment notice status?
  - id: getPaymentNoticeByIdentifier
    intent: Get a payment notice by identifier
    question: How do I look up one payment notice by its identifier?
  - id: putPaymentNoticeByIdentifier
    intent: Replace a payment notice
    question: How do I fully replace a payment notice?
  - id: patchPaymentNoticeByIdentifier
    intent: Update a payment notice status
    question: Can I change the status of an existing payment notice?
  - id: deletePaymentNoticeByIdentifier
    intent: Delete a payment notice
    question: How do I delete a payment notice?
  - id: getPaymentNoticeByIdentifierHistory
    intent: List a payment notice's history
    question: How do I see the change history of a payment notice?
  phrasing_ops: 9
  slug: oystehr-paymentnotice-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: This resource provides the details including amount of a payment and allocates the payment items being paid.
  name: Oystehr Payment Reconciliation API
  phrasing_intents:
  - id: getPaymentReconciliation
    intent: Search payment reconciliations
    question: Which payments have been reconciled against a given claim?
  - id: postPaymentReconciliation
    intent: Record a payment reconciliation
    question: How do I record a payment that a payer made against specific bills?
  - id: postPaymentReconciliationSearch
    intent: Search payment reconciliations
    question: Which payment reconciliations have been issued to a particular payer?
  - id: getPaymentReconciliationByIdentifier
    intent: Get a payment reconciliation
    question: What amount was paid on a specific reconciliation?
  - id: putPaymentReconciliationByIdentifier
    intent: Replace a payment reconciliation
    question: How do I overwrite a whole payment reconciliation record?
  - id: patchPaymentReconciliationByIdentifier
    intent: Update a payment reconciliation
    question: How do I correct a payment reconciliation after it was sent?
  - id: deletePaymentReconciliationByIdentifier
    intent: Delete a payment reconciliation
    question: Can I delete a payment reconciliation I recorded by mistake?
  - id: getPaymentReconciliationByIdentifierHistory
    intent: List a reconciliation's history
    question: What changes have been made to a payment reconciliation over time?
  phrasing_ops: 9
  slug: oystehr-paymentreconciliation-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Demographics and administrative information about a person independent of a specific health-related context.
  name: Oystehr Person API
  phrasing_intents:
  - id: getPerson
    intent: Search people
    question: How do I find a person by name or birthdate?
  - id: postPerson
    intent: Create a person record
    question: How do I add a new person to the system?
  - id: postPersonSearch
    intent: Search people with a POST body
    question: Can I send a search body to find people?
  - id: getPersonByIdentifier
    intent: Get a person by identifier
    question: How do I look up a person by their identifier?
  - id: putPersonByIdentifier
    intent: Replace a person record
    question: How do I overwrite a person record entirely?
  - id: patchPersonByIdentifier
    intent: Patch a person record
    question: How do I change just a few fields on a person?
  - id: deletePersonByIdentifier
    intent: Delete a person record
    question: How do I delete a person record?
  - id: getPersonByIdentifierHistory
    intent: List a person's change history
    question: How do I see the change history of a person?
  phrasing_ops: 9
  slug: oystehr-person-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: This resource allows for the definition of various types of plans as a sharable, consumable, and executable artifact. The resource is general enough to support the description of a broad range of clin
  name: Oystehr Plan Definition API
  phrasing_intents:
  - id: getPlanDefinition
    intent: Search PlanDefinition resources
    question: How do I find a PlanDefinition by its URL or status?
  - id: postPlanDefinition
    intent: Create a PlanDefinition
    question: How do I define a shared, consumable clinical or non-clinical plan such as a protocol or drug quality spec?
  - id: postPlanDefinitionSearch
    intent: Search PlanDefinitions
    question: Can I find PlanDefinitions published on a date or by a publisher?
  - id: getPlanDefinitionByIdentifier
    intent: Get a PlanDefinition by identifier
    question: How do I read one PlanDefinition by its identifier?
  - id: putPlanDefinitionByIdentifier
    intent: Replace a PlanDefinition
    question: How do I overwrite a PlanDefinition identified by an identifier?
  - id: patchPlanDefinitionByIdentifier
    intent: Patch a PlanDefinition with JSON patch operations
    question: Can I patch an existing PlanDefinition without sending the full object?
  - id: deletePlanDefinitionByIdentifier
    intent: Delete a PlanDefinition by identifier
    question: How do I delete a PlanDefinition?
  - id: getPlanDefinitionByIdentifierHistory
    intent: List the history of a PlanDefinition
    question: How do I see the change history of a PlanDefinition?
  phrasing_ops: 9
  slug: oystehr-plandefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A person who is directly or indirectly involved in the provisioning of healthcare.
  name: Oystehr Practitioner API
  phrasing_intents:
  - id: getPractitioner
    intent: Search practitioners
    question: How do I find a doctor by name or specialty?
  - id: postPractitioner
    intent: Create a practitioner
    question: How do I add a new doctor to the practitioner registry?
  - id: postPractitionerSearch
    intent: Search practitioners with a POST body
    question: Can I POST a practitioner search body to find practitioners?
  - id: getPractitionerByIdentifier
    intent: Get a practitioner by identifier
    question: How do I look up one practitioner by their identifier?
  - id: putPractitionerByIdentifier
    intent: Replace a practitioner
    question: How do I overwrite a practitioner record entirely?
  - id: patchPractitionerByIdentifier
    intent: Patch a practitioner by identifier
    question: How do I update a practitioner's details with a JSON patch?
  - id: deletePractitionerByIdentifier
    intent: Delete a practitioner
    question: How do I delete a practitioner from the registry?
  - id: getPractitionerByIdentifierHistory
    intent: List a practitioner's history
    question: How do I see the change history of a practitioner?
  phrasing_ops: 9
  slug: oystehr-practitioner-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A specific set of Roles/Locations/specialties/services that a practitioner may perform at an organization for a period of time.
  name: Oystehr Practitioner Role API
  phrasing_intents:
  - id: getPractitionerRole
    intent: Search practitioner roles
    question: Which practitioners hold a given role at an organization?
  - id: postPractitionerRole
    intent: Record a practitioner's roles and locations
    question: How do I record a doctor's roles and specialties at an organization?
  - id: postPractitionerRoleSearch
    intent: Search practitioner roles by filters
    question: Which doctors can provide a given service at one of our locations?
  - id: getPractitionerRoleByIdentifier
    intent: Get a practitioner role by identifier
    question: How do I look up one practitioner role by its identifier?
  - id: putPractitionerRoleByIdentifier
    intent: Replace a practitioner role
    question: How do I replace a practitioner role record with a full PractitionerRole object?
  - id: patchPractitionerRoleByIdentifier
    intent: Patch a practitioner role
    question: Can I change just one field of a practitioner role with a JSON patch?
  - id: deletePractitionerRoleByIdentifier
    intent: Delete a practitioner role by identifier
    question: How do I delete a practitioner role record?
  - id: getPractitionerRoleByIdentifierHistory
    intent: List a practitioner role's history
    question: How do I see the change history of a practitioner role?
  phrasing_ops: 9
  slug: oystehr-practitioner-role-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: An action that is or was performed on or for a patient. This can be a physical intervention like an operation, or less invasive like long term services, counseling, or hypnotherapy.
  name: Oystehr Procedure API
  phrasing_intents:
  - id: getProcedure
    intent: Search procedures
    question: Which procedures were performed on a patient?
  - id: postProcedure
    intent: Record a procedure performed on a patient
    question: How do I document an operation or therapy performed on a patient?
  - id: postProcedureSearch
    intent: Search procedures with a POST body
    question: Can I search procedures with a POST body?
  - id: getProcedureByIdentifier
    intent: Get a procedure by identifier
    question: How do I look up a procedure by its identifier?
  - id: putProcedureByIdentifier
    intent: Replace a procedure by identifier
    question: How do I overwrite a procedure's full record?
  - id: patchProcedureByIdentifier
    intent: Patch a procedure by identifier
    question: Can I partially update a procedure by its identifier?
  - id: deleteProcedureByIdentifier
    intent: Delete a procedure by identifier
    question: How do I delete a procedure by its identifier?
  - id: getProcedureByIdentifierHistory
    intent: Get a procedure's version history
    question: How do I see the version history of a procedure?
  phrasing_ops: 9
  slug: oystehr-procedure-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Project API from Oystehr, for project.
  name: Oystehr Project API
  phrasing_intents:
  - id: getProject
    intent: Get a project's settings
    question: What are the settings of my Oystehr project?
  - id: patchProject
    intent: Update a project's settings
    question: How do I turn off self-signup for my project?
  phrasing_ops: 2
  slug: oystehr-project-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Provenance of a resource is a record that describes entities and processes involved in producing and delivering or otherwise influencing that resource. Provenance provides a critical foundation for as
  name: Oystehr Provenance API
  phrasing_intents:
  - id: getProvenance
    intent: Search provenance records
    question: Who signed a FHIR resource and when?
  - id: postProvenance
    intent: Create a provenance record
    question: How do I record who created a FHIR resource?
  - id: postProvenanceSearch
    intent: Search provenance records with a POST body
    question: Can I search provenance with a POST body?
  - id: getProvenanceByIdentifier
    intent: Get a provenance record
    question: What does a specific provenance record say?
  - id: putProvenanceByIdentifier
    intent: Replace a provenance record
    question: How do I overwrite a provenance record entirely?
  - id: patchProvenanceByIdentifier
    intent: Patch a provenance record
    question: Can I change just one field of a provenance record?
  - id: deleteProvenanceByIdentifier
    intent: Delete a provenance record
    question: How do I delete a provenance record?
  - id: getProvenanceByIdentifierHistory
    intent: List a provenance record's history
    question: What has changed in a provenance record over time?
  phrasing_ops: 9
  slug: oystehr-provenance-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: 'A structured set of questions intended to guide the collection of answers from end-users. Questionnaires provide detailed control over order, presentation, phraseology and grouping to allow coherent, '
  name: Oystehr Questionnaire API
  phrasing_intents:
  - id: getQuestionnaire
    intent: Search questionnaires
    question: Which questionnaires are published in a given jurisdiction?
  - id: postQuestionnaire
    intent: Create a questionnaire
    question: How do I create a new questionnaire?
  - id: postQuestionnaireSearch
    intent: Search questionnaires with a POST body
    question: Can I search questionnaires with a POST body?
  - id: getQuestionnaireByIdentifier
    intent: Get a questionnaire by identifier
    question: How do I fetch one questionnaire by its identifier?
  - id: putQuestionnaireByIdentifier
    intent: Replace a questionnaire
    question: How do I replace an existing questionnaire?
  - id: patchQuestionnaireByIdentifier
    intent: Patch a questionnaire
    question: Can I change just one field of a questionnaire?
  - id: deleteQuestionnaireByIdentifier
    intent: Delete a questionnaire
    question: How do I delete a questionnaire?
  - id: getQuestionnaireByIdentifierHistory
    intent: List a questionnaire's history
    question: How do I see the change history of a questionnaire?
  phrasing_ops: 9
  slug: oystehr-questionnaire-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A structured set of questions and their answers. The questions are ordered and grouped into coherent subsets, corresponding to the structure of the grouping of the questionnaire being responded to.
  name: Oystehr Questionnaire Response API
  phrasing_intents:
  - id: getQuestionnaireResponse
    intent: Search questionnaire responses
    question: How do I find questionnaire responses for a patient?
  - id: postQuestionnaireResponse
    intent: Create a questionnaire response
    question: How do I submit a completed questionnaire as a questionnaire response?
  - id: postQuestionnaireResponseSearch
    intent: Search questionnaire responses with a POST body
    question: Can I send a questionnaire response search as a POST body?
  - id: getQuestionnaireResponseByIdentifier
    intent: Get a questionnaire response by identifier
    question: How do I fetch one questionnaire response by its identifier?
  - id: putQuestionnaireResponseByIdentifier
    intent: Replace a questionnaire response
    question: How do I overwrite a questionnaire response entirely?
  - id: patchQuestionnaireResponseByIdentifier
    intent: Patch a questionnaire response
    question: How do I partially update a questionnaire response?
  - id: deleteQuestionnaireResponseByIdentifier
    intent: Delete a questionnaire response
    question: How do I delete a questionnaire response?
  - id: getQuestionnaireResponseByIdentifierHistory
    intent: List a questionnaire response's history
    question: How do I see the change history of a questionnaire response?
  phrasing_ops: 9
  slug: oystehr-questionnaireresponse-api
- baseURL: https://rcm-api.zapehr.com/v1
  baseurl_source: declared
  description: The RCM API from Oystehr, for rcm.
  name: Oystehr RCM API
  phrasing_intents:
  - id: postClaimByClaimIdStatus
    intent: Set a claim's status
    question: How do I mark a claim as paid or rejected?
  - id: postClaimByClaimIdSubmit
    intent: Submit a claim to a payer
    question: How do I send a claim to a payer for payment?
  - id: postClaimByClaimIdX12
    intent: Get a claim in X12 format
    question: How do I get a claim as an X12 file for the payer?
  - id: postEligibilityCheck
    intent: Check insurance eligibility
    question: How do I check a patient's insurance coverage before billing?
  - id: getPayer
    intent: Search payers
    question: Which payers are set up in revenue cycle management?
  - id: getPayerById
    intent: Get a payer
    question: What are the details of one payer?
  - id: postProcessEra
    intent: Process an ERA
    question: How do I process an EDI 835 ERA for payment?
  phrasing_ops: 7
  slug: oystehr-rcm-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Regulatory approval, clearance or licencing related to a regulated product, treatment, facility or activity that is cited in a guidance, regulation, rule or legislative act. An example is Market Autho
  name: Oystehr Regulated Authorization API
  phrasing_intents:
  - id: getRegulatedAuthorization
    intent: Search regulated authorizations
    question: Which market authorizations for a medicinal product exist in a given region?
  - id: postRegulatedAuthorization
    intent: Create a regulated authorization
    question: How do I record a new market authorization for a medicinal product?
  - id: postRegulatedAuthorizationSearch
    intent: Search regulated authorizations with a POST body
    question: Can I send a complex regulated authorization search as a POST body?
  - id: getRegulatedAuthorizationByIdentifier
    intent: Get a regulated authorization by identifier
    question: What are the details of one regulated authorization?
  - id: putRegulatedAuthorizationByIdentifier
    intent: Replace a regulated authorization
    question: How do I fully replace an existing regulated authorization?
  - id: patchRegulatedAuthorizationByIdentifier
    intent: Patch a regulated authorization
    question: Can I change just the status of a regulated authorization?
  - id: deleteRegulatedAuthorizationByIdentifier
    intent: Delete a regulated authorization
    question: How do I remove a regulated authorization?
  - id: getRegulatedAuthorizationByIdentifierHistory
    intent: List a regulated authorization's history
    question: Which versions has a regulated authorization had?
  phrasing_ops: 9
  slug: oystehr-regulatedauthorization-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Information about a person that is involved in the care for a patient, but who is not the target of healthcare, nor has a formal responsibility in the care process.
  name: Oystehr Related Person API
  phrasing_intents:
  - id: getRelatedPerson
    intent: Search related persons
    question: How do I find a patient's family member or caregiver who isn't a formal care provider?
  - id: postRelatedPerson
    intent: Create a related person
    question: How do I register a family member involved in a patient's care?
  - id: postRelatedPersonSearch
    intent: Search related persons
    question: How do I find a related person by phone number?
  - id: getRelatedPersonByIdentifier
    intent: Get a related person
    question: How do I look up one related person by identifier?
  - id: putRelatedPersonByIdentifier
    intent: Replace a related person
    question: How do I overwrite a related person record completely?
  - id: patchRelatedPersonByIdentifier
    intent: Update a related person
    question: How do I change the relationship of a related person?
  - id: deleteRelatedPersonByIdentifier
    intent: Delete a related person
    question: How do I remove a related person from a patient's record?
  - id: getRelatedPersonByIdentifierHistory
    intent: List a related person's history
    question: How do I see the change history of a related person record?
  phrasing_ops: 9
  slug: oystehr-relatedperson-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A group of related requests that can be used to capture intended activities that have inter-dependencies such as "give this medication after that one".
  name: Oystehr Request Group API
  phrasing_intents:
  - id: getRequestGroup
    intent: Search RequestGroups
    question: How do I find RequestGroups for a patient?
  - id: postRequestGroup
    intent: Create a request group
    question: How do I capture a sequence of related care activities in FHIR?
  - id: postRequestGroupSearch
    intent: Search RequestGroups with a POST body
    question: How do I search RequestGroups with a POST body?
  - id: getRequestGroupByIdentifier
    intent: Get a RequestGroup
    question: Where can I read a RequestGroup by its identifier?
  - id: putRequestGroupByIdentifier
    intent: Replace a RequestGroup
    question: How do I replace a RequestGroup's full definition?
  - id: patchRequestGroupByIdentifier
    intent: Patch a RequestGroup
    question: How do I change the status of a RequestGroup?
  - id: deleteRequestGroupByIdentifier
    intent: Delete a RequestGroup
    question: How do I delete a RequestGroup?
  - id: getRequestGroupByIdentifierHistory
    intent: List a RequestGroup's version history
    question: How do I see the version history of a RequestGroup?
  phrasing_ops: 9
  slug: oystehr-requestgroup-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: 'The ResearchDefinition resource describes the conditional state (population and any exposures being compared within the population) and outcome (if specified) that the knowledge (evidence, assertion, '
  name: Oystehr Research Definition API
  phrasing_intents:
  - id: getResearchDefinition
    intent: Search research definitions
    question: How do I find research definitions published in a given year?
  - id: postResearchDefinition
    intent: Create a research definition
    question: How do I create a new research definition for a study?
  - id: postResearchDefinitionSearch
    intent: Search research definitions with a POST body
    question: Can I send a search body to find research definitions?
  - id: getResearchDefinitionByIdentifier
    intent: Get a research definition by identifier
    question: How do I read one research definition by its identifier?
  - id: putResearchDefinitionByIdentifier
    intent: Replace a research definition
    question: How do I fully replace a research definition's content?
  - id: patchResearchDefinitionByIdentifier
    intent: Patch a research definition
    question: How do I change just the status of a research definition?
  - id: deleteResearchDefinitionByIdentifier
    intent: Delete a research definition
    question: How do I delete a research definition?
  - id: getResearchDefinitionByIdentifierHistory
    intent: List a research definition's history
    question: How do I see the change history of a research definition?
  phrasing_ops: 9
  slug: oystehr-researchdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The ResearchElementDefinition resource describes a "PICO" element that knowledge (evidence, assertion, recommendation) is about.
  name: Oystehr Research Element Definition API
  phrasing_intents:
  - id: getResearchElementDefinition
    intent: Search research element definitions
    question: Can I find research element definitions by publisher or jurisdiction?
  - id: postResearchElementDefinition
    intent: Create a ResearchElementDefinition
    question: How do I define a PICO element for a research study?
  - id: postResearchElementDefinitionSearch
    intent: Search ResearchElementDefinitions
    question: Which ResearchElementDefinition matches a given URL or identifier?
  - id: getResearchElementDefinitionByIdentifier
    intent: Get a research element definition
    question: Can I fetch one research element definition by its identifier?
  - id: putResearchElementDefinitionByIdentifier
    intent: Replace a ResearchElementDefinition
    question: How do I overwrite a ResearchElementDefinition by its identifier?
  - id: patchResearchElementDefinitionByIdentifier
    intent: Patch a ResearchElementDefinition
    question: Can I change just the status of a ResearchElementDefinition without resending it?
  - id: deleteResearchElementDefinitionByIdentifier
    intent: Delete a research element definition
    question: Can I delete a research element definition by identifier?
  - id: getResearchElementDefinitionByIdentifierHistory
    intent: List a research element definition's history
    question: Can I see the change history of a research element definition?
  phrasing_ops: 9
  slug: oystehr-researchelementdefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A process where a researcher or organization plans and then executes a series of steps intended to increase the field of healthcare-related knowledge. This includes studies of safety, efficacy, compar
  name: Oystehr Research Study API
  phrasing_intents:
  - id: getResearchStudy
    intent: Search research studies
    question: Which clinical trials are studying a particular drug or device?
  - id: postResearchStudy
    intent: Create a research study
    question: How do I register a new clinical trial?
  - id: postResearchStudySearch
    intent: Search research studies with a POST body
    question: Can I search research studies with a complex body filter?
  - id: getResearchStudyByIdentifier
    intent: Get a research study
    question: How do I look up one research study by its identifier?
  - id: putResearchStudyByIdentifier
    intent: Replace a research study
    question: How do I fully replace a research study record?
  - id: patchResearchStudyByIdentifier
    intent: Patch a research study
    question: Can I change just the status of a research study?
  - id: deleteResearchStudyByIdentifier
    intent: Delete a research study
    question: How do I delete a research study?
  - id: getResearchStudyByIdentifierHistory
    intent: List a research study's history
    question: How do I see the change history of a research study?
  phrasing_ops: 9
  slug: oystehr-researchstudy-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A physical entity which is the primary unit of operational and/or administrative interest in a study.
  name: Oystehr Research Subject API
  phrasing_intents:
  - id: getResearchSubject
    intent: Search research subjects in a study
    question: Which patients are enrolled in a particular research study?
  - id: postResearchSubject
    intent: Create a research subject for a study
    question: How do I enroll a person as a new research subject in a study?
  - id: postResearchSubjectSearch
    intent: Search research subjects with a POST body
    question: Can I search research subjects using a POST body with filters?
  - id: getResearchSubjectByIdentifier
    intent: Get a research subject by identifier
    question: How do I look up one research subject by its identifier?
  - id: putResearchSubjectByIdentifier
    intent: Replace a research subject
    question: How do I overwrite a research subject record entirely?
  - id: patchResearchSubjectByIdentifier
    intent: Patch a research subject
    question: Can I change just the status of a research subject?
  - id: deleteResearchSubjectByIdentifier
    intent: Delete a research subject
    question: How do I remove a research subject from a study?
  - id: getResearchSubjectByIdentifierHistory
    intent: List a research subject's history
    question: What changes have been made to a research subject over time?
  phrasing_ops: 9
  slug: oystehr-researchsubject-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: An assessment of the likely outcome(s) for a patient or other subject as well as the likelihood of each outcome.
  name: Oystehr Risk Assessment API
  slug: oystehr-risk-assessment-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Roles API from Oystehr, for roles.
  name: Oystehr Roles API
  phrasing_intents:
  - id: postIamRole
    intent: Create an IAM role
    question: How do I create a new role for developers and users?
  - id: getIamRole
    intent: List all IAM roles
    question: Which roles are defined in my project?
  - id: getIamRoleByRoleId
    intent: Get an IAM role
    question: What does a specific role allow?
  - id: patchIamRoleByRoleId
    intent: Update an IAM role
    question: Can I rename a role?
  - id: deleteIamRoleByRoleId
    intent: Delete an IAM role
    question: How do I delete a role?
  phrasing_ops: 5
  slug: oystehr-roles-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A container for slots of time that may be available for booking appointments.
  name: Oystehr Schedule API
  phrasing_intents:
  - id: getSchedule
    intent: Search appointment schedules
    question: Which schedules are available for booking appointments?
  - id: postSchedule
    intent: Create a care provider schedule
    question: How do I set up a provider's availability schedule?
  - id: postScheduleSearch
    intent: Search schedules with a POST body
    question: Can I search schedules using a POST body?
  - id: getScheduleByIdentifier
    intent: Get an appointment schedule
    question: How do I read one schedule by its identifier?
  - id: putScheduleByIdentifier
    intent: Replace an appointment schedule
    question: How do I overwrite a schedule's full definition?
  - id: patchScheduleByIdentifier
    intent: Patch an appointment schedule
    question: Can I change just the active status of a schedule?
  - id: deleteScheduleByIdentifier
    intent: Delete an appointment schedule
    question: How do I delete a schedule?
  - id: getScheduleByIdentifierHistory
    intent: Get a schedule's version history
    question: What has changed in a schedule over time?
  phrasing_ops: 9
  slug: oystehr-schedule-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A search parameter that defines a named search item that can be used to search/filter on a resource.
  name: Oystehr Search Parameter API
  phrasing_intents:
  - id: getSearchParameter
    intent: List search parameters
    question: Which search parameters are defined for a resource type?
  - id: postSearchParameter
    intent: Create a custom search parameter
    question: How do I define a new search parameter to filter patients by a custom field?
  - id: postSearchParameterSearch
    intent: Search search parameters
    question: Can I search search parameters by name?
  - id: getSearchParameterByIdentifier
    intent: Get a search parameter
    question: What is the definition of a specific search parameter?
  - id: putSearchParameterByIdentifier
    intent: Replace a search parameter
    question: How do I fully replace an existing search parameter?
  - id: patchSearchParameterByIdentifier
    intent: Update a search parameter
    question: Can I change the status of an existing search parameter?
  - id: deleteSearchParameterByIdentifier
    intent: Delete a search parameter
    question: How do I remove a search parameter?
  - id: getSearchParameterByIdentifierHistory
    intent: List a search parameter's history
    question: What changes have been made to a search parameter over time?
  phrasing_ops: 9
  slug: oystehr-search-parameter-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Secrets API from Oystehr, for secrets.
  name: Oystehr Secrets API
  phrasing_intents:
  - id: postSecret
    intent: Create or update a project secret
    question: How do I store a new API key as a secret?
  - id: getSecret
    intent: List all project secrets
    question: Which secrets are defined in my project?
  - id: getSecretByName
    intent: Get a project secret
    question: What value is stored for a given secret name?
  - id: deleteSecretByName
    intent: Delete a project secret
    question: How do I remove a secret from my project?
  phrasing_ops: 4
  slug: oystehr-secrets-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.
  name: Oystehr Service Request API
  phrasing_intents:
  - id: getServiceRequest
    intent: Search service requests
    question: Which diagnostic investigations or treatments have been ordered for a patient?
  - id: postServiceRequest
    intent: Create a care service order
    question: How do I order an investigation or treatment for a patient?
  - id: postServiceRequestSearch
    intent: Search service requests with a POST body
    question: Can I search service requests with a JSON search body instead of query parameters?
  - id: getServiceRequestByIdentifier
    intent: Get a service request by identifier
    question: How do I fetch one service request when I know its identifier?
  - id: putServiceRequestByIdentifier
    intent: Replace a service request
    question: How do I fully replace a service request's contents?
  - id: patchServiceRequestByIdentifier
    intent: Partially update a service request
    question: How do I change just one field on an existing service request without resending the whole thing?
  - id: deleteServiceRequestByIdentifier
    intent: Delete a service request
    question: How do I delete a service request?
  - id: getServiceRequestByIdentifierHistory
    intent: List a service request's version history
    question: What changes have been made to a service request over time?
  phrasing_ops: 9
  slug: oystehr-servicerequest-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A slot of time on a schedule that may be available for booking appointments.
  name: Oystehr Slot API
  phrasing_intents:
  - id: getSlot
    intent: Search appointment slots
    question: Which appointment slots are available on a schedule?
  - id: postSlot
    intent: Create an appointment slot
    question: How do I add a new appointment slot to a schedule?
  - id: postSlotSearch
    intent: Search slots with a POST body
    question: Can I send a search body to find appointment slots?
  - id: getSlotByIdentifier
    intent: Get an appointment slot
    question: How do I look up one appointment slot by its identifier?
  - id: putSlotByIdentifier
    intent: Replace an appointment slot
    question: How do I overwrite an appointment slot's details?
  - id: patchSlotByIdentifier
    intent: Update a time slot
    question: How do I change a time slot's status to busy?
  - id: deleteSlotByIdentifier
    intent: Delete an appointment slot
    question: How do I remove an appointment slot?
  - id: getSlotByIdentifierHistory
    intent: List a slot's history
    question: How do I see the change history of an appointment slot?
  phrasing_ops: 9
  slug: oystehr-slot-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A sample to be used for analysis.
  name: Oystehr Specimen API
  phrasing_intents:
  - id: getSpecimen
    intent: Search specimens
    question: Which specimens were collected from a particular body site?
  - id: postSpecimen
    intent: Create a specimen object
    question: How do I create a specimen resource for lab analysis?
  - id: postSpecimenSearch
    intent: Search specimens with a POST body
    question: Can I send specimen search criteria in a JSON body?
  - id: getSpecimenByIdentifier
    intent: Get a specimen by identifier
    question: How do I look up one specimen by its identifier?
  - id: putSpecimenByIdentifier
    intent: Replace a specimen
    question: How do I overwrite a specimen record?
  - id: patchSpecimenByIdentifier
    intent: Patch a specimen
    question: Can I change just one field on a specimen?
  - id: deleteSpecimenByIdentifier
    intent: Delete a specimen
    question: How do I delete a specimen?
  - id: getSpecimenByIdentifierHistory
    intent: List a specimen's change history
    question: What changes have been made to a specimen over time?
  phrasing_ops: 9
  slug: oystehr-specimen-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A kind of specimen with associated set of requirements.
  name: Oystehr Specimen Definition API
  phrasing_intents:
  - id: getSpecimenDefinition
    intent: Search specimen definitions
    question: What specimen types does a lab need to collect, like blood or urine?
  - id: postSpecimenDefinition
    intent: Create a specimen definition
    question: How do I define a new specimen type with its collection requirements?
  - id: postSpecimenDefinitionSearch
    intent: Search specimen definitions with a POST body
    question: Can I POST a search body to find specimen definitions?
  - id: getSpecimenDefinitionByIdentifier
    intent: Get a specimen definition
    question: What container and requirements does a specimen definition have?
  - id: putSpecimenDefinitionByIdentifier
    intent: Replace a specimen definition
    question: How do I overwrite a specimen definition entirely?
  - id: patchSpecimenDefinitionByIdentifier
    intent: Patch a specimen definition
    question: Can I change just the container of a specimen definition?
  - id: deleteSpecimenDefinitionByIdentifier
    intent: Delete a specimen definition
    question: How do I delete a specimen definition?
  - id: getSpecimenDefinitionByIdentifierHistory
    intent: List a specimen definition's history
    question: What changes have been made to a specimen definition?
  phrasing_ops: 9
  slug: oystehr-specimendefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A definition of a FHIR structure. This resource is used to describe the underlying resources, data types defined in FHIR, and also for describing extensions and constraints on resources and data types
  name: Oystehr Structure Definition API
  phrasing_intents:
  - id: getStructureDefinition
    intent: Search FHIR structure definitions
    question: How do I find the FHIR structure definition for a data type like Patient or Observation?
  - id: postStructureDefinition
    intent: Create a FHIR structure definition
    question: How do I define a new FHIR structure definition for a custom resource?
  - id: postStructureDefinitionSearch
    intent: Search structure definitions with a request body
    question: Can I search structure definitions with a full request body instead of query parameters?
  - id: getStructureDefinitionByIdentifier
    intent: Get a structure definition by identifier
    question: How do I read one FHIR structure definition by its identifier?
  - id: putStructureDefinitionByIdentifier
    intent: Replace a structure definition
    question: How do I overwrite a structure definition with a new definition?
  - id: patchStructureDefinitionByIdentifier
    intent: Patch a structure definition
    question: How do I change just one field of a structure definition?
  - id: deleteStructureDefinitionByIdentifier
    intent: Delete a structure definition
    question: How do I delete a FHIR structure definition?
  - id: getStructureDefinitionByIdentifierHistory
    intent: List a structure definition's history
    question: How do I see the change history of a structure definition?
  phrasing_ops: 9
  slug: oystehr-structuredefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A Map of relationships between 2 structures that can be used to transform data.
  name: Oystehr Structure Map API
  phrasing_intents:
  - id: getStructureMap
    intent: Search structure maps
    question: Which FHIR structure maps exist for transforming data between two models?
  - id: postStructureMap
    intent: Create a structure map
    question: How do I create a new FHIR structure map for data transformation?
  - id: postStructureMapSearch
    intent: Search structure maps with a body
    question: Can I search structure maps with a JSON body instead of query parameters?
  - id: getStructureMapByIdentifier
    intent: Get a structure map
    question: How do I fetch one FHIR structure map by its identifier?
  - id: putStructureMapByIdentifier
    intent: Replace a structure map
    question: How do I overwrite an existing structure map?
  - id: patchStructureMapByIdentifier
    intent: Patch a structure map
    question: How do I change just the status of a structure map?
  - id: deleteStructureMapByIdentifier
    intent: Delete a structure map
    question: How do I delete a FHIR structure map?
  - id: getStructureMapByIdentifierHistory
    intent: List a structure map's history
    question: What changes have been made to a structure map over time?
  phrasing_ops: 9
  slug: oystehr-structuremap-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The subscription resource is used to define a push-based subscription from a server to another system. Once a subscription is registered with the server, the server checks every resource that is creat
  name: Oystehr Subscription API
  phrasing_intents:
  - id: getSubscription
    intent: List push subscriptions
    question: Which FHIR push subscriptions are registered on the server?
  - id: postSubscription
    intent: Create a push-based FHIR subscription
    question: How do I receive FHIR resource notifications in real time?
  - id: postSubscriptionSearch
    intent: Search subscriptions with a POST body
    question: Can I search subscriptions with a POST body instead of query parameters?
  - id: getSubscriptionByIdentifier
    intent: Get a subscription by identifier
    question: How do I read one subscription by its identifier?
  - id: putSubscriptionByIdentifier
    intent: Replace a subscription
    question: How do I fully replace a subscription's definition?
  - id: patchSubscriptionByIdentifier
    intent: Patch a FHIR subscription by identifier
    question: Can I update an existing FHIR subscription without resending the whole resource?
  - id: deleteSubscriptionByIdentifier
    intent: Delete a subscription
    question: How do I stop a push subscription?
  - id: getSubscriptionByIdentifierHistory
    intent: List a subscription's history
    question: How do I see the change history of a subscription?
  phrasing_ops: 9
  slug: oystehr-subscription-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The SubscriptionStatus resource describes the state of a Subscription during notifications.
  name: Oystehr Subscription Status API
  phrasing_intents:
  - id: getSubscriptionStatus
    intent: Search SubscriptionStatus resources
    question: How do I find the status of a subscription's notifications?
  - id: postSubscriptionStatus
    intent: Create a SubscriptionStatus resource
    question: How do I record the state of a subscription during notifications?
  - id: postSubscriptionStatusSearch
    intent: Search SubscriptionStatus resources with a POST body
    question: Can I search SubscriptionStatus resources using a POST search body?
  - id: getSubscriptionStatusByIdentifier
    intent: Get a SubscriptionStatus resource
    question: How do I read one subscription status entry by identifier?
  - id: putSubscriptionStatusByIdentifier
    intent: Replace a SubscriptionStatus resource
    question: How do I fully replace a subscription status entry?
  - id: patchSubscriptionStatusByIdentifier
    intent: Patch a SubscriptionStatus resource
    question: How do I change just the status of a subscription status entry?
  - id: deleteSubscriptionStatusByIdentifier
    intent: Delete a SubscriptionStatus resource
    question: How do I remove a subscription status entry?
  - id: getSubscriptionStatusByIdentifierHistory
    intent: Get the history of a SubscriptionStatus resource
    question: How do I see the change history of a subscription status entry?
  phrasing_ops: 9
  slug: oystehr-subscriptionstatus-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Describes a stream of resource state changes identified by trigger criteria and annotated with labels useful to filter projections from this topic.
  name: Oystehr Subscription Topic API
  phrasing_intents:
  - id: getSubscriptionTopic
    intent: Search subscription topics
    question: Which subscription topics exist for a given resource type?
  - id: postSubscriptionTopic
    intent: Create a SubscriptionTopic
    question: How do I create a stream of FHIR resource state changes for a subscription?
  - id: postSubscriptionTopicSearch
    intent: Search subscription topics with a POST body
    question: Can I search subscription topics using a POST body?
  - id: getSubscriptionTopicByIdentifier
    intent: Get a subscription topic by identifier
    question: How do I read one subscription topic by its identifier?
  - id: putSubscriptionTopicByIdentifier
    intent: Replace a subscription topic
    question: How do I fully replace a subscription topic?
  - id: patchSubscriptionTopicByIdentifier
    intent: Update a SubscriptionTopic
    question: Can I change the trigger criteria of an existing SubscriptionTopic?
  - id: deleteSubscriptionTopicByIdentifier
    intent: Delete a subscription topic
    question: How do I delete a subscription topic?
  - id: getSubscriptionTopicByIdentifierHistory
    intent: List a subscription topic's history
    question: How do I see the history of a subscription topic?
  phrasing_ops: 9
  slug: oystehr-subscriptiontopic-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A homogeneous material with a definite composition.
  name: Oystehr Substance API
  phrasing_intents:
  - id: getSubstance
    intent: Search substances
    question: How do I find a substance by its code or container identifier?
  - id: postSubstance
    intent: Create a FHIR Substance
    question: How do I record a substance like venom as a FHIR Substance?
  - id: postSubstanceSearch
    intent: Search substances with a POST body
    question: Can I send a substance search as a POST body?
  - id: getSubstanceByIdentifier
    intent: Get a substance by identifier
    question: How do I look up one substance by its identifier?
  - id: putSubstanceByIdentifier
    intent: Replace a substance
    question: How do I overwrite a substance record?
  - id: patchSubstanceByIdentifier
    intent: Patch a substance
    question: How do I change just one field on a substance?
  - id: deleteSubstanceByIdentifier
    intent: Delete a substance
    question: How do I delete a substance?
  - id: getSubstanceByIdentifierHistory
    intent: Get a substance's change history
    question: How do I see the change history of a substance?
  phrasing_ops: 9
  slug: oystehr-substance-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: The detailed description of a substance, typically at a level beyond what is used for prescribing.
  name: Oystehr Substance Definition API
  phrasing_intents:
  - id: getSubstanceDefinition
    intent: Search substance definitions
    question: How do I look up a substance definition by its code or name?
  - id: postSubstanceDefinition
    intent: Create a substance definition
    question: How do I define a complex substance in FHIR?
  - id: postSubstanceDefinitionSearch
    intent: Search substance definitions with a POST body
    question: Can I send a search body to find substance definitions?
  - id: getSubstanceDefinitionByIdentifier
    intent: Get a substance definition
    question: How do I fetch one substance definition by its identifier?
  - id: putSubstanceDefinitionByIdentifier
    intent: Replace a substance definition
    question: How do I overwrite a substance definition entirely?
  - id: patchSubstanceDefinitionByIdentifier
    intent: Patch a substance definition
    question: How do I change part of a substance definition without resending it?
  - id: deleteSubstanceDefinitionByIdentifier
    intent: Delete a substance definition
    question: How do I delete a substance definition?
  - id: getSubstanceDefinitionByIdentifierHistory
    intent: List a substance definition's history
    question: How do I see the change history of a substance definition?
  phrasing_ops: 9
  slug: oystehr-substancedefinition-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Record of delivery of what is supplied.
  name: Oystehr Supply Delivery API
  phrasing_intents:
  - id: getSupplyDelivery
    intent: Search supply deliveries
    question: How do I find supply deliveries for a patient?
  - id: postSupplyDelivery
    intent: Record a supply delivery
    question: How do I log that a supplied item was delivered?
  - id: postSupplyDeliverySearch
    intent: Search supply deliveries by filters
    question: Which supplies were collected by a particular receiver?
  - id: getSupplyDeliveryByIdentifier
    intent: Get a supply delivery by identifier
    question: How do I look up one supply delivery by its identifier?
  - id: putSupplyDeliveryByIdentifier
    intent: Replace a supply delivery
    question: How do I overwrite a supply delivery record?
  - id: patchSupplyDeliveryByIdentifier
    intent: Update a supply delivery with a JSON patch
    question: Can I change part of a supply delivery without replacing it?
  - id: deleteSupplyDeliveryByIdentifier
    intent: Delete a supply delivery
    question: How do I delete a supply delivery?
  - id: getSupplyDeliveryByIdentifierHistory
    intent: List a supply delivery's history
    question: How do I see the change history of a supply delivery?
  phrasing_ops: 9
  slug: oystehr-supplydelivery-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A record of a request for a medication, substance or device used in the healthcare setting.
  name: Oystehr Supply Request API
  phrasing_intents:
  - id: getSupplyRequest
    intent: Search supply requests
    question: Which supply requests have been made for a patient?
  - id: postSupplyRequest
    intent: Create a supply request
    question: How do I order a supply of medical equipment?
  - id: postSupplyRequestSearch
    intent: Search supply requests with a POST body
    question: Can I search supply requests with a POST body?
  - id: getSupplyRequestByIdentifier
    intent: Get a supply request by identifier
    question: What are the details of a supply request?
  - id: putSupplyRequestByIdentifier
    intent: Replace a supply request
    question: How do I fully replace a supply request?
  - id: patchSupplyRequestByIdentifier
    intent: Patch a supply request
    question: Can I change just the status of a supply request?
  - id: deleteSupplyRequestByIdentifier
    intent: Delete a supply request
    question: Can I delete a supply request?
  - id: getSupplyRequestByIdentifierHistory
    intent: List a supply request's history
    question: What has changed on a supply request over time?
  phrasing_ops: 9
  slug: oystehr-supplyrequest-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A task to be performed.
  name: Oystehr Task API
  phrasing_intents:
  - id: getTask
    intent: Search tasks
    question: How do I find tasks assigned to a particular owner or performer?
  - id: postTask
    intent: Create a new FHIR Task
    question: How do I create a new Task resource in Oystehr?
  - id: postTaskSearch
    intent: Search tasks with a POST body
    question: Can I send a complex task search as a POST body?
  - id: getTaskByIdentifier
    intent: Get a task by identifier
    question: How do I read one task when I know its identifier?
  - id: putTaskByIdentifier
    intent: Replace a task by identifier
    question: How do I fully replace a task record using its identifier?
  - id: patchTaskByIdentifier
    intent: Patch a task by identifier
    question: How do I change just one field on a task without resending it?
  - id: deleteTaskByIdentifier
    intent: Delete a task by identifier
    question: How do I delete a task when I know its identifier?
  - id: getTaskByIdentifierHistory
    intent: Get a task's version history
    question: How do I see every version of a task?
  phrasing_ops: 9
  slug: oystehr-task-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Telemed API from Oystehr, for telemed.
  name: Oystehr Telemed API
  phrasing_intents:
  - id: postTelemedV2Meeting
    intent: Start a telemedicine video meeting
    question: How do I start a video visit with a patient?
  - id: deleteTelemedV2MeetingByEncounterId
    intent: End a telemedicine video meeting
    question: How do I end a video visit early?
  - id: getTelemedV2MeetingByEncounterIdJoin
    intent: Join a telemedicine video meeting
    question: How do I join a video visit as a patient?
  phrasing_ops: 3
  slug: oystehr-telemed-api
- baseURL: https://terminology-api.zapehr.com/v1
  baseurl_source: declared
  description: The Terminology API from Oystehr, for terminology.
  name: Oystehr Terminology API
  phrasing_intents:
  - id: getCptSearch
    intent: Search CPT codes
    question: How do I find a CPT code by its description?
  - id: getHcpcsSearch
    intent: Search HCPCS codes
    question: How do I look up a HCPCS Level II code by its description?
  - id: getIcd10Search
    intent: Search ICD-10-CM diagnosis codes
    question: How do I find an ICD-10-CM diagnosis code by its description?
  phrasing_ops: 3
  slug: oystehr-terminology-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A TerminologyCapabilities resource documents a set of capabilities (behaviors) of a FHIR Terminology Server that may be used as a statement of actual server functionality or a statement of required or
  name: Oystehr Terminology Capabilities API
  phrasing_intents:
  - id: getTerminologyCapabilities
    intent: List terminology server capabilities
    question: Which FHIR terminology servers support a given code system?
  - id: postTerminologyCapabilities
    intent: Create terminology capabilities
    question: How do I register a terminology server's capabilities?
  - id: postTerminologyCapabilitiesSearch
    intent: Search terminology capabilities
    question: Can I search terminology capabilities by publisher?
  - id: getTerminologyCapabilitiesByIdentifier
    intent: Get terminology capabilities
    question: What does a specific terminology capabilities resource say?
  - id: putTerminologyCapabilitiesByIdentifier
    intent: Replace terminology capabilities
    question: How do I overwrite a terminology capabilities resource?
  - id: patchTerminologyCapabilitiesByIdentifier
    intent: Patch terminology capabilities
    question: Can I change just one field of terminology capabilities?
  - id: deleteTerminologyCapabilitiesByIdentifier
    intent: Delete terminology capabilities
    question: Can I delete a terminology capabilities resource?
  - id: getTerminologyCapabilitiesByIdentifierHistory
    intent: List terminology capabilities history
    question: What has changed in a terminology capabilities resource over time?
  phrasing_ops: 9
  slug: oystehr-terminologycapabilities-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A summary of information based on the results of executing a TestScript.
  name: Oystehr Test Report API
  phrasing_intents:
  - id: getTestReport
    intent: Search test execution reports
    question: How do I find test reports that failed or passed?
  - id: postTestReport
    intent: Create a test execution report
    question: How do I record the outcome of a test script run as a test report?
  - id: postTestReportSearch
    intent: Search test reports with a POST body
    question: Can I send a search body to find test reports?
  - id: getTestReportByIdentifier
    intent: Get a test report
    question: How do I read one test report by its identifier?
  - id: putTestReportByIdentifier
    intent: Replace a test report
    question: How do I overwrite a test report with a new one?
  - id: patchTestReportByIdentifier
    intent: Patch a test report
    question: How do I change just the status of a test report?
  - id: deleteTestReportByIdentifier
    intent: Delete a test report
    question: How do I delete a test report?
  - id: getTestReportByIdentifierHistory
    intent: List a test report's history
    question: How do I see the change history of a test report?
  phrasing_ops: 9
  slug: oystehr-testreport-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: A structured set of tests against a FHIR server or client implementation to determine compliance against the FHIR specification.
  name: Oystehr Test Script API
  phrasing_intents:
  - id: getTestScript
    intent: Search FHIR test scripts
    question: Which FHIR test scripts validate a server against the specification?
  - id: postTestScript
    intent: Create a FHIR test script
    question: How do I create a new test script to test a FHIR server?
  - id: postTestScriptSearch
    intent: Search test scripts with a POST body
    question: Can I send a search body to find test scripts?
  - id: getTestScriptByIdentifier
    intent: Get a FHIR test script by identifier
    question: How do I fetch one FHIR test script by its identifier?
  - id: putTestScriptByIdentifier
    intent: Replace a FHIR test script
    question: How do I overwrite a FHIR test script completely?
  - id: patchTestScriptByIdentifier
    intent: Patch a FHIR test script
    question: Can I change just one field of a FHIR test script?
  - id: deleteTestScriptByIdentifier
    intent: Delete a FHIR test script
    question: How do I delete a FHIR test script?
  - id: getTestScriptByIdentifierHistory
    intent: List a FHIR test script's history
    question: How do I see the change history of a FHIR test script?
  phrasing_ops: 9
  slug: oystehr-testscript-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Users API from Oystehr, for users.
  name: Oystehr Users API
  phrasing_intents:
  - id: getUser
    intent: List all users (deprecated)
    question: How do I list every user in my project with the older list-all-users call?
  - id: postUserInvite
    intent: Invite a user to the project
    question: How do I invite a new person to my Oystehr project?
  - id: getUserMe
    intent: Get my own user details
    question: How do I see the user details of the person who is calling the API?
  - id: getUserV2List
    intent: List users with pagination and filtering
    question: How do I list users in my project with pagination and sorting?
  - id: getUserById
    intent: Get a user by ID
    question: How do I look up one user by their ID?
  - id: patchUserById
    intent: Update a user
    question: How do I change a user's email or roles?
  - id: deleteUserById
    intent: Delete a user
    question: How do I remove a user from my project?
  - id: postUserByIdChangePassword
    intent: Change a user's password
    question: How do I reset a user's password?
  phrasing_ops: 10
  slug: oystehr-users-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: 'A ValueSet resource instance specifies a set of codes drawn from one or more code systems, intended for use in a particular context. Value sets link between [[[CodeSystem]]] definitions and their use '
  name: Oystehr Value Set API
  phrasing_intents:
  - id: getValueSet
    intent: Search value sets
    question: Which value sets does a given code belong to?
  - id: postValueSet
    intent: Create a FHIR value set
    question: How do I define a named set of codes for use in orders or observations?
  - id: postValueSetSearch
    intent: Search FHIR value sets
    question: Which FHIR value sets contain a given code?
  - id: getValueSetByIdentifier
    intent: Get a value set by identifier
    question: How do I fetch one value set by its identifier?
  - id: putValueSetByIdentifier
    intent: Replace a value set
    question: How do I overwrite a value set's contents?
  - id: patchValueSetByIdentifier
    intent: Patch a FHIR value set
    question: How do I update a FHIR value set by its identifier?
  - id: deleteValueSetByIdentifier
    intent: Delete a value set
    question: How do I delete a value set?
  - id: getValueSetByIdentifierHistory
    intent: List a value set's history
    question: How do I see the change history of a value set?
  phrasing_ops: 9
  slug: oystehr-valueset-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: Describes validation requirements, source(s), status and dates for one or more elements.
  name: Oystehr Verification Result API
  phrasing_intents:
  - id: getVerificationResult
    intent: Search verification results
    question: How do I find verification results for a specific target resource?
  - id: postVerificationResult
    intent: Create a verification result
    question: How do I record a verification result for a resource?
  - id: postVerificationResultSearch
    intent: Search verification results with a POST body
    question: Can I search verification results using a POST body with a filter?
  - id: getVerificationResultByIdentifier
    intent: Get a verification result
    question: How do I read one verification result by its identifier?
  - id: putVerificationResultByIdentifier
    intent: Replace a verification result
    question: How do I overwrite a verification result completely?
  - id: patchVerificationResultByIdentifier
    intent: Patch a verification result
    question: How do I change just the status of a verification result?
  - id: deleteVerificationResultByIdentifier
    intent: Delete a verification result
    question: How do I delete a verification result?
  - id: getVerificationResultByIdentifierHistory
    intent: List a verification result's history
    question: How do I see the history of a verification result?
  phrasing_ops: 9
  slug: oystehr-verificationresult-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Version API from Oystehr, for version.
  name: Oystehr Version API
  phrasing_intents:
  - id: getVersion
    intent: Get the project API version
    question: Which version of the project API am I using?
  phrasing_ops: 1
  slug: oystehr-version-api
- baseURL: https://fhir-api.zapehr.com/r4b
  baseurl_source: declared
  description: An authorization for the provision of glasses and/or contact lenses to a patient.
  name: Oystehr Vision Prescription API
  phrasing_intents:
  - id: getVisionPrescription
    intent: Search vision prescriptions
    question: Which eye prescriptions have been written for a patient?
  - id: postVisionPrescription
    intent: Create a vision prescription
    question: How do I issue a prescription for glasses or contact lenses?
  - id: postVisionPrescriptionSearch
    intent: Search vision prescriptions with a POST body
    question: Can I search prescriptions with a JSON body instead of query parameters?
  - id: getVisionPrescriptionByIdentifier
    intent: Get a vision prescription by identifier
    question: How do I look up one vision prescription by its identifier?
  - id: putVisionPrescriptionByIdentifier
    intent: Replace a vision prescription
    question: How do I overwrite a whole vision prescription?
  - id: patchVisionPrescriptionByIdentifier
    intent: Patch a vision prescription
    question: Can I change just the status of a vision prescription?
  - id: deleteVisionPrescriptionByIdentifier
    intent: Delete a vision prescription
    question: How do I delete a vision prescription?
  - id: getVisionPrescriptionByIdentifierHistory
    intent: List a vision prescription's version history
    question: What has changed in a vision prescription over time?
  phrasing_ops: 9
  slug: oystehr-visionprescription-api
- baseURL: https://project-api.zapehr.com/v1
  baseurl_source: declared
  description: The Z3 API from Oystehr, for z3.
  name: Oystehr Z3 API
  phrasing_intents:
  - id: getZ3
    intent: List Z3 buckets
    question: Which Z3 buckets exist in my account?
  - id: putZ3ByBucketName
    intent: Create a Z3 bucket
    question: How do I create a new file storage bucket?
  - id: deleteZ3ByBucketName
    intent: Delete a Z3 bucket
    question: How do I delete a Z3 bucket?
  - id: deleteZ3ByBucketNameObjects
    intent: Empty a Z3 bucket
    question: How do I empty all objects out of a Z3 bucket?
  - id: getZ3ByBucketNameByObjectPath+
    intent: List objects in a Z3 bucket
    question: What files are in a Z3 bucket at a given path?
  - id: deleteZ3ByBucketNameByObjectPath+
    intent: Delete a Z3 object
    question: How do I delete a file from a Z3 bucket?
  - id: postZ3ByBucketNameByObjectPath+
    intent: Get an upload or download link for a Z3 object
    question: How do I get a link to upload or download a file in a Z3 bucket?
  phrasing_ops: 7
  slug: oystehr-z3-api
- baseURL: https://zambda-api.zapehr.com/v1
  baseurl_source: declared
  description: The Zambda Functions API from Oystehr, for zambda functions.
  name: Oystehr Zambda Functions API
  phrasing_intents:
  - id: postZambda
    intent: Create a Zambda Function
    question: How do I create a function that runs on a schedule?
  - id: getZambda
    intent: List all Zambda Functions
    question: Which Zambda Functions exist in my project?
  - id: getZambdaById
    intent: Get a Zambda Function
    question: What runtime and timeout does one of my Zambda Functions have?
  - id: deleteZambdaById
    intent: Delete a Zambda Function
    question: How do I delete a Zambda Function I no longer use?
  - id: patchZambdaById
    intent: Update a Zambda Function
    question: How do I change the schedule of an existing Zambda Function?
  - id: postZambdaByIdExecute
    intent: Execute a Zambda Function
    question: How do I run a Zambda Function that requires authentication?
  - id: postZambdaByIdExecutePublic
    intent: Execute a public Zambda Function
    question: How do I call a Zambda Function that has an open HTTP trigger?
  - id: postZambdaByIdLogStream
    intent: Get a Zambda Function's log streams
    question: What log streams exist for a Zambda Function?
  phrasing_ops: 12
  slug: oystehr-zambda-functions-api
artifact_total: 171
common:
- group: other
  href: https://artifacts.apis.io/oystehr/capabilities/oystehr-capability-edges.yml
  title: Oystehr Business Capability Map
  type: CapabilityMap
  url: capabilities/oystehr-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/oystehr/rules/oystehr-rules.yml
  title: ''
  type: Spectral
  url: rules/oystehr-rules.yml
- group: design
  href: https://artifacts.apis.io/oystehr/json-ld/oystehr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oystehr-context.jsonld
- group: design
  href: https://artifacts.apis.io/oystehr/vocabulary/oystehr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oystehr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oystehr/data-model/oystehr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oystehr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/oystehr/changelog/oystehr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oystehr-changelog.yml
- group: auth
  href: https://artifacts.apis.io/oystehr/authentication/oystehr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oystehr-authentication.yml
- group: design
  href: https://artifacts.apis.io/oystehr/conformance/oystehr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oystehr-conformance.yml
- group: other
  href: https://artifacts.apis.io/oystehr/hosts/oystehr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oystehr-hosts.yml
- group: other
  href: https://artifacts.apis.io/oystehr/vendors/oystehr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oystehr-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oystehr.com/ottehr/setup/introduction/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oystehr.com/
- group: auth
  href: https://artifacts.apis.io/oystehr/security/oystehr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oystehr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oystehr.com/
created: '2026-10-27'
description: Oystehr provides a developer‑first, headless electronic health record (EHR) platform that is ONC certified. It offers a comprehensive set of APIs and infrastructure enabling developers to build next‑generation health‑tech applications, including telehealth, messaging, eRx, insurance validation, and claims submission, all at a fraction of traditional costs.
json_schemas:
- name: GetR4ExportJobIdResponse
  property_count: 3
  slug: oystehr-get-r4-export-job-id-response
- name: GetR4GroupIdExportResponse
  property_count: 3
  slug: oystehr-get-r4-group-id-export-response
- name: GetR4Practitioner2419A78E4C0A411DB9E290Dc081F5EfaResponse
  property_count: 2
  slug: oystehr-get-r4-practitioner2419-a78-e4-c0-a411-db9-e290-dc081-f5-efa-response
- name: GetRestSearchCurrentResponse
  property_count: 2
  slug: oystehr-get-rest-search-current-response
- name: PatchV1ZambdaZambdaidRequest
  property_count: 1
  slug: oystehr-patch-v1-zambda-zambdaid-request
- name: PostV1ZambdaYourZambdaIdExecuteResponse
  property_count: 2
  slug: oystehr-post-v1-zambda-your-zambda-id-execute-response
jsonld:
- class_count: 7
  name: Oystehr Context
  property_count: 8
  slug: oystehr-context
layout: provider
modified: '2026-10-27'
name: Oystehr
nav: Providers
network: true
overview: 'Oystehr publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 159 APIs, including Account API, Activity Definition API, and 157 more. Tagged areas include Company, Health Tech, and Electronic Health Records.


  The Oystehr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oystehr''s developer surface includes changelog, authentication, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Oystehr API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: oystehr-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.85
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 159
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oystehr/oystehr-2026-11-03T140834.png
security:
- kind: authentication
  name: Oystehr Authentication
  slug: oystehr-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Oystehr Domain Security
  slug: oystehr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: sample-skill
  slug: oystehr-sample-skill
  url: https://artifacts.apis.io/oystehr/skills/oystehr-sample-skill.md
slug: oystehr
tags:
- Company
- Health Tech
- Electronic Health Records
website: https://oystehr.com/
---
