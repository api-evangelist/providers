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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bound
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 252
  human_in_the_loop: 11
  name: PagoPA Agentic Access
  operation_count: 480
  slug: pagopa-agentic-access
  summary_line: 480 operations · 252 acting · 11 human-in-the-loop
api_count: 43
apis:
- description: SOAP (WSDL) interfaces of the pagoPA payments node (Nodo dei Pagamenti) between creditor organizations (EC/PA), payment service providers (PSP) and the node, published in the pagopa/pagopa-api reposit
  name: pagoPA - Nodo dei Pagamenti SOAP interfaces
  slug: pagopa-nodo-dei-pagamenti-soap-interfaces
- baseURL: https://api.platform.pagopa.it/aca/v1
  baseurl_source: contract
  description: Api's for performing a debt position census
  name: PagoPA ACA API
  phrasing_intents:
  - id: newDebtPosition
    intent: Create, update or invalidate a debt position
    question: How do I create a new debt position for a payer?
  phrasing_ops: 1
  slug: pagopa-aca-api
- baseURL: https://api.io.pagopa.it/api/v1
  baseurl_source: contract
  description: The Activations API from PagoPA — 1 operation(s) for activations.
  name: PagoPA Activations API
  phrasing_intents:
  - id: getServiceActivationByPOST
    intent: Get a user's service activation status
    question: Is a user activated for a service?
  - id: upsertServiceActivation
    intent: Activate or update a user's service activation
    question: How do I activate a public service for a user?
  phrasing_ops: 2
  slug: pagopa-activations-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Agreements routes
  name: PagoPA Agreements API
  phrasing_intents:
  - id: getAgreements
    intent: List agreements
    question: Which agreements have been signed between producers and consumers?
  - id: createAgreement
    intent: Create an agreement
    question: How do I create a new agreement for an e-service and descriptor?
  - id: getAgreement
    intent: Get an agreement
    question: What are the details of one agreement?
  - id: deleteAgreement
    intent: Delete an agreement
    question: Can I delete an agreement that is still pending?
  - id: getAgreementPurposes
    intent: List an agreement's purposes
    question: What purposes does an agreement cover?
  - id: approveAgreement
    intent: Approve a pending agreement
    question: How do I approve an agreement that is waiting for approval?
  - id: rejectAgreement
    intent: Reject a pending agreement
    question: How do I reject an agreement that is still pending?
  - id: archiveAgreement
    intent: Archive an agreement
    question: Can I archive an agreement that is still active?
  phrasing_ops: 18
  slug: pagopa-agreements-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Attributes routes
  name: PagoPA Attributes API
  phrasing_intents:
  - id: getCertifiedAttributes
    intent: List certified attributes
    question: Which attributes have been certified by the platform?
  - id: createCertifiedAttribute
    intent: Create a certified attribute
    question: How do I add a certified attribute with a code from the source registry?
  - id: getCertifiedAttribute
    intent: Retrieve a certified attribute
    question: What are the details of one certified attribute?
  - id: getDeclaredAttribute
    intent: Retrieve a declared attribute
    question: What does a declared attribute contain?
  - id: getVerifiedAttribute
    intent: Retrieve a verified attribute
    question: What are the details of one verified attribute?
  - id: getVerifiedAttributes
    intent: List verified attributes
    question: Which attributes have been verified?
  - id: createVerifiedAttribute
    intent: Create a verified attribute
    question: How do I create a verified attribute?
  - id: getDeclaredAttributes
    intent: List declared attributes
    question: Which attributes have been declared?
  phrasing_ops: 9
  slug: pagopa-attributes-api
- baseURL: https://api.platform.pagopa.it/ecommerce/redirect/v1
  baseurl_source: contract
  description: Api's to notify transaction outcome
  name: PagoPA b2b - pagoPA side API
  phrasing_intents:
  - id: CallbackOutcome
    intent: Report the outcome of a redirection authorization
    question: How do I tell pagoPA whether a redirection authorization succeeded?
  phrasing_ops: 1
  slug: pagopa-b2b-pagopa-side-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: API Group aims to get the callback.
  name: PagoPA Callback API
  phrasing_intents:
  - id: sendCallback
    intent: Forward a SEPA Request-To-Pay response to the payee
    question: How does the payer's SRTP service forward a SEPA Request-To-Pay response to the payee?
  phrasing_ops: 1
  slug: pagopa-callback-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: The callback-cancel API from PagoPA — 1 operation(s) for callback-cancel.
  name: PagoPA Callback Cancel API
  phrasing_intents:
  - id: sendCallbackCancel
    intent: Forward a SEPA payment cancellation response
    question: How does the payer's SRTP-SP send a SEPA Request-To-Pay cancellation back to the payee?
  phrasing_ops: 1
  slug: pagopa-callback-cancel-api
- baseURL: https://api.platform.pagopa.it/checkout/ec/v1
  baseurl_source: contract
  description: The Carts API from PagoPA — 1 operation(s) for carts.
  name: PagoPA Carts API
  phrasing_intents:
  - id: PostCarts
    intent: Create a checkout cart
    question: How do I create a cart for a customer's checkout?
  phrasing_ops: 1
  slug: pagopa-carts-api
- baseURL: https://mtls.eservices.att.interop.pagopa.it
  baseurl_source: contract
  description: verifies the validity and existence of the input Organization id
  name: PagoPA Check API
  phrasing_intents:
  - id: post_partita_organizationId
    intent: Check an organization ID
    question: Is this VAT number valid for an Italian organization?
  - id: post_verifica_codiceFiscale
    intent: Check a subject ID
    question: Is this Italian tax code valid?
  - id: post_verifica_codiceFiscale_with_payload_signature
    intent: Check a subject ID with signature
    question: Can I validate a subject ID that comes with a payload signature?
  phrasing_ops: 3
  slug: pagopa-check-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: 'ENG: TPP integration - Citizen consent operations <br> IT: Integrazione TPP - Operazioni sui consensi del cittadino'
  name: PagoPA Citizen operation API
  phrasing_intents:
  - id: saveCitizenConsent
    intent: Save a citizen's consent
    question: How do I record a citizen's consent to my service?
  - id: getCitizenConsentStatus
    intent: Get a citizen's consent status
    question: Has a citizen given consent to my service?
  - id: stateSwitch
    intent: Toggle a citizen's consent
    question: How do I withdraw a citizen's consent to my service?
  - id: getCitizenEnabled
    intent: List citizens who consented to my TPP
    question: Which citizens have given consent to my service?
  phrasing_ops: 4
  slug: pagopa-citizen-operation-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Clients routes
  name: PagoPA Clients API
  phrasing_intents:
  - id: getClients
    intent: List consumer clients
    question: Which consumer clients exist in my organization?
  - id: createClient
    intent: Create a consumer client
    question: How do I create a new consumer client for my organization?
  - id: getClient
    intent: Retrieve a consumer client
    question: What are the details of one consumer client?
  - id: deleteClient
    intent: Delete a consumer client
    question: How do I delete a consumer client?
  - id: getClientPurposes
    intent: List purposes linked to a client
    question: Which purposes is a given client linked to?
  - id: addClientPurpose
    intent: Link a client to a purpose
    question: How do I link a client to a purpose?
  - id: removeClientPurpose
    intent: Unlink a client from a purpose
    question: How do I unlink a client from a purpose?
  - id: getClientKeys
    intent: List keys on a client
    question: What keys are associated with a client?
  phrasing_ops: 13
  slug: pagopa-clients-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: Create operation.
  name: PagoPA Create API
  phrasing_intents:
  - id: activate
    intent: Register a payer for RTP
    question: How does a bank register a customer for the RTP service?
  phrasing_ops: 1
  slug: pagopa-create-api
- baseURL: https://mtls.eservices.att.interop.pagopa.it
  baseurl_source: contract
  description: The Data Preparation API from PagoPA — 6 operation(s) for data preparation.
  name: PagoPA Data Preparation API
  phrasing_intents:
  - id: postOrganizationIdVerificationDataPreparationHandshake
    intent: Upload the organization ID verification certificate
    question: How do I send my organization's certificate for ID verification?
  - id: postOrganizationIdVerificationDataPreparation
    intent: Upload an institution's use cases
    question: How do I register use cases for my institution's ID verification?
  - id: getOrganizationIdVerificationDataPreparation
    intent: List an institution's use cases
    question: What use cases has my institution registered for ID verification?
  - id: reset
    intent: Clear all institution use cases
    question: How do I clear every use case my institution registered for ID verification?
  - id: postOrganizationIdVerificationDataPreparationRemove
    intent: Remove one institution use case
    question: How do I delete a single use case my institution registered?
  - id: postSubjectIdVerificationDataPreparationHandshake
    intent: Upload the subject ID verification certificate
    question: How do I send my subject's certificate for ID verification?
  - id: postSubjectIdVerificationDataPreparation
    intent: Upload a subject ID
    question: How do I upload a subject ID for verification?
  - id: getSubjectIdVerificationDataPreparation
    intent: List a subject's verified IDs
    question: What subject IDs have been verified for me?
  phrasing_ops: 10
  slug: pagopa-data-preparation-api
- baseURL: https://api.platform.pagopa.it/aca/debt-positions-service/v1
  baseurl_source: contract
  description: The Debt Position Actions API API from PagoPA — 2 operation(s) for debt position actions api.
  name: PagoPA Debt Position Actions API
  phrasing_intents:
  - id: publishPosition
    intent: Publish a debt position
    question: How do I publish a debt position so it can be paid?
  - id: invalidatePosition
    intent: Invalidate a debt position
    question: How do I invalidate a debt position that was published by mistake?
  phrasing_ops: 2
  slug: pagopa-debt-position-actions-api-api
- baseURL: https://api.platform.pagopa.it/aca/debt-positions-service/v1
  baseurl_source: contract
  description: The Debt Positions API API from PagoPA — 3 operation(s) for debt positions api.
  name: PagoPA Debt Positions API
  phrasing_intents:
  - id: getOrganizationDebtPositions
    intent: List an organization's debt positions
    question: Which debts are due to an organization?
  - id: createPosition
    intent: Create a debt position
    question: How do I create a new debt position for an organization?
  - id: getOrganizationDebtPositionByIUPD
    intent: Get one debt position
    question: What are the details of a specific debt position?
  - id: updatePosition
    intent: Update a debt position
    question: How do I change the details of an existing debt position?
  - id: deletePosition
    intent: Delete a debt position
    question: How do I remove a debt position?
  - id: updateTransferIbanMassive
    intent: Replace IBANs on payment option transfers
    question: How do I change the bank account IBAN on many debt payment options at once?
  phrasing_ops: 6
  slug: pagopa-debt-positions-api-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Delegations routes
  name: PagoPA Delegations API
  phrasing_intents:
  - id: getConsumerDelegations
    intent: List consumer delegations
    question: Which consumers have delegated access to an e-service, and what state are those delegations in?
  - id: createConsumerDelegation
    intent: Request a consumer delegation
    question: How do I ask an e-service to let a delegate access my data?
  - id: getConsumerDelegation
    intent: Get a consumer delegation
    question: What are the details of one consumer delegation?
  - id: acceptConsumerDelegation
    intent: Accept a consumer delegation
    question: How do I accept a consumer delegation that is waiting for my approval?
  - id: getProducerDelegations
    intent: List producer delegations
    question: Which e-services have producer delegations, and what state are they in?
  - id: createProducerDelegation
    intent: Request a producer delegation
    question: How do I ask a delegate to share data with an e-service?
  - id: getProducerDelegation
    intent: Get a producer delegation
    question: What are the details of one producer delegation?
  - id: acceptProducerDelegation
    intent: Accept a producer delegation
    question: How do I approve a producer delegation that is waiting for approval?
  phrasing_ops: 10
  slug: pagopa-delegations-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: Delete operation.
  name: PagoPA Delete API
  phrasing_intents:
  - id: deleteActivation
    intent: Delete an RTP activation
    question: How do I stop a payer from receiving new RTP requests by deleting their activation?
  phrasing_ops: 1
  slug: pagopa-delete-api
- baseURL: https://api.io.pagopa.it/api/v1/sign
  baseurl_source: contract
  description: The Dossier API from PagoPA — 3 operation(s) for dossier.
  name: PagoPA Dossier API
  phrasing_intents:
  - id: createDossier
    intent: Create a dossier for a document
    question: How do I create a dossier to collect electronic signatures on a document?
  - id: getDossier
    intent: Get a dossier
    question: What is stored in a dossier I created?
  - id: getRequestsByDossier
    intent: List signature requests from a dossier
    question: Which signature requests were created from a dossier?
  phrasing_ops: 3
  slug: pagopa-dossier-api
- baseURL: https://api.notifichedigitali.it
  baseurl_source: contract
  conformant_ops: 0
  description: Invocazioni per recupero dei disservizi di SEND
  name: PagoPA Downtime API
  phrasing_intents:
  - id: getResolved
    intent: List resolved downtime incidents
    question: Which downtime incidents on SEND were resolved last month?
  - id: getLegalFact
    intent: Download a legal fact document
    question: How do I download the legal fact document for a downtime incident?
  phrasing_ops: 2
  slug: pagopa-downtime-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: E-Services routes
  name: PagoPA Eservices API
  phrasing_intents:
  - id: getEServices
    intent: List e-services
    question: Which e-services are available to my producer?
  - id: createEService
    intent: Create an e-service in draft
    question: How do I register a new e-service before publishing it?
  - id: getEService
    intent: Get an e-service
    question: What are the details of a specific e-service?
  - id: updateDraftEService
    intent: Update a draft e-service
    question: Can I rename or change the description of an e-service I haven't published yet?
  - id: deleteEService
    intent: Delete a draft e-service
    question: How do I remove an e-service I created but never published?
  - id: updatePublishedEServiceDelegation
    intent: Update delegation on a published e-service
    question: Can I change whether consumers can delegate an e-service I already published?
  - id: updatePublishedEServiceDescription
    intent: Update the description of a published e-service
    question: Can I change the description of an e-service after it has been published?
  - id: updatePublishedEServiceName
    intent: Rename a published e-service
    question: Can I rename an e-service after it has been published?
  phrasing_ops: 44
  slug: pagopa-eservices-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: E-Service Templates routes
  name: PagoPA Eservice Templates API
  phrasing_intents:
  - id: getEServiceTemplates
    intent: List e-service templates
    question: Which e-service templates are available to publish?
  - id: createEServiceTemplate
    intent: Create an e-service template
    question: How do I create a new e-service template for an API?
  - id: getEServiceTemplate
    intent: Get an e-service template
    question: What are the details of one e-service template?
  - id: updateDraftEServiceTemplate
    intent: Update a draft e-service template
    question: How do I change the description of a draft e-service template?
  - id: deleteEServiceTemplate
    intent: Delete an e-service template in draft
    question: Can I delete an e-service template that hasn't been published yet?
  - id: updatePublishedEServiceTemplateDescription
    intent: Update an e-service template's description after publication
    question: Can I edit the description of an e-service template after it's published?
  - id: updatePublishedEServiceTemplateIntendedTarget
    intent: Change an e-service template's target after publication
    question: How do I redirect an e-service template I already published to a different target?
  - id: updatePublishedEServiceTemplateName
    intent: Rename an e-service template after publication
    question: Can I rename an e-service template after it has been published?
  phrasing_ops: 37
  slug: pagopa-eservicetemplates-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Events routes
  name: PagoPA Events API
  phrasing_intents:
  - id: getEServicesEvents
    intent: List e-service events
    question: What e-service events happened after a given event ID?
  - id: getAgreementsEvents
    intent: List agreement events
    question: What agreement events happened after a given event ID?
  - id: getAttributesEvents
    intent: List attribute events
    question: What attribute events happened after a given event ID?
  - id: getPurposeEvents
    intent: List purpose events
    question: What purpose events happened after a given event ID?
  - id: getTenantEvents
    intent: List tenant events
    question: What tenant events happened after a given event ID?
  - id: getEServiceTemplateEvents
    intent: List events for e-service templates
    question: How do I get event log entries for an e-service template?
  - id: getKeyEvents
    intent: List key events
    question: What key events happened after a given event ID?
  - id: getClientEvents
    intent: List client events
    question: What client events happened after a given event ID?
  phrasing_ops: 21
  slug: pagopa-events-api
- baseURL: https://api.platform.pagopa.it/backoffice/external/ec/v1
  baseurl_source: contract
  description: The External APIs API from PagoPA — 3 operation(s) for external apis.
  name: PagoPA External APIs API
  phrasing_intents:
  - id: getBrokerInstitutions
    intent: List a broker's creditor institutions
    question: Which creditor institutions does a broker have?
  - id: getBrokerIbans
    intent: List a broker's creditor institution IBANs
    question: What IBANs do the creditor institutions of a broker hold?
  - id: getCIsIbans
    intent: List IBANs of all creditor institutions
    question: What IBANs do all creditor institutions hold?
  phrasing_ops: 3
  slug: pagopa-external-apis-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  conformant_ops: 1
  description: Verify service status
  name: PagoPA Health API
  phrasing_intents:
  - id: getStatus
    intent: Check the status of the API
    question: Is the API up and responding?
  phrasing_ops: 1
  slug: pagopa-health-api
- baseURL: https://mtls.eservices.att.interop.pagopa.it
  baseurl_source: contract
  description: Unauthenticated endpoint for checking service status
  name: PagoPA Health Check API
  phrasing_intents:
  - id: get_status
    intent: Check organization ID verification status
    question: Is the organization ID verification service up?
  - id: getInfo
    intent: Check the health check endpoint
    question: Is the health check endpoint responding?
  - id: get_status
    intent: Check the keychain mock service status
    question: Is the keychain mock service up and running?
  - id: getSubjectIdVerificationStatus
    intent: Check subject ID verification status
    question: Is the subject ID verification service up?
  - id: status
    intent: Check the notifications platform status
    question: Is the notifications platform up?
  phrasing_ops: 5
  slug: pagopa-health-check-api
- baseURL: https://api.platform.pagopa.it/aca/debt-positions-service/v1
  baseurl_source: contract
  description: The Home API from PagoPA — 1 operation(s) for home.
  name: PagoPA Home API
  phrasing_intents:
  - id: healthCheck
    intent: Check that the service is up
    question: Is the debt positions service up and running?
  phrasing_ops: 1
  slug: pagopa-home-api
- baseURL: https://api.notifichedigitali.it
  baseurl_source: contract
  description: Invocazioni per sapere lo stato dell'E-service di PDND Interoprabilità
  name: PagoPA Interop Probing API
  phrasing_intents:
  - id: getEserviceStatus
    intent: Check the SEND interoperability service status
    question: Are the SEND interoperability services up and running?
  phrasing_ops: 1
  slug: pagopa-interopprobing-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Keys routes
  name: PagoPA Keys API
  phrasing_intents:
  - id: getJWKByKid
    intent: Get a PDND interoperability key
    question: How do I fetch a PDND key by its kid?
  - id: getProducerJWKByKid
    intent: Get a producer interoperability key
    question: How do I retrieve a producer key for PDND?
  phrasing_ops: 2
  slug: pagopa-keys-api
- baseURL: https://api.notifichedigitali.it
  baseurl_source: contract
  description: Invocazioni per effettuare il download degli atti opponibili a terzi
  name: PagoPA Legal Facts API
  phrasing_intents:
  - id: retrieveNotificationLegalFactsV20
    intent: List acts opponent to third parties (v2.0)
    question: Where can I see the acts opponent to third parties for a notification using the v2.0 endpoint?
  - id: retrieveLegalFact
    intent: Get one act opponent to third parties
    question: How do I download a single act opponent to third parties by type and ID?
  - id: downloadLegalFactById
    intent: Download an act opponent to third parties by ID
    question: Can I download a legal fact by its ID without specifying the type?
  - id: retrieveNotificationLegalFacts
    intent: List acts opponent to third parties
    question: What acts opponent to third parties were recorded for a notification?
  phrasing_ops: 4
  slug: pagopa-legalfacts-api
- baseURL: https://api.io.pagopa.it/api/v1
  baseurl_source: contract
  description: The manage API from PagoPA — 4 operation(s) for manage.
  name: PagoPA Manage API
  phrasing_intents:
  - id: cmsCreateService
    intent: Create a service
    question: How do I register a new service with IO?
  - id: cmsGetServices
    intent: List services I own
    question: Which IO services do I own?
  - id: cmsGetService
    intent: Get a service
    question: What are the details of one service?
  - id: cmsUpdateService
    intent: Update a service
    question: How do I rename an existing service?
  - id: cmsDeleteService
    intent: Delete a service
    question: How do I delete a service I no longer use?
  - id: cmsUpdateServiceLogo
    intent: Upload a service logo
    question: How do I upload a logo for a service?
  - id: cmsGetServiceHistory
    intent: Get a service's history
    question: What changes have been made to a service over time?
  phrasing_ops: 7
  slug: pagopa-manage-api
- baseURL: https://api.io.pagopa.it/api/v1
  baseurl_source: contract
  description: The manage-authorization API from PagoPA — 2 operation(s) for manage-authorization.
  name: PagoPA Manage Authorization API
  phrasing_intents:
  - id: cmsGetServiceKeys
    intent: Get a service's API keys
    question: Where do I find the API keys for a service?
  - id: cmsRegenerateServiceKey
    intent: Rotate a service's API key
    question: How do I rotate a service's API key?
  phrasing_ops: 2
  slug: pagopa-manage-authorization-api
- baseURL: https://api.io.pagopa.it/api/v1
  baseurl_source: contract
  description: The manage-release API from PagoPA — 1 operation(s) for manage-release.
  name: PagoPA Manage Release API
  phrasing_intents:
  - id: cmsReleaseService
    intent: Publish a service on IO
    question: How do I publish a service on the IO Platform?
  - id: cmsGetPublishedService
    intent: Get the last published version of a service
    question: What is the latest version of a service that has been published on IO?
  - id: cmsUnpublishService
    intent: Unpublish a service from IO
    question: How do I unpublish a service from IO?
  phrasing_ops: 3
  slug: pagopa-manage-release-api
- baseURL: https://api.io.pagopa.it/api/v1
  baseurl_source: contract
  description: The manage-review API from PagoPA — 1 operation(s) for manage-review.
  name: PagoPA Manage Review API
  phrasing_intents:
  - id: cmsReviewService
    intent: Send a service to review
    question: How do I send a service to review so it can be published?
  phrasing_ops: 1
  slug: pagopa-manage-review-api
- baseURL: https://api.platform.pagopa.it/upload/gpd/debt-positions-service/v1
  baseurl_source: contract
  description: The Massive operation APIs for Debt Positions - v1 API from PagoPA — 1 operation(s) for massive operation apis for debt positions - v1.
  name: PagoPA Massive operation APIs for Debt Positions - v1 API
  phrasing_intents:
  - id: update-debt-positions-by-file-upload
    intent: Update debt positions from a file
    question: How do I update existing debt positions listed in a file?
  - id: create-debt-positions-by-file-upload
    intent: Create debt positions from a file
    question: How do I add new debt positions to an organization?
  - id: delete-debt-positions-by-file-upload
    intent: Delete debt positions by IUPD
    question: How do I remove debt positions using the IUPD list in a file?
  phrasing_ops: 3
  slug: pagopa-massive-operation-apis-for-debt-positions-v1-api
- baseURL: https://api.platform.pagopa.it/upload/gpd/debt-positions-service/v2
  baseurl_source: contract
  description: The Massive operation APIs for Debt Positions - v2 API from PagoPA — 1 operation(s) for massive operation apis for debt positions - v2.
  name: PagoPA Massive operation APIs for Debt Positions - v2 API
  phrasing_intents:
  - id: update-debt-positions-by-file-upload
    intent: Update debt positions from a file
    question: How do I update existing debt positions for an organization from a file?
  - id: create-debt-positions-by-file-upload
    intent: Create debt positions from a file
    question: How do I add new debt positions to an organization from a file?
  - id: delete-debt-positions-by-file-upload
    intent: Delete debt positions from a file
    question: How do I remove debt positions by IUPD from a file?
  phrasing_ops: 3
  slug: pagopa-massive-operation-apis-for-debt-positions-v2-api
- baseURL: https://api.platform.pagopa.it/upload/gpd/debt-positions-service/v1
  baseurl_source: contract
  description: The Massive operation observability APIs - v1 API from PagoPA — 3 operation(s) for massive operation observability apis - v1.
  name: PagoPA Massive operation observability APIs - v1 API
  phrasing_intents:
  - id: get-debt-positions-upload-status
    intent: Check a debt positions upload status
    question: Has my debt positions file upload finished processing?
  - id: get-debt-positions-upload-report
    intent: Download a debt positions upload report
    question: Where do I download the report for a debt positions upload?
  - id: get-debt-positions-fileids
    intent: List debt positions upload files
    question: Which debt positions files has my organization uploaded?
  phrasing_ops: 3
  slug: pagopa-massive-operation-observability-apis-v1-api
- baseURL: https://api.platform.pagopa.it/upload/gpd/debt-positions-service/v2
  baseurl_source: contract
  description: The Massive operation observability APIs - v2 API from PagoPA — 3 operation(s) for massive operation observability apis - v2.
  name: PagoPA Massive operation observability APIs - v2 API
  phrasing_intents:
  - id: get-debt-positions-upload-report
    intent: Get the result of a debt positions upload
    question: Did my file of debt positions upload successfully?
  - id: get-debt-positions-upload-status
    intent: Check the status of a debt positions upload
    question: Has my debt positions file finished processing?
  - id: get-debt-positions-fileids
    intent: List debt positions files for a broker and organization
    question: Which debt positions files has my organization uploaded?
  phrasing_ops: 3
  slug: pagopa-massive-operation-observability-apis-v2-api
- baseURL: https://api.platform.pagopa.it/pagopa-mbd-service/v1
  baseurl_source: contract
  description: APIs for @eBollo v1
  name: PagoPA MBD - v1 API
  phrasing_intents:
  - id: getMdb
    intent: Get Marca da Bollo data for a payment
    question: How do I get the Marca da Bollo data for a payment notice?
  - id: getPaymentReceipts
    intent: Get a Marca da Bollo receipt
    question: Where do I get the Marca da Bollo receipt for a notice?
  phrasing_ops: 2
  slug: pagopa-mbd-v1-api
- baseURL: https://api.platform.pagopa.it/pagopa-mbd-service/v2
  baseurl_source: contract
  description: APIs for @eBollo v2
  name: PagoPA MBD - v2 API
  phrasing_intents:
  - id: getPaymentReceiptsV2
    intent: Get a digital stamp receipt
    question: Where is the digital stamp for a notice number?
  - id: createMbdV2
    intent: Create a digital stamp payment
    question: How do I create a digital stamp debt position for payment?
  phrasing_ops: 2
  slug: pagopa-mbd-v2-api
- baseURL: https://api.io.pagopa.it/api/v1
  baseurl_source: contract
  description: The Messages API from PagoPA — 3 operation(s) for messages.
  name: PagoPA Messages API
  phrasing_intents:
  - id: submitMessageforUserWithFiscalCodeInBody
    intent: Send a message to a user by fiscal code in the body
    question: How do I send a message to an Italian citizen when I only have their fiscal code in the request body?
  - id: submitMessageforUser
    intent: Send a message to a user by fiscal code
    question: How do I send a message to a citizen using their fiscal code?
  - id: getMessage
    intent: Get a message sent to a user
    question: How do I read a message I sent to a citizen?
  phrasing_ops: 3
  slug: pagopa-messages-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: Testing network connection
  name: PagoPA Network Testing API
  slug: pagopa-network-testing-api
- baseURL: https://api.notifichedigitali.it
  baseurl_source: contract
  description: Invocazioni per effettuare il pre-caricamento dei documenti della notifica e inviare notifiche
  name: PagoPA New Notification API
  phrasing_intents:
  - id: presignedUploadRequest
    intent: Preload files for a notification
    question: How do I get a pre-signed URL to upload documents for a notification?
  - id: sendNewNotificationV26
    intent: Send a notification via v2.6
    question: How do I send a notification through the v2.6 endpoint?
  - id: sendNewNotification
    intent: Send a notification via the v2.1 endpoint
    question: How do I send a notification with the v2.1 endpoint?
  - id: sendNewNotificationV21
    intent: Send a notification via v2.3
    question: How do I send a notification through the v2.3 endpoint?
  - id: sendNewNotificationV23
    intent: Send a notification via v2.4
    question: How do I send a notification through the v2.4 endpoint?
  - id: sendNewNotificationV24
    intent: Send a notification via v2.5 (experimental)
    question: How do I send a notification through the v2.5 experimental endpoint?
  - id: sendNewNotificationV25
    intent: Request a notification to be sent
    question: How do I ask PagoPA to send a notification to recipients?
  phrasing_ops: 7
  slug: pagopa-newnotification-api
- baseURL: https://api.platform.pagopa.it/print-payment-notice-service/external/v1
  baseurl_source: contract
  description: The Notice Generation Request APIs API from PagoPA — 7 operation(s) for notice generation request apis.
  name: PagoPA Notice Generation Request APIs API
  phrasing_intents:
  - id: deleteFolder
    intent: Delete a folder of payment notices
    question: How do I delete a folder of payment notices I no longer need?
  - id: getSignedUrlResource
    intent: Get a download link for one notice file
    question: How do I download a single notice file from a folder?
  - id: getFolderSignedUrlResource
    intent: Get a download link for a compressed folder of notices
    question: How do I download all the notices in a folder as a compressed archive?
  - id: getFolderStatus
    intent: Check the status of a notice generation request
    question: Has my batch of payment notices finished generating?
  - id: generateNotice
    intent: Generate a single payment notice
    question: How do I generate one payment notice from a template?
  - id: generateNoticeMassiveRequest
    intent: Request a batch of payment notices
    question: How do I generate many payment notices in one request?
  - id: GetErrorResource
    intent: Get an error from a notice generation request
    question: Why did one notice in my batch fail to generate?
  phrasing_ops: 7
  slug: pagopa-notice-generation-request-apis-api
- baseURL: https://api.platform.pagopa.it/print-payment-notice-service/external/v1
  baseurl_source: contract
  description: The Notice Templates APIs API from PagoPA — 2 operation(s) for notice templates apis.
  name: PagoPA Notice Templates APIs API
  phrasing_intents:
  - id: getTemplates
    intent: List notice templates
    question: Which notice templates can I use to generate a payment notice?
  - id: getTemplate
    intent: Get one notice template
    question: How do I fetch a single notice template by its ID?
  phrasing_ops: 2
  slug: pagopa-notice-templates-apis-api
- baseURL: https://api.notifichedigitali.it
  baseurl_source: contract
  description: Annullamento di una notifica
  name: PagoPA Notification Cancellation API
  phrasing_intents:
  - id: notificationCancellation
    intent: Cancel a notification
    question: How do I cancel a notification that was sent by mistake?
  phrasing_ops: 1
  slug: pagopa-notificationcancellation-api
- baseURL: https://api.notifichedigitali.it
  baseurl_source: contract
  description: Invocazioni per determinare il costo della notifica per il destinatario.
  name: PagoPA Notification Price API
  phrasing_intents:
  - id: retrieveNotificationPrice
    intent: Get the price of a payment notice
    question: How much does it cost to deliver a payment notice?
  phrasing_ops: 1
  slug: pagopa-notificationprice-api
- baseURL: https://api.notifichedigitali.it
  baseurl_source: contract
  description: The NotificationPriceV23 API from PagoPA — 1 operation(s) for notificationpricev23.
  name: PagoPA Notification Price V23 API
  phrasing_intents:
  - id: retrieveNotificationPriceV23
    intent: Get the price of a notification
    question: How much does it cost to send a payment notice to a debtor?
  phrasing_ops: 1
  slug: pagopa-notificationpricev23-api
- baseURL: https://api.platform.pagopa.it/gpd-reporting/api/v1
  baseurl_source: contract
  description: The Organization Requests API from PagoPA — 2 operation(s) for organization requests.
  name: PagoPA Organization Requests API
  phrasing_intents:
  - id: get-organizations-organizationid-reportings
    intent: List an organization's reporting flows
    question: Which reporting flows has an organization submitted?
  - id: get-organizations-organizationid-reportings-flowid-date-date
    intent: Get one reporting flow for an organization
    question: What did an organization report on a specific day?
  phrasing_ops: 2
  slug: pagopa-organization-requests-api
- baseURL: https://api.platform.pagopa.it/fdr-org/service/v1
  baseurl_source: contract
  description: APIs for creditor institution, used for inspection of generated flows
  name: PagoPA Organizations API
  phrasing_intents:
  - id: IOrganizationsController_getAllPublishedFlows
    intent: List published flows for a creditor institution
    question: Which published flows exist for my creditor institution?
  - id: IOrganizationsController_getSinglePublishedFlow
    intent: Get one published flow by name and PSP
    question: How do I look up a single published flow by its name and PSP?
  - id: IOrganizationsController_getPaymentsFromPublishedFlow
    intent: List payments of a published flow
    question: Which payments belong to a published flow?
  - id: uploadOrganizationLogo
    intent: Upload an organization logo
    question: How do I upload a logo for my organization?
  phrasing_ops: 4
  slug: pagopa-organizations-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: Payment operation
  name: PagoPA Payment API
  phrasing_intents:
  - id: retrievalTokens
    intent: Save a retrieval payload
    question: How do I save a retrieval payload for a payment link?
  - id: getRetrieval
    intent: Get a retrieval payload
    question: Can I fetch a retrieval payload by its ID?
  - id: generateDeepLink
    intent: Generate a payment link redirect
    question: How do I generate a deeplink to a payment notice?
  phrasing_ops: 3
  slug: pagopa-payment-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: APIs to retrieve payment options
  name: PagoPA Payment Options API
  phrasing_intents:
  - id: getPaymentOptions
    intent: Get payment options for a notice
    question: Which payment options are available for a notice issued to an organization?
  phrasing_ops: 1
  slug: pagopa-payment-options-api
- baseURL: http://api.platform.it/service/v1
  baseurl_source: contract
  description: The Payment Options Resource API from PagoPA — 1 operation(s) for payment options resource.
  name: PagoPA Payment Options Resource API
  phrasing_intents:
  - id: getPaymentOptionsByNoticeNumber
    intent: Get payment options for a notice
    question: What payment options are available for a notice number?
  phrasing_ops: 1
  slug: pagopa-payment-options-resource-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: The Payment Receipts REST APIs API from PagoPA — 2 operation(s) for payment receipts rest apis.
  name: PagoPA Payment Receipts REST APIs API
  phrasing_intents:
  - id: getOrganizationReceiptIur
    intent: Get a creditor receipt by IUR
    question: Can I fetch a creditor institution's receipt using only the IUR?
  - id: getOrganizationReceiptIuvIur
    intent: Get a creditor receipt by IUV and IUR
    question: Can I get a creditor receipt using both the IUV and IUR?
  phrasing_ops: 2
  slug: pagopa-payment-receipts-rest-apis-api
- baseURL: https://api.notifichedigitali.it
  baseurl_source: contract
  description: Invocazioni per comunicare eventi di pagamento dalla PA
  name: PagoPA Payment Events API
  phrasing_intents:
  - id: paymentEventsRequestPagoPa
    intent: Report PagoPA payment events
    question: How does a public administration report that a PagoPA bill has been paid?
  - id: paymentEventsRequestF24
    intent: Report F24 payment events
    question: How do I report that an F24 payment was collected?
  phrasing_ops: 2
  slug: pagopa-paymentevents-api
- baseURL: https://api.platform.pagopa.it/aca/debt-positions-service/v1
  baseurl_source: contract
  description: The Payments API API from PagoPA — 1 operation(s) for payments api.
  name: PagoPA Payments API
  phrasing_intents:
  - id: setPaymentOptionAsAlreadyPaid
    intent: Mark a payment option as already paid
    question: How do I tell the organization a payment option was already paid?
  phrasing_ops: 1
  slug: pagopa-payments-api-api
- baseURL: https://api.platform.pagopa.it/gpd/payments-receipts-service/v1
  baseurl_source: contract
  description: The Payments receipts API API from PagoPA — 2 operation(s) for payments receipts api.
  name: PagoPA Payments receipts API
  phrasing_intents:
  - id: getOrganizationReceipts
    intent: List an organization's receipts
    question: Which receipts does an organization owe?
  - id: getReceiptByIUV
    intent: Get a receipt by IUV
    question: What are the details of a receipt with a given IUV?
  phrasing_ops: 2
  slug: pagopa-payments-receipts-api-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Producer Keychains routes
  name: PagoPA Producer Keychains API
  phrasing_intents:
  - id: getProducerKeychains
    intent: List producer keychains
    question: Which producer keychains exist in my organization?
  - id: createProducerKeychain
    intent: Create a producer keychain
    question: How do I create a keychain for my organization's producer keys?
  - id: getProducerKeychain
    intent: Get a producer keychain
    question: What are the details of one producer keychain?
  - id: deleteProducerKeychain
    intent: Delete a producer keychain
    question: How do I delete a producer keychain?
  - id: getProducerKeychainEServices
    intent: List E-Services linked to a producer keychain
    question: Which e-services are linked to my producer keychain?
  - id: addProducerKeychainEService
    intent: Link an e-service to a producer keychain
    question: How do I link an e-service to my producer keychain?
  - id: removeProducerKeychainEService
    intent: Unlink an e-service from a producer keychain
    question: How do I unlink an e-service from my producer keychain?
  - id: getProducerKeychainKeys
    intent: List keys in a producer keychain
    question: What public keys are stored in my producer keychain?
  phrasing_ops: 13
  slug: pagopa-producerkeychains-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: Operazioni relative all'elenco dei prodotti e al filtraggio
  name: PagoPA Products API
  phrasing_intents:
  - id: getProductsBonusElettrodomestici
    intent: List energy bonus appliances
    question: Which energy bonus appliances are available?
  - id: getProducts
    intent: List products for an initiative
    question: What products are offered under an initiative?
  phrasing_ops: 2
  slug: pagopa-products-api
- baseURL: https://api.io.pagopa.it/api/v1
  baseurl_source: contract
  description: The Profiles API from PagoPA — 2 operation(s) for profiles.
  name: PagoPA Profiles API
  phrasing_intents:
  - id: getProfileByPOST
    intent: Get a user profile by POST
    question: How do I get a user's preferences from their fiscal code using the POST endpoint?
  - id: getProfile
    intent: Get a user profile by fiscal code
    question: What preferences are set for a given fiscal code?
  phrasing_ops: 2
  slug: pagopa-profiles-api
- baseURL: https://mtls.eservices.att.interop.pagopa.it
  baseurl_source: contract
  description: The Pseudonymization data API from PagoPA — 2 operation(s) for pseudonymization data.
  name: PagoPA Pseudonymization data API
  phrasing_intents:
  - id: getPseudonymization
    intent: Get an organization pseudonymization key
    question: What hash function and seed does the organization ID pseudonymization use?
  - id: getSubjectIdVerificationPseudonymization
    intent: Get a subject pseudonymization key
    question: What pseudonymization settings apply to subject ID verification?
  phrasing_ops: 2
  slug: pagopa-pseudonymization-data-api
- baseURL: https://api.platform.pagopa.it/fdr-psp/service/v1
  baseurl_source: contract
  description: APIs for payment service providers, used for creation and inspection of flows
  name: PagoPA PSP API
  phrasing_intents:
  - id: IPspsController_getAllFlowsNotInPublishedStatus
    intent: List draft flows for a PSP
    question: Which draft flows has my PSP created?
  - id: IPspsController_getSingleFlowNotInPublishedStatus
    intent: Get one draft flow by name
    question: Can I fetch a single draft flow by its name?
  - id: IPspsController_getPaymentsForFlowNotInPublishedStatus
    intent: List payments in a draft flow
    question: Which payments are in a draft flow?
  - id: IPspsController_deleteExistingFlow
    intent: Delete a draft flow and its payments
    question: Can I delete a draft flow and all its payments?
  - id: IPspsController_createEmptyFlow
    intent: Create a new flow structure
    question: How do I set up a new flow structure for a creditor?
  - id: IPspsController_addPaymentToExistingFlow
    intent: Add payments to a draft flow
    question: How do I add payments to a draft flow?
  - id: IPspsController_deletePaymentFromExistingFlow
    intent: Remove payments from a draft flow
    question: Can I remove payments from a draft flow by index?
  - id: IPspsController_publishFlow
    intent: Publish a draft flow
    question: How do I publish a completed draft flow?
  phrasing_ops: 11
  slug: pagopa-psp-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Purposes routes
  name: PagoPA Purposes API
  phrasing_intents:
  - id: createPurpose
    intent: Create a purpose for an e-service
    question: How do I create a purpose for an e-service?
  - id: getPurposes
    intent: List purposes for an e-service
    question: Which purposes are available for an e-service?
  - id: getPurpose
    intent: Get a purpose
    question: What are the details of a purpose?
  - id: deletePurpose
    intent: Delete a purpose with one version
    question: Can I delete a purpose that has more than one version?
  - id: updateDraftPurpose
    intent: Update a draft purpose
    question: How do I edit a purpose that is still in draft?
  - id: getPurposeVersions
    intent: List a purpose's versions
    question: What versions exist for a purpose?
  - id: createPurposeVersion
    intent: Create a new version of a purpose
    question: How do I add a new version to an existing purpose?
  - id: getPurposeVersion
    intent: Get a purpose version
    question: What are the details of one version of a purpose?
  phrasing_ops: 20
  slug: pagopa-purposes-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Purpose Templates routes
  name: PagoPA Purpose Templates API
  phrasing_intents:
  - id: getPurposeTemplates
    intent: List purpose templates
    question: Which purpose templates are available for a given e-service?
  - id: createPurposeTemplate
    intent: Create a purpose template
    question: How do I create a new purpose template for an e-service?
  - id: getPurposeTemplate
    intent: Get a purpose template
    question: What are the details of a specific purpose template?
  - id: updateDraftPurposeTemplate
    intent: Update a draft purpose template
    question: Can I edit a purpose template that is still in draft?
  - id: deletePurposeTemplate
    intent: Delete a draft purpose template
    question: Can I delete a purpose template that is still in draft?
  - id: getPurposeTemplateRiskAnalysis
    intent: Get a purpose template's risk analysis
    question: What does the risk analysis say about a purpose template?
  - id: replacePurposeTemplateRiskAnalysis
    intent: Replace a purpose template's risk analysis
    question: How do I replace the risk analysis answers on a purpose template?
  - id: getRiskAnalysisTemplateAnnotationDocuments
    intent: List risk analysis annotation documents
    question: Which documents support the answers in a purpose template's risk analysis?
  phrasing_ops: 18
  slug: pagopa-purposetemplates-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: Read operation.
  name: PagoPA Read API
  phrasing_intents:
  - id: getActivations
    intent: List RTP activations
    question: Which RTP activations have been set up on the platform?
  - id: getActivation
    intent: Get one RTP activation
    question: How do I look up a single RTP activation by ID?
  - id: getPayerStatus
    intent: Check a payer's RTP activation status
    question: Is a given payer active in the RTP system?
  - id: findActivationByPayerId
    intent: Find an RTP activation by payer ID
    question: How do I find the RTP activation for a payer using their fiscal code?
  - id: getPayees
    intent: List payees on the PagoPA registry
    question: Who are the payees activated on the PagoPA platform?
  - id: getServiceProviders
    intent: List service providers
    question: Which service providers are configured on PagoPA RTP?
  phrasing_ops: 6
  slug: pagopa-read-api
- baseURL: https://api.io.pagopa.it/api/v1
  baseurl_source: contract
  description: The remote-content API from PagoPA — 2 operation(s) for remote-content.
  name: PagoPA Remote Content API
  phrasing_intents:
  - id: createRCConfiguration
    intent: Create a remote-content configuration
    question: How do I create a remote-content configuration for sending remote content?
  - id: listRCConfiguration
    intent: List remote-content configurations
    question: Which remote-content configurations have I created for sending remote content?
  - id: getRCConfiguration
    intent: Get a remote-content configuration
    question: What are the settings of one remote-content configuration?
  - id: updateRCConfiguration
    intent: Update a remote-content configuration
    question: How do I change the settings of an existing remote-content configuration?
  phrasing_ops: 4
  slug: pagopa-remote-content-api
- baseURL: https://api.notifichedigitali.it
  baseurl_source: contract
  description: Invocazioni utilizzabili dai mittenti per verificare lo stato delle richieste di notifica inviate e delle notifiche accettate.
  name: PagoPA Sender Read B2B API
  phrasing_intents:
  - id: retrieveNotificationRequestStatusV26
    intent: Check a notification request's status (v2.6)
    question: Has my v2.6 notification request been accepted yet?
  - id: retrieveSentNotificationV29
    intent: Read an accepted notification's details (v2.9)
    question: What are the details of a notification accepted through v2.9?
  - id: retrieveSentNotificationDocument
    intent: Download a document attached to a notification
    question: How do I download one of the documents attached to a notification?
  - id: retrieveSentNotificationAttachment
    intent: Download a payment attachment from a notification
    question: How do I download the PagoPA or F24 payment file attached to a notification?
  - id: retrieveNotificationRequestStatus
    intent: Check a notification request's status (v2.1)
    question: Has my notification request been accepted, using the v2.1 endpoint?
  - id: retrieveNotificationRequestStatusV21
    intent: Check a notification request's status (v2.1)
    question: Has my notification request been accepted, using the v2.1 endpoint?
  - id: retrieveNotificationRequestStatusV23
    intent: Check a notification request's status (v2.3)
    question: Has my notification request been accepted, using the v2.3 endpoint?
  - id: retrieveNotificationRequestStatusV24
    intent: Check a notification request's status (v2.4)
    question: Has my notification request been accepted, using the v2.4 endpoint?
  phrasing_ops: 18
  slug: pagopa-senderreadb2b-api
- baseURL: https://api.io.pagopa.it/api/v1
  baseurl_source: contract
  description: The service-topics API from PagoPA — 1 operation(s) for service-topics.
  name: PagoPA Service Topics API
  phrasing_intents:
  - id: getServiceTopics
    intent: List topics for public service topics
    question: What topics are available for public administration service topics?
  phrasing_ops: 1
  slug: pagopa-service-topics-api
- baseURL: https://api.signalhub.interop.pagopa.it/1.0/pull
  baseurl_source: contract
  description: The Signals API from PagoPA — 2 operation(s) for signals.
  name: PagoPA Signals API
  phrasing_intents:
  - id: pullSignal
    intent: Pull signals for an e-service
    question: How do I fetch the signals sent to an e-service?
  - id: pushSignal
    intent: Push a signal to an e-service
    question: How do I send a signal to an e-service?
  phrasing_ops: 2
  slug: pagopa-signals-api
- baseURL: https://mtls.eservices.att.interop.pagopa.it
  baseurl_source: contract
  description: The Signature API from PagoPA — 2 operation(s) for signature.
  name: PagoPA Signature API
  phrasing_intents:
  - id: get_signature
    intent: Check a signature's validity
    question: Is a given signature valid?
  - id: post_verify_message
    intent: Verify a signed message
    question: How do I verify that a signed message was not tampered with?
  phrasing_ops: 2
  slug: pagopa-signature-api
- baseURL: https://api.io.pagopa.it/api/v1/sign
  baseurl_source: contract
  description: The Signature Request API from PagoPA — 5 operation(s) for signature request.
  name: PagoPA Signature Request API
  phrasing_intents:
  - id: createSignatureRequest
    intent: Request a signature for a dossier
    question: How do I ask a signer to sign a dossier?
  - id: getSignatureRequest
    intent: Get a signature request
    question: Has the signer signed the request yet?
  - id: setSignatureRequestStatus
    intent: Set a signature request's status
    question: Can I mark a signature request as completed?
  - id: getDocumentUploadUrl
    intent: Get a document upload URL for a signature request
    question: Where do I upload a document for a signature request?
  - id: sendNotification
    intent: Send a signature request notification
    question: Can I remind the signer of a pending signature request?
  phrasing_ops: 5
  slug: pagopa-signature-request-api
- baseURL: https://api.io.pagopa.it/api/v1/sign
  baseurl_source: contract
  description: The Signer API from PagoPA — 1 operation(s) for signer.
  name: PagoPA Signer API
  phrasing_intents:
  - id: getSignerByFiscalCode
    intent: Look up a signer by fiscal code
    question: How do I find a signer's details from their fiscal code?
  phrasing_ops: 1
  slug: pagopa-signer-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: The Specifiche Integrazione Messaggi Di Cortesia (Server To Server) API from PagoPA — 2 operation(s) for specifiche integrazione messaggi di cortesia (server to server).
  name: PagoPA Specifiche Integrazione Messaggi Di Cortesia (Server To Server) API
  phrasing_intents:
  - id: getToken
    intent: Get an OAuth2 token for the courtesy message endpoint
    question: How do I get an OAuth2 access token for the courtesy message server-to-server integration?
  - id: receiveNotification
    intent: Receive a courtesy message notification
    question: How do I receive a courtesy message notification from the server-to-server integration?
  phrasing_ops: 2
  slug: pagopa-specifiche-integrazione-messaggi-di-cortesia-server-to-server-api
- baseURL: https://api.signalhub.interop.pagopa.it/1.0/pull
  baseurl_source: contract
  description: Lettura dello stato di SEND, API pubbliche
  name: PagoPA Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the service health status
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: pagopa-status-api
- baseURL: https://api.notifichedigitali.it
  baseurl_source: contract
  description: Gestione degli stream di eventi che PN mette a disposizione
  name: PagoPA Streams API
  phrasing_intents:
  - id: createEventStreamV29
    intent: Create a v2.9 event stream
    question: How do I get a v2.9 stream that pushes notification status changes?
  - id: listEventStreamsV29
    intent: List v2.9 event streams
    question: Which v2.9 event streams are configured for my app?
  - id: retrieveEventStreamV29
    intent: Get a v2.9 event stream's metadata
    question: What are the settings of one of my v2.9 event streams?
  - id: updateEventStreamV29
    intent: Update a v2.9 event stream
    question: Can I change the filter on an existing v2.9 event stream?
  - id: removeEventStreamV29
    intent: Delete a v2.9 event stream
    question: How do I delete a v2.9 event stream and its remaining events?
  - id: disableEventStreamV29
    intent: Disable a v2.9 event stream
    question: Can I pause a v2.9 event stream without deleting it?
  - id: createEventStream
    intent: Create a v1 event stream
    question: How do I create a v1 stream that receives notification status changes?
  - id: listEventStreams
    intent: List v1 event streams
    question: Which v1 event streams have I created?
  phrasing_ops: 47
  slug: pagopa-streams-api
- baseURL: https://api.io.pagopa.it/api/v1
  baseurl_source: contract
  description: The Subscriptions Feed API from PagoPA — 1 operation(s) for subscriptions feed.
  name: PagoPA Subscriptions Feed API
  phrasing_intents:
  - id: getSubscriptionsFeedForDate
    intent: Get daily subscription changes
    question: How do I keep my user list in sync with who subscribed or unsubscribed from my service?
  phrasing_ops: 1
  slug: pagopa-subscriptions-feed-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Tenants routes
  name: PagoPA Tenants API
  phrasing_intents:
  - id: getTenants
    intent: List tenants by IPA code or tax code
    question: Which tenants are registered in a given IPA code?
  - id: getTenant
    intent: Get a tenant
    question: What details are stored for one tenant?
  - id: getTenantDeclaredAttributes
    intent: List a tenant's declared attributes
    question: Which attributes has a tenant declared for itself?
  - id: assignTenantDeclaredAttribute
    intent: Declare an attribute for a tenant
    question: How do I declare an attribute on a tenant myself?
  - id: revokeTenantDeclaredAttribute
    intent: Revoke a declared attribute from a tenant
    question: Can I take back an attribute a tenant declared?
  - id: getTenantCertifiedAttributes
    intent: List a tenant's certified attributes
    question: Which attributes has a tenant been certified with?
  - id: assignTenantCertifiedAttribute
    intent: Certify an attribute for a tenant
    question: How do I certify an attribute for a tenant?
  - id: revokeTenantCertifiedAttribute
    intent: Revoke a certified attribute from a tenant
    question: Can I remove a certified attribute from a tenant?
  phrasing_ops: 13
  slug: pagopa-tenants-api
- baseURL: https://api.tracing.interop.pagopa.it
  baseurl_source: contract
  description: Tracings service
  name: PagoPA Tracings API
  phrasing_intents:
  - id: submitTracing
    intent: Submit tracing data for a date
    question: How do I upload tracing data for a specific day?
  - id: getTracings
    intent: List tracings
    question: Which tracing runs have been submitted?
  - id: getTracingErrors
    intent: List errors for a tracing run
    question: What went wrong in a tracing run?
  - id: recoverTracing
    intent: Recover a tracing run in error
    question: Can I fix a tracing run that failed?
  - id: replaceTracing
    intent: Replace data for a completed tracing run
    question: Can I overwrite the data of a tracing run that already completed?
  phrasing_ops: 5
  slug: pagopa-tracings-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: Operazioni relative alle transazioni
  name: PagoPA Transaction API
  phrasing_intents:
  - id: capturePaymentBonusElettrodomestici
    intent: Capture an uncollected transaction
    question: How do I capture a transaction that was authorized but not yet collected?
  - id: capturePayment
    intent: Capture a transaction in an initiative
    question: Can I capture a transaction that belongs to a specific initiative?
  - id: previewPaymentBonusElettrodomestici
    intent: Preview a transaction
    question: Can I preview a transaction before authorizing it?
  - id: previewPayment
    intent: Preview a transaction in an initiative
    question: Can I preview a transaction that belongs to a specific initiative?
  - id: authPaymentBarCodeBonusElettrodomestici
    intent: Authorize a transaction
    question: How do I authorize a transaction by its bar code?
  - id: authPaymentBarCode
    intent: Authorize a transaction in an initiative
    question: Can I authorize a transaction that belongs to a specific initiative?
  - id: getPointOfSaleTransactionsProcessedBonusElettrodomestici
    intent: List processed transactions
    question: Which transactions have been processed at my point of sale?
  - id: getPointOfSaleTransactionsProcessed
    intent: List processed transactions in an initiative
    question: Can I see the processed transactions for a specific initiative?
  phrasing_ops: 22
  slug: pagopa-transaction-api
- baseURL: https://api.platform.pagopa.it/bizevents/service/v1
  baseurl_source: declared
  description: Update operation.
  name: PagoPA Update API
  phrasing_intents:
  - id: takeoverActivation
    intent: Take over an RTP activation
    question: How does a new service provider take over an RTP activation?
  phrasing_ops: 1
  slug: pagopa-update-api
- baseURL: https://api.interop.pagopa.it/v3
  baseurl_source: contract
  description: Users routes
  name: PagoPA Users API
  phrasing_intents:
  - id: getUsers
    intent: List active users in my organization
    question: Which active users belong to my organization?
  - id: getUser
    intent: Get an active user
    question: How do I look up one active user by ID?
  phrasing_ops: 2
  slug: pagopa-users-api
- baseURL: https://api.io.pagopa.it/api/v1/sign
  baseurl_source: contract
  description: The Utility API from PagoPA — 1 operation(s) for utility.
  name: PagoPA Utility API
  phrasing_intents:
  - id: validateDocument
    intent: Validate a PDF against signature fields
    question: How do I check that a PDF has valid signature fields?
  phrasing_ops: 1
  slug: pagopa-utility-api
artifact_total: 194
common:
- group: other
  href: https://artifacts.apis.io/pagopa/capabilities/pagopa-capability-edges.yml
  title: PagoPA Business Capability Map
  type: CapabilityMap
  url: capabilities/pagopa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pagopa/agentic-access/pagopa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagopa-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pagopa/rate-limits/pagopa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pagopa-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pagopa/rules/pagopa-rules.yml
  title: ''
  type: Spectral
  url: rules/pagopa-rules.yml
- group: design
  href: https://artifacts.apis.io/pagopa/rules/pagopa-pn-mandate-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pagopa-pn-mandate-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pagopa/rules/pagopa-interop-be-monorepo-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pagopa-interop-be-monorepo-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pagopa/json-ld/pagopa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagopa-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagopa/vocabulary/pagopa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagopa-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pagopa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pagopa/data-model/pagopa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagopa-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pagopa/changelog/pagopa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pagopa-changelog.yml
- group: design
  href: https://artifacts.apis.io/pagopa/conventions/pagopa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pagopa-conventions.yml
- group: design
  href: https://artifacts.apis.io/pagopa/conventions/pagopa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pagopa-conventions.yml
- group: start
  href: https://artifacts.apis.io/pagopa/sandbox/pagopa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pagopa-sandbox.yml
- group: operate
  title: SEND (Servizio Notifiche Digitali) health endpoint - covers SEND only, not pagoPA, IO or PDND
  type: StatusPage
  url: https://api.notifichedigitali.it/status
- group: design
  href: https://artifacts.apis.io/pagopa/lifecycle/pagopa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pagopa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pagopa/errors/pagopa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pagopa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pagopa/conformance/pagopa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagopa-conformance.yml
- group: other
  href: https://artifacts.apis.io/pagopa/overlays/pagopa-aca-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pagopa-aca-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pagopa/llms/pagopa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagopa-llms.txt
- group: build
  href: https://artifacts.apis.io/pagopa/mcp/pagopa-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pagopa-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pagopa/mcp/pagopa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pagopa-mcp.yml
- group: other
  href: https://artifacts.apis.io/pagopa/hosts/pagopa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagopa-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagopa/vendors/pagopa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagopa-vendors.yml
- group: build
  href: https://artifacts.apis.io/pagopa/packages/pagopa-packages.yml
  title: ''
  type: SDKs
  url: packages/pagopa-packages.yml
- group: build
  href: https://artifacts.apis.io/pagopa/packages/pagopa-packages.yml
  title: ''
  type: Packages
  url: packages/pagopa-packages.yml
- group: start
  title: Quick Start - Piattaforma pagoPA
  type: GettingStarted
  url: https://developer.pagopa.it/it/pago-pa/quick-start
- group: start
  title: Quick Start - SEND (Servizio Notifiche Digitali)
  type: GettingStarted
  url: https://developer.pagopa.it/it/send/quick-start
- group: start
  title: Quick Start - IO, l'app dei servizi pubblici
  type: GettingStarted
  url: https://developer.pagopa.it/it/app-io/quick-start
- group: start
  title: Quick Start - PDND Interoperabilità
  type: GettingStarted
  url: https://developer.pagopa.it/it/pdnd-interoperabilita/quick-start
- group: start
  title: SEND onboarding (processo di adesione) - Manuale operativo v1.1.4
  type: GettingStarted
  url: https://developer.pagopa.it/it/send/guides/manuale-operativo/v1.1.4/mittente/funzionario-autorizzato-del-mittente/richiesta-di-onboarding-processo-di-adesione
- group: auth
  href: https://artifacts.apis.io/pagopa/scopes/pagopa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pagopa-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pagopa/authentication/pagopa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagopa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pagopa/security/pagopa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagopa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pagopa.it/it/
- group: company
  title: pagoPA payments platform site (pagopa.gov.it)
  type: Website
  url: https://www.pagopa.gov.it/
- group: auth
  href: https://artifacts.apis.io/pagopa/well-known/pagopa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pagopa-security.txt
- group: auth
  href: https://artifacts.apis.io/pagopa/security/pagopa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pagopa-vulnerability-disclosure.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.pagopa.it/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pagopa.it/home
- group: operate
  title: ''
  type: Support
  url: https://centroassistenza.pagopa.it/hc
- group: operate
  title: ''
  type: Contact
  url: https://www.pagopa.it/it/contatti/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/pagopa-spa
- group: company
  title: ''
  type: Newsroom
  url: https://www.pagopa.it/it/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pagopa
- group: start
  title: ''
  type: Login
  url: https://selfcare.pagopa.it/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.pagopa.it/it/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.pagopa.it/it/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.pagopa.it/it/responsible-disclosure-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.pagopa.it/it/certificazioni/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pagopa
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/pagopa/interop-be-monorepo/blob/7ab5d3041fd1be18a145be0e2831b9778e3ada5e/.spectral.yaml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/pagopa/pn-mandate/blob/eb556d63cdf6e017dfe1ec63bfd2eb0e58fd0b02/.spectral.yml
- group: other
  href: https://artifacts.apis.io/pagopa/compliance/pagopa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pagopa-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pagopa/DOS68kSlack
created: '2026-10-09'
description: PagoPA S.p.A. is the Italian state-owned company (owned by the State through the Ministry of Economy and Finance, supervised by the Presidency of the Council of Ministers) whose mission is to design and build the State's digital infrastructure for public digital services. Its products include the pagoPA payments platform, the IO public services app, SEND (digital notifications), the National Digital Data Platform (PDND Interoperability), PARI, Check IBAN and the European Digital Identity Wallet, with APIs and guides published on its Developer Portal (developer.pagopa.it) and docs.pagopa.it.
image: https://avatars.githubusercontent.com/u/57742367?v=4
json_schemas:
- name: AccessControlAllowOrigin
  property_count: 0
  slug: pagopa-access-control-allow-origin
- name: Agreement
  property_count: 15
  slug: pagopa-agreement
- name: AlreadyPaidPaymentOptionModel
  property_count: 1
  slug: pagopa-already-paid-payment-option-model
- name: AppInfo
  property_count: 3
  slug: pagopa-app-info
- name: AsynchronousSepaRequestToPayResponseResource
  property_count: 3
  slug: pagopa-asynchronous-sepa-request-to-pay-response-resource
- name: AuthBarCodePaymentDTO
  property_count: 3
  slug: pagopa-auth-bar-code-payment-dto
- name: AuthPaymentResponseDTO
  property_count: 12
  slug: pagopa-auth-payment-response-dto
- name: AuthRequestDynamic
  property_count: 0
  slug: pagopa-auth-request-dynamic
- name: BrokerInstitutionsResponse
  property_count: 2
  slug: pagopa-broker-institutions-response
- name: CartRequest
  property_count: 5
  slug: pagopa-cart-request
- name: CIIbansResponse
  property_count: 2
  slug: pagopa-ciibans-response
- name: CitizenConsentResponseDTO
  property_count: 2
  slug: pagopa-citizen-consent-response-dto
- name: CreateDossierBody
  property_count: 3
  slug: pagopa-create-dossier-body
- name: CreateFlowRequest
  property_count: 9
  slug: pagopa-create-flow-request
- name: CreateMbdRequestV2
  property_count: 2
  slug: pagopa-create-mbd-request-v2
- name: CreateSignatureRequestBody
  property_count: 4
  slug: pagopa-create-signature-request-body
- name: CtReceiptModelResponse
  property_count: 28
  slug: pagopa-ct-receipt-model-response
- name: DataPreparationResponse
  property_count: 0
  slug: pagopa-data-preparation-response
- name: DatapreparationTemplate
  property_count: 1
  slug: pagopa-datapreparation-template
- name: DebtPositionResponse
  property_count: 14
  slug: pagopa-debt-position-response
- name: DossierDetailView
  property_count: 6
  slug: pagopa-dossier-detail-view
- name: EServiceDescriptor
  property_count: 15
  slug: pagopa-eservice-descriptor
- name: EServiceTemplateVersion
  property_count: 11
  slug: pagopa-eservice-template-version
- name: FileIdListResponse
  property_count: 0
  slug: pagopa-file-id-list-response
- name: FlowList
  property_count: 0
  slug: pagopa-flow-list
- name: GetCartResponse
  property_count: 3
  slug: pagopa-get-cart-response
- name: GetGenerationRequestStatusResource
  property_count: 3
  slug: pagopa-get-generation-request-status-resource
- name: GetMbdRequest
  property_count: 3
  slug: pagopa-get-mbd-request
- name: GetMdbReceipt
  property_count: 1
  slug: pagopa-get-mdb-receipt
- name: GetSignedUrlResource
  property_count: 1
  slug: pagopa-get-signed-url-resource
- name: GetTracingErrorsResponse
  property_count: 2
  slug: pagopa-get-tracing-errors-response
- name: InputMessage
  property_count: 1
  slug: pagopa-input-message
- name: InvoiceDTO
  property_count: 2
  slug: pagopa-invoice-dto
- name: ListCitizenConsentResponseDTO
  property_count: 0
  slug: pagopa-list-citizen-consent-response-dto
- name: NewDebtPositionRequest
  property_count: 13
  slug: pagopa-new-debt-position-request
- name: NewNotificationRequest
  property_count: 16
  slug: pagopa-new-notification-request
- name: NewNotificationRequestV21
  property_count: 18
  slug: pagopa-new-notification-request-v21
- name: NewNotificationRequestV23
  property_count: 18
  slug: pagopa-new-notification-request-v23
- name: NewNotificationRequestV24
  property_count: 19
  slug: pagopa-new-notification-request-v24
- name: NewNotificationRequestV25
  property_count: 19
  slug: pagopa-new-notification-request-v25
- name: NewNotificationRequestV26
  property_count: 20
  slug: pagopa-new-notification-request-v26
- name: NoticeGenerationMassiveRequest
  property_count: 1
  slug: pagopa-notice-generation-massive-request
- name: NoticeGenerationMassiveResource
  property_count: 1
  slug: pagopa-notice-generation-massive-resource
- name: NoticeGenerationRequestItem
  property_count: 2
  slug: pagopa-notice-generation-request-item
- name: NotificationPayload
  property_count: 12
  slug: pagopa-notification-payload
- name: PaginatedFlowsCreatedResponse
  property_count: 3
  slug: pagopa-paginated-flows-created-response
- name: PaginatedFlowsPublishedResponse
  property_count: 3
  slug: pagopa-paginated-flows-published-response
- name: PaginatedFlowsResponse
  property_count: 3
  slug: pagopa-paginated-flows-response
- name: PaginatedPaymentsResponse
  property_count: 3
  slug: pagopa-paginated-payments-response
- name: PaymentOptionsResponse
  property_count: 5
  slug: pagopa-payment-options-response
- name: PaymentPositionModelBaseResponse
  property_count: 12
  slug: pagopa-payment-position-model-base-response
- name: PaymentPositionModelResponseV3
  property_count: 10
  slug: pagopa-payment-position-model-response-v3
- name: PaymentPositionModel
  property_count: 21
  slug: pagopa-payment-position-model
- name: PaymentPositionModelV3
  property_count: 7
  slug: pagopa-payment-position-model-v3
- name: PaymentPositionsInfo
  property_count: 2
  slug: pagopa-payment-positions-info
- name: PaymentPositionsInfoV3
  property_count: 2
  slug: pagopa-payment-positions-info-v3
- name: PaymentsModelResponse
  property_count: 23
  slug: pagopa-payments-model-response
- name: PreviewPaymentRequestV2DTO
  property_count: 2
  slug: pagopa-preview-payment-request-v2-dto
- name: PreviewPaymentResponseV2DTO
  property_count: 9
  slug: pagopa-preview-payment-response-v2-dto
- name: Problem
  property_count: 6
  slug: pagopa-problem
- name: PseudonymizationResponse
  property_count: 2
  slug: pagopa-pseudonymization-response
- name: Purpose
  property_count: 17
  slug: pagopa-purpose
- name: PurposeTemplate
  property_count: 13
  slug: pagopa-purpose-template
- name: RateLimitLimit
  property_count: 0
  slug: pagopa-rate-limit-limit
- name: RateLimitReset
  property_count: 0
  slug: pagopa-rate-limit-reset
- name: ReceiptsInfo
  property_count: 1
  slug: pagopa-receipts-info
- name: RecoverTracingRequest
  property_count: 1
  slug: pagopa-recover-tracing-request
- name: RetrievaIdResponseDTO
  property_count: 1
  slug: pagopa-retrieva-id-response-dto
- name: RetrievalRequestDTO
  property_count: 3
  slug: pagopa-retrieval-request-dto
- name: RetrievalResponseDTO
  property_count: 6
  slug: pagopa-retrieval-response-dto
- name: RetryAfter
  property_count: 0
  slug: pagopa-retry-after
- name: Richiesta
  property_count: 1
  slug: pagopa-richiesta
- name: SepaRequestToPayCancellationResponseResource
  property_count: 3
  slug: pagopa-sepa-request-to-pay-cancellation-response-resource
- name: SignalPayload
  property_count: 5
  slug: pagopa-signal-payload
- name: SignalPullResponse
  property_count: 2
  slug: pagopa-signal-pull-response
- name: SignalPushResponse
  property_count: 1
  slug: pagopa-signal-push-response
- name: SignatureField
  property_count: 2
  slug: pagopa-signature-field
- name: SignatureRequestDetailView
  property_count: 14
  slug: pagopa-signature-request-detail-view
- name: SignatureRequestList
  property_count: 2
  slug: pagopa-signature-request-list
- name: SingleFlowCreatedResponse
  property_count: 15
  slug: pagopa-single-flow-created-response
- name: SingleFlowResponse
  property_count: 16
  slug: pagopa-single-flow-response
- name: SubmitTracingRequest
  property_count: 2
  slug: pagopa-submit-tracing-request
- name: SuccessResponseSignature
  property_count: 1
  slug: pagopa-success-response-signature
- name: TemplateResource
  property_count: 3
  slug: pagopa-template-resource
- name: TokenResponse
  property_count: 3
  slug: pagopa-token-response
- name: TppNetworkConnectionResponse
  property_count: 2
  slug: pagopa-tpp-network-connection-response
- name: TransactionBarCodeResponse
  property_count: 8
  slug: pagopa-transaction-bar-code-response
- name: TransactionResultRequest
  property_count: 4
  slug: pagopa-transaction-result-request
- name: TransactionResultResponse
  property_count: 2
  slug: pagopa-transaction-result-response
- name: UpdateTransferIbanMassiveResponse
  property_count: 2
  slug: pagopa-update-transfer-iban-massive-response
- name: UploadReportDTO
  property_count: 0
  slug: pagopa-upload-report-dto
- name: UploadReport
  property_count: 6
  slug: pagopa-upload-report
- name: UploadStatus
  property_count: 0
  slug: pagopa-upload-status
- name: VerificaCodiceFiscale
  property_count: 3
  slug: pagopa-verifica-codice-fiscale
- name: VerificaOrganizationId
  property_count: 11
  slug: pagopa-verifica-organization-id
- name: VerificationResponse
  property_count: 2
  slug: pagopa-verification-response
jsonld:
- class_count: 120
  name: Pagopa Context
  property_count: 271
  slug: pagopa-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.pagopa.it over streamable HTTP; 3 tools listed.
  name: PagoPA MCP Server
  slug: docs-pagopa-it-home-gitbook-mcp
modified: '2026-11-11'
name: PagoPA
nav: Providers
network: true
overview: 'PagoPA publishes 43 API contracts, indexed on the [APIs.io](https://apis.io/) network as 82 APIs, including ACA API, Activations API, Agreements API, and 79 more. Tagged areas include Company, Payments, Government, Public Sector, and Digital Identity.


  The PagoPA catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  PagoPA''s developer surface includes changelog, sandbox, getting-started guide, authentication, documentation, support, engineering blog, and 48 more developer resources.'
plans:
- name: PagoPA Plans Pricing
  plan_count: 0
  slug: pagopa-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: PagoPA Rate Limits
  slug: pagopa-rate-limits
rules:
- authorship: provider
  effective_rule_count: 0
  extends:
  - https://github.com/italia/api-oas-checker-rules/releases/download/1.1/spectral-modi.yml
  name: PagoPA — interop be monorepo rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: pagopa-interop-be-monorepo-spectral-rules
- authorship: provider
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: PagoPA — pn mandate rules
  rule_count: 60
  severity_counts:
    error: 24
    hint: 12
    info: 6
    warn: 18
  slug: pagopa-pn-mandate-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: PagoPA API Rules
  rule_count: 15
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 10
  slug: pagopa-rules
scopes:
- name: PagoPA Scopes
  scope_count: 6
  slug: pagopa-scopes
  summary_line: 6 scopes · clientCredentials
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.73
      facet: regulatory
      mean: 13.3
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 62.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.78
  coverage:
    artifact_dirs: 38
    catalog_earned: 82.3
    catalog_earned_first_party: 26.0
    catalog_gap: 32.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 62.9
    contract_quality: 75.8
    developer_ergonomics: 64.5
    discoverability: 73.3
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 92.6
      derived: 0
      marker_coverage: 0.0
      total: 81
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/pagopa/pagopa-2026-10-11T112310.png
security:
- kind: authentication
  name: PagoPA Authentication
  slug: pagopa-authentication
  summary_line: apiKey/http/oauth2 · 7 schemes
- kind: domain-security
  name: PagoPA Domain Security
  slug: pagopa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PagoPA Vulnerability Disclosure
  slug: pagopa-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: pagopa-io-send-message
  slug: pagopa-io-send-message
  url: https://artifacts.apis.io/pagopa/skills/pagopa-io-send-message.md
- name: pagopa-manage-debt-positions
  slug: pagopa-manage-debt-positions
  url: https://artifacts.apis.io/pagopa/skills/pagopa-manage-debt-positions.md
- name: pagopa-print-payment-notices
  slug: pagopa-print-payment-notices
  url: https://artifacts.apis.io/pagopa/skills/pagopa-print-payment-notices.md
- name: pagopa-send-digital-notification
  slug: pagopa-send-digital-notification
  url: https://artifacts.apis.io/pagopa/skills/pagopa-send-digital-notification.md
slug: pagopa
tags:
- Company
- Payments
- Government
- Public Sector
- Digital Identity
- Interoperability
- Notification
- Italy
website: https://www.pagopa.it/it/
---
